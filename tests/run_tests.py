# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Headless tests. Run:
  blender -b --factory-startup --python-exit-code 1 -P tests/run_tests.py
"""
import math
import os
import sys
import traceback

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import kagibari  # noqa: E402
from kagibari import core, nodes  # noqa: E402

kagibari.register()
RESULTS = []


def check(name, cond, detail=""):
    RESULTS.append((name, bool(cond), detail))
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail else ""))


def fresh():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def points(res):
    me = res.data
    n = len(me.vertices)
    co = np.zeros(n * 3, np.float32)
    me.attributes["position"].data.foreach_get("vector", co)
    col = np.zeros(n * 4, np.float32)
    me.attributes[nodes.ATTR_COL].data.foreach_get("color", col)
    tan = np.zeros(n * 3, np.float32)
    me.attributes[nodes.ATTR_TAN].data.foreach_get("vector", tan)
    return co.reshape(-1, 3), col.reshape(-1, 4), tan.reshape(-1, 3)


def instance_positions(res):
    dg = bpy.context.evaluated_depsgraph_get()
    out = []
    for inst in dg.object_instances:
        if inst.is_instance and inst.parent and inst.parent.original == res:
            out.append(inst.matrix_world.translation.copy())
    return out


# ------------------------------------------------------------------ 1. sphere: count, surface, colour, orientation
def test_sphere():
    fresh()
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.1, segments=32, ring_count=16)
    ob = bpy.context.object
    img = bpy.data.images.new("halves", 64, 64)
    px = np.zeros((64, 64, 4), np.float32)
    px[:32] = (1, 0, 0, 1)   # v < 0.5 (south) red
    px[32:] = (0, 0, 1, 1)   # north blue
    img.pixels.foreach_set(px.ravel())
    mat = bpy.data.materials.new("M")
    mat.use_nodes = True
    tex = mat.node_tree.nodes.new("ShaderNodeTexImage")
    tex.image = img
    mat.node_tree.links.new(tex.outputs["Color"], mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
    ob.data.materials.append(mat)
    st = ob.kagibari
    st.start_axis = "POS_Z"
    st.color_count = 2
    res = core.crochetify(bpy.context, ob)
    co, col, tan = points(res)
    area = 4 * math.pi * 0.1 ** 2 * 0.985  # faceted sphere
    expect = area / (st.stitch_width * st.row_height)
    check("sphere stitch count ~ area/(w*h)", 0.75 * expect < len(co) < 1.25 * expect, f"{len(co)} vs {expect:.0f}")
    r = np.linalg.norm(co, axis=1)
    check("stitches lie on the surface", np.all(np.abs(r - 0.1) < 0.0035), f"r {r.min():.4f}..{r.max():.4f}")
    south = co[:, 2] < -0.02
    north = co[:, 2] > 0.02
    red = (col[:, 0] > 0.5) & (col[:, 2] < 0.5)
    blue = (col[:, 2] > 0.5) & (col[:, 0] < 0.5)
    check("texture colour sampled per stitch", red[south].mean() > 0.97 and blue[north].mean() > 0.97,
          f"south red {red[south].mean():.3f}, north blue {blue[north].mean():.3f}")
    # stitch "up" (normal x tangent) must point away from the start pole (+Z): i.e. downhill
    n = co / r[:, None]
    up = np.cross(n, tan)
    away = np.array([0, 0, -1.0]) - n * (-n[:, 2:3])
    ok = (up * away).sum(1)[np.linalg.norm(away, axis=1) > 0.2] > 0
    check("stitches open away from the magic ring", ok.mean() > 0.97, f"{ok.mean():.3f}")
    # rounds are evenly spaced: neighbouring stitches in a round ~ stitch width apart
    rnd = np.zeros(len(co), np.int32)
    res.data.attributes["kgb_round"].data.foreach_get("value", rnd)
    gaps = []
    for k in np.unique(rnd)[3:-3]:
        p = co[rnd == k]
        if len(p) < 6:
            continue
        ang = np.sort(np.arctan2(p[:, 1], p[:, 0]))
        rr = np.linalg.norm(p[:, :2], axis=1).mean()
        gaps.extend(list(np.diff(ang) * rr))
    gaps = np.array(gaps)
    check("stitch spacing within a round", abs(np.median(gaps) / st.stitch_width - 1) < 0.15,
          f"median {np.median(gaps):.4f} vs {st.stitch_width}")
    # fuzz: Curves object with fibres coloured like the nearest stitch
    fz = ob.kagibari.fuzz
    check("fuzz is a Curves object", fz is not None and fz.type == "CURVES")
    fmod = fz.modifiers["Kagibari"]
    fmod[nodes.socket_id(fmod.node_group, "Fuzz in Viewport")] = True
    fz.update_tag()
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    cv = fz.evaluated_get(dg).data
    npts = len(cv.points)
    check("fuzz fibres generated", npts > 1000, f"{npts} points")
    fpos = np.zeros(npts * 3, np.float32)
    cv.attributes["position"].data.foreach_get("vector", fpos)
    fpos = fpos.reshape(-1, 3)
    fcol = np.zeros(npts * 4, np.float32)
    cv.attributes[nodes.ATTR_COL].data.foreach_get("color", fcol)
    fcol = fcol.reshape(-1, 4)
    fs, fn = fpos[:, 2] < -0.03, fpos[:, 2] > 0.03
    check("fuzz takes the stitch colour", (fcol[fs, 0] > 0.5).mean() > 0.95 and (fcol[fn, 2] > 0.5).mean() > 0.95,
          f"{(fcol[fs, 0] > 0.5).mean():.3f} / {(fcol[fn, 2] > 0.5).mean():.3f}")
    fr = np.linalg.norm(fpos, axis=1)
    check("fibres stick out of the body", np.median(fr) > 0.1 and fr.max() < 0.13, f"median r {np.median(fr):.4f}")
    # rebuild keeps one object; remove restores
    core.crochetify(bpy.context, ob)
    check("rebuild reuses the result objects", sum(o.name.startswith(ob.name + "_Crochet") for o in bpy.data.objects) == 1
          and sum(o.name.startswith(ob.name + "_Fuzz") for o in bpy.data.objects) == 1)
    check("source hidden from render while crocheted", ob.hide_render)
    core.remove(ob)
    check("remove restores the source", (not ob.hide_render) and ob.kagibari.result is None
          and not any(o.name.startswith((ob.name + "_Crochet", ob.name + "_Fuzz")) for o in bpy.data.objects))


# ------------------------------------------------------------------ 2. rig follow
def test_rig():
    fresh()
    bpy.ops.mesh.primitive_cylinder_add(radius=0.05, depth=0.4, vertices=32)
    ob = bpy.context.object
    bpy.ops.object.modifier_add(type="SUBSURF")
    ob.modifiers[-1].levels = 1
    bpy.ops.object.modifier_apply(modifier=ob.modifiers[-1].name)
    me = ob.data
    for v in me.vertices:  # extra loops along the length so it can bend
        pass
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.subdivide(number_cuts=6)
    bpy.ops.object.mode_set(mode="OBJECT")
    arm_d = bpy.data.armatures.new("A")
    arm = bpy.data.objects.new("A", arm_d)
    bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    b0 = arm_d.edit_bones.new("b0"); b0.head = (0, 0, -0.2); b0.tail = (0, 0, 0)
    b1 = arm_d.edit_bones.new("b1"); b1.head = (0, 0, 0); b1.tail = (0, 0, 0.2); b1.parent = b0; b1.use_connect = True
    bpy.ops.object.mode_set(mode="OBJECT")
    bpy.ops.object.select_all(action="DESELECT")
    ob.select_set(True); arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    res = core.crochetify(bpy.context, ob)
    pb = arm.pose.bones["b1"]
    pb.rotation_mode = "XYZ"
    pb.rotation_euler = (math.radians(50), 0, 0)
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    ev = ob.evaluated_get(dg)
    bvh = BVHTree.FromObject(ev, dg)
    inst = instance_positions(res)
    mw_inv = ob.matrix_world.inverted()
    d = np.array([bvh.find_nearest(mw_inv @ p)[3] for p in inst])
    check("instances exist after posing", len(inst) == len(res.data.vertices), f"{len(inst)} / {len(res.data.vertices)}")
    check("stitches follow the armature", len(d) and np.percentile(d, 99) < 0.0008, f"p99 {np.percentile(d, 99):.5f} m")
    # top half really moved
    co, _, _ = points(res)
    moved = np.array([(p - (ob.matrix_world @ Vector(c))).length for p, c in zip(inst, co)])
    check("bent part moved", moved[co[:, 2] > 0.1].mean() > 0.03, f"{moved[co[:, 2] > 0.1].mean():.3f} m")


# ------------------------------------------------------------------ 3. node group sanity
def test_nodes():
    fresh()
    for kind, (gname, inputs) in nodes.GROUPS.items():
        ng = nodes.build_group(kind)
        bad = [(l.from_node.name, l.from_socket.name, l.to_node.name, l.to_socket.name) for l in ng.links
               if (not l.is_valid) or (not l.from_socket.enabled) or (not l.to_socket.enabled)]
        check(f"{gname}: no links to hidden/invalid sockets", not bad, str(bad[:5]))
        for name in [i[0] for i in inputs]:
            nodes.socket_id(ng, name)
        check(f"{gname}: all inputs exist", True)
    for maker in (nodes.make_yarn_material, nodes.make_fuzz_material, nodes.make_core_material):
        m = maker()
        badm = [l for l in m.node_tree.links if not l.is_valid or not l.to_socket.enabled or not l.from_socket.enabled]
        check(f"material {m.name} links valid", not badm)


def ui_strings():
    """Every English string the add-on shows: RNA names/descriptions, panel labels, live GN inputs, extras."""
    from kagibari import translations
    out = set()
    for prop in kagibari.KAGIBARI_Settings.bl_rna.properties:
        if prop.identifier in ("rna_type", "name") or prop.type == "POINTER":
            continue
        out.update(s for s in (prop.name, prop.description) if s)
        if prop.type == "ENUM":
            for it in prop.enum_items:
                if not it.name.startswith(("+", "-")):
                    out.update(s for s in (it.name, it.description) if s)
    for c in (kagibari.KAGIBARI_OT_crochetify, kagibari.KAGIBARI_OT_remove):
        out.update((c.bl_label, c.bl_description))
    for c in (kagibari.KAGIBARI_PT_main, kagibari.KAGIBARI_PT_look, kagibari.KAGIBARI_PT_about):
        out.add(c.bl_label)
    shown = ("Yarn Thickness", "Stitch Puff", "Size Jitter", "Angle Jitter", "Core", "Fuzz in Viewport",
             "Fuzz Density", "Fuzz Root", "Fuzz Tip", "Fuzz Thickness", "Fuzz Spread")
    for _kind, (_g, inputs) in nodes.GROUPS.items():
        for spec in inputs:
            if spec[0] in shown:
                out.update(s for s in (spec[0], spec[-1]) if s)
    out.update(("Rebuild", "Free add-ons (GitHub)", "Select a mesh object", "{} stitches", "Fuzz off in renders", "Kagibari: {} stitches",
                "non-uniform object scale: stitches will be stretched, apply scale first",
                "no stitches: mesh too small for the stitch size?"))
    return out, translations


def test_translations():
    strings, tr = ui_strings()
    missing = sorted(s for s in strings if s not in tr.STRINGS)
    check("every UI string has a translation entry", not missing, str(missing[:6]))
    bad = [m for m, t in tr.STRINGS.items()
           if len(t) != len(tr.LOCALES) or not all(x.strip() for x in t) or any(x.count("{}") != m.count("{}") for x in t)]
    check("ja / zh / ko all filled, placeholders match", not bad, str(bad[:4]))
    rna = kagibari.KAGIBARI_Settings.bl_rna.properties
    wrong = [p.identifier for p in rna if p.type != "POINTER" and p.identifier not in ("rna_type", "name")
             and p.translation_context != tr.CTX]
    check("settings use the add-on translation context", not wrong, str(wrong))
    view = bpy.context.preferences.view
    old = (view.language, view.use_translate_interface, view.use_translate_tooltips)
    got = {}
    try:
        view.use_translate_interface = view.use_translate_tooltips = True
        for i, loc in enumerate(tr.LOCALES):
            view.language = loc
            # "Row Height" / "Start" / "Rebuild" also exist in Blender's own catalog: ours must win
            got[loc] = tuple(tr.iface(m) for m in ("Crochetify", "Row Height", "Start", "Rebuild")) +                 (tr.iface("{} stitches").format(7),)
            exp = tuple(tr.STRINGS[m][i] for m in ("Crochetify", "Row Height", "Start", "Rebuild")) +                 (tr.STRINGS["{} stitches"][i].format(7),)
            check(f"Blender returns the {loc} translation", got[loc] == exp, f"{got[loc]} vs {exp}")
    finally:
        view.language, view.use_translate_interface, view.use_translate_tooltips = old


for t in (test_nodes, test_translations, test_sphere, test_rig):
    try:
        t()
    except Exception:
        traceback.print_exc()
        check(t.__name__ + " ran", False, "exception")

failed = [r for r in RESULTS if not r[1]]
print(f"\n{len(RESULTS) - len(failed)}/{len(RESULTS)} passed")
if failed:
    sys.exit(1)
