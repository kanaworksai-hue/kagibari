# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Kagibari in one command. Written for AI agents; humans just ask their agent.

Install (once, permanent):
  blender -b --python kagibari_agent.py -- --install kagibari-x.y.z.zip
  (never add --factory-startup here: the install is saved into the user's preferences)

Turn a model file into a crocheted doll and render a preview:
  blender -b --python kagibari_agent.py -- --import bunny.glb --render preview.png --save bunny_crochet.blend

Crochet objects in the human's own .blend (rigged characters keep animating, the stitches follow):
  blender -b scene.blend --python kagibari_agent.py -- --objects Body,Hat --look PLUSH --save scene_plush.blend

Options:
  --install ZIP          install + enable the extension from a zip (saved to user preferences)
  --import FILE          .glb / .gltf / .fbx / .obj to crochet (tiny helper meshes without a material are dropped)
  --objects A,B          mesh objects to crochet in the open .blend (default: every mesh with a material)
  --look L               CROCHET (yarn stitches, light fuzz; default) or PLUSH (dense fleece fur)
  --stitches N           stitches from the bottom to the top of the whole model (default 64; fewer = chunkier yarn)
  --stitch-width M       stitch width in metres instead of --stitches
  --colors N             reduce to N yarn colours (default 8, 0 = keep every colour)
  --color-source S       MATERIAL (base colour / texture, default), ATTRIBUTE (colour attribute), SINGLE
  --yarn-color RRGGBB    one yarn colour in hex, e.g. F3EAD8 (quote it if you write the #); implies SINGLE
  --start S              where the first round (magic ring) is: AUTO (tip of the longest axis, default), TOP, BOTTOM,
                         +X -X +Y -Y
  --set NAME=VALUE       live look input (repeatable), e.g. "Yarn Thickness=0.35", "Fuzz Density=120", "Core=0"
                         (fuzz values are in the object's own units; every Crochetify resets the fuzz to the look)
  --fit H                scale imported models to H metres tall first (default 0.3, a toy; 0 = keep size)
  --remove               remove Kagibari from --objects instead (the originals come back)
  --render PNG           render a preview from a framing camera with studio light (Cycles); the preview camera and
                         lights are added after --save, so the saved file stays clean
  --preview-size P       render resolution percentage of 1600x1200 (default 50)
  --samples N            Cycles samples for the preview (default 48)
  --save BLEND           save the result
Last line: "KAGIBARI OK ..." on success, "KAGIBARI ERROR ..." otherwise.
"""
import argparse
import math
import os
import sys

import bpy
from mathutils import Vector

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser(prog="kagibari_agent.py")
    p.error = lambda m: fail("bad arguments: " + m)
    p.add_argument("--install")
    p.add_argument("--import", dest="imp")
    p.add_argument("--objects")
    p.add_argument("--look", default="CROCHET")
    p.add_argument("--stitches", type=float, default=64)
    p.add_argument("--stitch-width", type=float)
    p.add_argument("--colors", type=int, default=8)
    p.add_argument("--color-source", default="MATERIAL")
    p.add_argument("--yarn-color")
    p.add_argument("--start", default="AUTO")
    p.add_argument("--set", action="append", default=[])
    p.add_argument("--fit", type=float, default=0.3)
    p.add_argument("--remove", action="store_true")
    p.add_argument("--render")
    p.add_argument("--preview-size", type=int, default=50)
    p.add_argument("--samples", type=int, default=48)
    p.add_argument("--save")
    return p.parse_args(argv)


def fail(msg):
    print("KAGIBARI ERROR " + msg, flush=True)
    sys.exit(1)


def install(zip_path):
    if "--factory-startup" in sys.argv:
        fail("do not use --factory-startup when installing (it would overwrite the user's preferences)")
    bpy.ops.extensions.package_install_files(filepath=os.path.abspath(zip_path), repo="user_default",
                                             enable_on_install=True)
    bpy.ops.wm.save_userpref()
    print("KAGIBARI OK installed", zip_path, flush=True)


def addon():
    """The installed extension if there is one, else the copy next to this script."""
    try:
        import bl_ext.user_default.kagibari as k  # noqa: F401
        from bl_ext.user_default.kagibari import core
        return k, core
    except ImportError:
        sys.path.insert(0, ROOT)
        import kagibari as k
        from kagibari import core
        if not hasattr(bpy.types.Object, "kagibari"):
            k.register()
        return k, core


def bbox(objs):
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return lo, hi


def clear_startup_scene():
    """A fresh, unsaved file: drop Blender's untouched startup cube, light and camera."""
    if bpy.data.filepath:
        return
    for name, kind in (("Cube", "MESH"), ("Light", "LIGHT"), ("Camera", "CAMERA")):
        o = bpy.data.objects.get(name)
        if o and o.type == kind:
            bpy.data.objects.remove(o)


def import_model(path, fit):
    if not os.path.exists(path):
        fail("file not found: " + path)
    clear_startup_scene()
    before = set(bpy.data.objects)
    ext = os.path.splitext(path)[1].lower()
    if ext in (".glb", ".gltf"):
        bpy.ops.import_scene.gltf(filepath=path)
    elif ext == ".fbx":
        bpy.ops.import_scene.fbx(filepath=path)
    elif ext == ".obj":
        bpy.ops.wm.obj_import(filepath=path)
    else:
        fail("unsupported file type " + ext)
    new = [o for o in bpy.data.objects if o not in before]
    for o in [o for o in new if o.type == "MESH"]:
        if len(o.data.vertices) < 200 and not any(o.data.materials):  # e.g. helper spheres some generators add
            new.remove(o)
            bpy.data.objects.remove(o)
    meshes = [o for o in new if o.type == "MESH"]
    if not meshes:
        fail("no mesh in " + path)
    if fit > 0:
        lo, hi = bbox(meshes)
        k = fit / max(1e-6, hi.z - lo.z)
        for r in [o for o in new if o.parent is None]:
            r.location = (r.location - Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z))) * k
            r.scale = r.scale * k
        bpy.context.view_layer.update()
    return meshes


AXES = {"TOP": "POS_Z", "BOTTOM": "NEG_Z", "AUTO": "AUTO", "+X": "POS_X", "-X": "NEG_X", "+Y": "POS_Y", "-Y": "NEG_Y"}


def stitch_width(meshes, a):
    """One stitch size for every part: model height / --stitches (largest side for flat things)."""
    if a.stitch_width:
        return max(1e-4, a.stitch_width)
    lo, hi = bbox(meshes)
    d = hi - lo
    span = d.z if d.z > 0.25 * max(d) else max(d)
    return max(1e-4, span / max(4.0, a.stitches))


def crochet(meshes, a, core):
    total = 0
    w = stitch_width(meshes, a)
    color = None
    if a.yarn_color:
        h = a.yarn_color.strip().lstrip("#")
        if len(h) != 6 or any(c not in "0123456789abcdefABCDEF" for c in h):
            fail(f"--yarn-color needs 6 hex digits like F3EAD8, got {a.yarn_color!r}")
        color = tuple(((int(h[i:i + 2], 16) / 255.0) ** 2.2) for i in (0, 2, 4))
    for o in meshes:
        bpy.ops.object.select_all(action="DESELECT")
        o.select_set(True)
        bpy.context.view_layer.objects.active = o
        st = o.kagibari
        st.stitch_width, st.row_height = w, w * 0.8
        try:
            st.look = a.look.upper()
            st.color_source = "SINGLE" if color else a.color_source.upper()
        except TypeError:
            fail(f"unknown --look {a.look} or --color-source {a.color_source}")
        st.color_count = a.colors
        if color:
            st.single_color = color
        if a.start.upper() not in AXES:
            fail(f"unknown --start {a.start} (use one of {', '.join(AXES)})")
        st.start_mode, st.start_axis = "AXIS", AXES[a.start.upper()]
        core.crochetify(bpy.context, o, log=lambda m: print(m, flush=True))
        total += st.get("kgb_stitches", 0)
        if st.get("kgb_aniso", 1.0) > 1.05:
            print(f"KAGIBARI WARNING {o.name}: non-uniform object scale, stitches will be stretched "
                  "(apply the scale first)", flush=True)
        for kv in a.set:
            set_input(o, kv)
    return total


def set_input(o, kv):
    """Set a live look input ("Yarn Thickness=0.35") on the Kagibari modifiers of o's crochet / fuzz objects."""
    if "=" not in kv:
        fail(f"--set needs NAME=VALUE, got {kv}")
    name, val = (t.strip() for t in kv.split("=", 1))
    done = False
    for ob in (o.kagibari.result, o.kagibari.fuzz):
        if ob is None:
            continue
        for m in ob.modifiers:
            if m.type != "NODES" or not m.node_group or not m.node_group.name.startswith("Kagibari"):
                continue
            for it in m.node_group.interface.items_tree:
                if getattr(it, "in_out", None) == "INPUT" and it.name.lower() == name.lower():
                    cur = m[it.identifier]
                    m[it.identifier] = (val.lower() in ("1", "true", "on", "yes")) if isinstance(cur, bool)                         else type(cur)(float(val))
                    done = True
            ob.update_tag()
    if not done:
        names = sorted({it.name for ob in (o.kagibari.result, o.kagibari.fuzz) if ob for m in ob.modifiers
                        if m.type == "NODES" and m.node_group for it in m.node_group.interface.items_tree
                        if getattr(it, "in_out", None) == "INPUT" and it.socket_type != "NodeSocketGeometry"
                        and it.socket_type not in ("NodeSocketObject", "NodeSocketMaterial")})
        fail(f"no look input called {name!r}; inputs: {', '.join(names)}")


def preview(meshes, a):
    scn = bpy.context.scene
    lo, hi = bbox(meshes)
    c = (lo + hi) / 2
    size = max((hi - lo).length, 1e-3)
    tgt = bpy.data.objects.new("KGB_PreviewTarget", None)
    scn.collection.objects.link(tgt)
    tgt.location = c
    cam = bpy.data.objects.new("KGB_PreviewCamera", bpy.data.cameras.new("KGB_PreviewCamera"))
    scn.collection.objects.link(cam)
    cam.data.lens = 55
    scn.render.resolution_x, scn.render.resolution_y = 1600, 1200
    vfov = 2 * math.atan(cam.data.sensor_width / 2 * 0.75 / cam.data.lens)  # sensor fit = width, 4:3
    dist = 0.5 * size / math.sin(vfov / 2) * 1.05  # bounding sphere fits the frame
    cam.location = c + Vector((0.45, -1.0, 0.35)).normalized() * dist
    cam.constraints.new("TRACK_TO").target = tgt
    scn.camera = cam
    for d, e, s in (((0.7, -0.6, 0.9), 30, 0.7), ((-0.8, -0.3, 0.3), 10, 0.9), ((-0.3, 0.9, 0.7), 18, 0.5)):
        lt = bpy.data.objects.new("KGB_PreviewLight", bpy.data.lights.new("KGB_PreviewLight", "AREA"))
        scn.collection.objects.link(lt)
        lt.location = c + Vector(d) * size * 1.5
        lt.data.energy, lt.data.size = e * (size / 0.4) ** 2, s * size
        lt.constraints.new("TRACK_TO").target = tgt
    if scn.world is None:
        scn.world = bpy.data.worlds.new("KGB_World")
    w = scn.world
    w.color = (0.62, 0.6, 0.6)
    bg = next((n for n in w.node_tree.nodes if n.type == "BACKGROUND"), None) if w.use_nodes and w.node_tree else None
    if bg:
        bg.inputs["Color"].default_value = (0.62, 0.6, 0.6, 1.0)
        bg.inputs["Strength"].default_value = 1.0
    scn.render.engine = "CYCLES"
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
        for kind in ("OPTIX", "CUDA", "METAL", "HIP", "ONEAPI"):
            try:
                prefs.compute_device_type = kind
                prefs.get_devices()
                if any(d.type == kind for d in prefs.devices):
                    for d in prefs.devices:
                        d.use = True
                    scn.cycles.device = "GPU"
                    break
            except TypeError:
                continue
    except KeyError:
        pass
    scn.cycles.samples = a.samples
    scn.cycles.use_denoising = True
    scn.render.resolution_percentage = a.preview_size
    scn.render.filepath = os.path.abspath(a.render)
    bpy.ops.render.render(write_still=True)


def main():
    a = args()
    if a.install:
        install(a.install)
        return
    k, core = addon()
    if a.imp:
        meshes = import_model(os.path.abspath(a.imp), a.fit)
    elif a.objects:
        names = [n.strip() for n in a.objects.split(",") if n.strip()]
        missing = [n for n in names if n not in bpy.data.objects]
        if missing:
            fail("objects not found: " + ", ".join(missing))
        meshes = [bpy.data.objects[n] for n in names if bpy.data.objects[n].type == "MESH"]
    else:
        meshes = [o for o in bpy.context.scene.objects if o.type == "MESH" and any(o.data.materials)
                  and not o.name.endswith(("_Crochet",))]
    if not meshes:
        fail("nothing to crochet: pass --import FILE or --objects A,B")
    if a.remove:
        for o in meshes:
            core.remove(o)
        msg = f"removed from {len(meshes)} object(s)"
    else:
        n = crochet(meshes, a, core)
        msg = f"{len(meshes)} object(s), {n} stitches, look {a.look.upper()}"
    if a.save:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.save))
        msg += f", saved {a.save}"
    if a.render:
        preview(meshes, a)  # after saving: the preview camera and lights stay out of the file
        msg += f", preview {a.render}"
    print("KAGIBARI OK " + msg, flush=True)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as ex:  # noqa: BLE001
        fail(f"{type(ex).__name__}: {ex}")
