# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Crochetify / remove. Scene-changing part of the add-on (UI-free, callable from scripts/tests)."""
import time

import bpy
import numpy as np
from mathutils import Matrix, Vector

from . import colors, nodes, rounds

RESULT_SUFFIX = "_Crochet"
FUZZ_SUFFIX = "_Fuzz"
DEFORM_TYPES = {"ARMATURE", "LATTICE", "CURVE", "MESH_DEFORM", "SURFACE_DEFORM", "HOOK", "CAST",
                "SIMPLE_DEFORM", "WAVE", "SMOOTH", "CORRECTIVE_SMOOTH", "LAPLACIANSMOOTH", "SHRINKWRAP",
                "WARP", "MESH_CACHE", "MESH_SEQUENCE_CACHE"}

# look -> (fibres per cm^2, tip above stitch top / stitch width, fibre radius / stitch width, spread rad)
LOOKS = {
    "CROCHET": (60.0, 0.35, 0.0045, 1.2),   # stitches clearly visible, light halo (yarn amigurumi)
    "PLUSH": (300.0, 0.5, 0.009, 1.1),      # dense fur hides the stitches (minky / fleece plush)
}

AXES = {
    "POS_X": Vector((1, 0, 0)), "NEG_X": Vector((-1, 0, 0)),
    "POS_Y": Vector((0, 1, 0)), "NEG_Y": Vector((0, -1, 0)),
    "POS_Z": Vector((0, 0, 1)), "NEG_Z": Vector((0, 0, -1)),
}


def _uniform_scale(ob):
    s = ob.matrix_world.to_scale()
    return (abs(s.x) + abs(s.y) + abs(s.z)) / 3.0, max(abs(s.x), abs(s.y), abs(s.z)) / max(1e-9, min(abs(s.x), abs(s.y), abs(s.z)))


def rest_mesh(ob, depsgraph):
    """Evaluated mesh with deform modifiers disabled (= rest pose incl. subdivision etc.)."""
    toggled = []
    for m in ob.modifiers:
        if m.type in DEFORM_TYPES and m.show_viewport:
            m.show_viewport = False
            toggled.append(m)
    try:
        depsgraph.update()
        ev = ob.evaluated_get(depsgraph)
        me = bpy.data.meshes.new_from_object(ev, preserve_all_data_layers=True, depsgraph=depsgraph)
    finally:
        for m in toggled:
            m.show_viewport = True
        depsgraph.update()
    return me


def decimate_if_dense(me, scale, target_edge, log=print):
    """Very dense meshes (AI-generated models often have millions of faces) make the per-vertex layout
    slow for nothing: the stitches are much bigger than the faces. Weld (merge by distance) a copy so
    the median edge is about half the work-mesh edge; much faster than collapse decimation on
    millions of faces and keeps UVs / attributes. Returns the same or a new mesh."""
    nv, ne = len(me.vertices), len(me.edges)
    if nv < 60000 or ne == 0:
        return me
    co = np.zeros(nv * 3, np.float32)
    me.vertices.foreach_get("co", co)
    ev = np.zeros(ne * 2, np.int64)
    me.edges.foreach_get("vertices", ev)
    co, ev = co.reshape(-1, 3), ev.reshape(-1, 2)
    med = float(np.median(np.linalg.norm(co[ev[:, 0]] - co[ev[:, 1]], axis=1))) * scale
    want = 0.5 * target_edge
    if med >= 0.5 * want:
        return me
    tmp = bpy.data.objects.new("_kgb_decimate", me)
    bpy.context.scene.collection.objects.link(tmp)
    try:
        mod = tmp.modifiers.new("weld", "WELD")
        mod.mode = "ALL"
        mod.merge_threshold = 0.6 * want / max(scale, 1e-9)  # local units
        dg = bpy.context.evaluated_depsgraph_get()
        out = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
    finally:
        bpy.data.objects.remove(tmp)
    log(f"[kagibari] dense mesh: welded {len(me.polygons)} -> {len(out.polygons)} faces")
    bpy.data.meshes.remove(me)
    return out


def compute_layout(ob, settings, depsgraph, cursor_world=None, log=print):
    """Stitch layout in `ob` local space. Returns dict of arrays."""
    t0 = time.time()
    s_avg, aniso = _uniform_scale(ob)
    me = rest_mesh(ob, depsgraph)
    log(f"[kagibari] rest mesh {len(me.vertices)} verts ({time.time() - t0:.1f}s)")
    me = decimate_if_dense(me, s_avg, 0.8 * settings.row_height, log)
    try:
        M3 = ob.matrix_world.to_3x3()
        bm = rounds.build_work_bmesh(me, M3, target_edge=0.8 * settings.row_height)
        log(f"[kagibari] work mesh {len(bm.verts)} verts ({time.time() - t0:.1f}s)")
        axis = None if settings.start_axis == "AUTO" else (M3 @ AXES[settings.start_axis]).normalized()
        point = None
        if settings.start_mode == "CURSOR" and cursor_world is not None:
            point = M3 @ (ob.matrix_world.inverted() @ cursor_world)
        co, nrm, F = rounds.mesh_arrays(bm)
        poles = rounds.pick_poles(co, F, axis=None if axis is None else np.array(axis[:]),
                                  point=None if point is None else np.array(point[:]))
        probe = colors.ColorProbe(ob, bm, settings.color_source, settings.single_color)
        lay = rounds.layout_stitches(co, nrm, F, poles, settings.stitch_width, settings.row_height, payload_fn=probe)
        col = probe.colors(lay["payload"])
        col = colors.quantize(col, settings.color_count, seed=settings.seed)
        bm.free()
    finally:
        bpy.data.meshes.remove(me)
    inv = np.array(M3.inverted())
    co = lay["co"] @ inv.T
    tan = lay["tangent"] @ inv.T
    tan /= np.maximum(np.linalg.norm(tan, axis=1, keepdims=True), 1e-12)
    rng = np.random.default_rng(settings.seed)
    log(f"[kagibari] {len(co)} stitches, {len(poles)} start point(s) ({time.time() - t0:.1f}s)")
    return {"co": co, "tan": tan, "col": col, "rnd": rng.random(len(co)), "round": lay["round"],
            "poles": len(poles), "scale": s_avg, "aniso": aniso}


def _write_points(mesh, lay):
    n = len(lay["co"])
    mesh.clear_geometry()
    mesh.vertices.add(n)
    # create every attribute first, write by name afterwards (stale-reference pitfall in 5.0)
    for name, dtype in ((nodes.ATTR_TAN, "FLOAT_VECTOR"), (nodes.ATTR_COL, "FLOAT_COLOR"),
                        (nodes.ATTR_RND, "FLOAT"), ("kgb_round", "INT")):
        if name in mesh.attributes:
            mesh.attributes.remove(mesh.attributes[name])
        mesh.attributes.new(name, dtype, "POINT")
    mesh.attributes[nodes.ATTR_TAN].data.foreach_set("vector", lay["tan"].astype(np.float32).ravel())
    rgba = np.concatenate([lay["col"], np.ones((n, 1))], axis=1).astype(np.float32)
    mesh.attributes[nodes.ATTR_COL].data.foreach_set("color", rgba.ravel())
    mesh.attributes[nodes.ATTR_RND].data.foreach_set("value", lay["rnd"].astype(np.float32))
    mesh.attributes["kgb_round"].data.foreach_set("value", lay["round"].astype(np.int32))
    mesh.attributes["position"].data.foreach_set("vector", lay["co"].astype(np.float32).ravel())
    mesh.update()


def _child(ob, name, data):
    child = bpy.data.objects.new(name, data)
    for coll in ob.users_collection:
        coll.objects.link(child)
    child.parent = ob
    child.matrix_parent_inverse = Matrix.Identity(4)
    child.matrix_basis = Matrix.Identity(4)
    return child


def _alive(obj):
    return obj is not None and obj.name in bpy.data.objects


def _modifier(obj, kind):
    ng = nodes.build_group(kind)
    mod = obj.modifiers.get("Kagibari")
    if mod is None:
        mod = obj.modifiers.new("Kagibari", "NODES")
    fresh = mod.node_group is not ng or not mod.get("kgb_init")
    mod.node_group = ng
    mod["kgb_init"] = True
    return mod, ng, fresh


def _material(st, attr, maker):
    mat = getattr(st, attr)
    if mat is None:
        mat = maker()
        setattr(st, attr, mat)
    return mat


def crochetify(context, ob, cursor_world=None, log=print):
    """Create or rebuild the crochet (+ fuzz) objects for mesh object `ob`. Returns the crochet object."""
    st = ob.kagibari
    dg = context.evaluated_depsgraph_get()
    lay = compute_layout(ob, st, dg, cursor_world, log)
    if len(lay["co"]) == 0:
        raise RuntimeError("no stitches: mesh too small for the stitch size?")
    k = 1.0 / max(lay["scale"], 1e-9)  # world sizes -> source local units
    w, h = st.stitch_width * k, st.row_height * k

    # ---- stitches + core (mesh object) -------------------------------------------------
    res = st.result
    if not _alive(res):
        res = _child(ob, ob.name + RESULT_SUFFIX, bpy.data.meshes.new(ob.name + RESULT_SUFFIX))
        st.result = res
    _write_points(res.data, lay)
    mod, ng, _fresh = _modifier(res, "crochet")
    sid = lambda name: nodes.socket_id(ng, name)  # noqa: E731
    mod[sid("Source")] = ob
    mod[sid("Stitch Width")] = w
    mod[sid("Row Height")] = h
    mod[sid("Yarn Material")] = _material(st, "yarn_material", nodes.make_yarn_material)
    mod[sid("Core Material")] = _material(st, "core_material", nodes.make_core_material)
    res.update_tag()

    # ---- fuzz (Curves object: Blender 5.0 only renders GN hair from a Curves object) -------
    fz = st.fuzz
    if not _alive(fz):
        fz = _child(ob, ob.name + FUZZ_SUFFIX, bpy.data.hair_curves.new(ob.name + FUZZ_SUFFIX))
        st.fuzz = fz
    fmod, fng, ffresh = _modifier(fz, "fuzz")
    fid = lambda name: nodes.socket_id(fng, name)  # noqa: E731
    fmod[fid("Source")] = ob
    fmod[fid("Crochet")] = res
    fmod[fid("Fuzz Material")] = _material(st, "fuzz_material", nodes.make_fuzz_material)
    # look preset decides the fibre layer; re-applied on every Crochetify (live tweaks after that)
    puff = mod.get(sid("Stitch Puff"), 0.55)
    thick = mod.get(sid("Yarn Thickness"), 0.28)
    top = puff * h + thick * w  # top of the stitch loops above the body
    dens, tip, rad, spread = LOOKS[st.look]
    fmod[fid("Fuzz Density")] = dens
    fmod[fid("Fuzz Root")] = 0.35 * h
    fmod[fid("Fuzz Tip")] = top + tip * w
    fmod[fid("Fuzz Thickness")] = rad * w
    fmod[fid("Fuzz Spread")] = spread
    fz.update_tag()

    if not st.get("kgb_built"):
        st["kgb_prev_hide_render"] = ob.hide_render
        st["kgb_prev_display"] = ob.display_type
        st["kgb_prev_rest"] = ob.add_rest_position_attribute
    ob.add_rest_position_attribute = True
    ob.hide_render = True
    ob.display_type = "WIRE"
    st["kgb_built"] = True
    st["kgb_stitches"] = len(lay["co"])
    st["kgb_aniso"] = lay["aniso"]
    return res


def remove(ob):
    st = ob.kagibari
    for attr in ("result", "fuzz"):
        obj = getattr(st, attr)
        if _alive(obj):
            data = obj.data
            bpy.data.objects.remove(obj)
            if data is not None and data.users == 0:
                (bpy.data.meshes if isinstance(data, bpy.types.Mesh) else bpy.data.hair_curves).remove(data)
        setattr(st, attr, None)
    if st.get("kgb_built"):
        ob.hide_render = bool(st.get("kgb_prev_hide_render", False))
        ob.display_type = st.get("kgb_prev_display", "TEXTURED")
        ob.add_rest_position_attribute = bool(st.get("kgb_prev_rest", False))
        for key in ("kgb_built", "kgb_stitches", "kgb_aniso"):
            if key in st:
                del st[key]
