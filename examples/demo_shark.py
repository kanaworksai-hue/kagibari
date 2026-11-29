# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Demo: build a plush shark with a 4-bone rig, Crochetify it with the add-on, render.

  blender -b --factory-startup --python-exit-code 1 -P examples/demo_shark.py -- <out_dir> [samples] [shots]
shots: comma list of hero,top_rest,top_pose,plush (default all). Also saves <out_dir>/shark_demo.blend
"""
import math
import os
import sys

import bpy
from mathutils import Vector

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import kagibari  # noqa: E402
from kagibari import core, nodes  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = os.path.abspath(argv[0] if argv else os.path.join(ROOT, "renders"))
SAMPLES = int(argv[1]) if len(argv) > 1 else 128
SHOTS = (argv[2] if len(argv) > 2 else "hero,top_rest,top_pose,plush").split(",")
os.makedirs(OUT, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
kagibari.register()
scn = bpy.context.scene

# ------------------------------------------------------------------ shark body (unioned ellipsoids)
parts = []


def ellip(co, size, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=1.0, location=co,
                                         rotation=tuple(math.radians(a) for a in rot))
    o = bpy.context.object
    o.scale = size
    parts.append(o)


ellip((0.03, 0, 0.0), (0.15, 0.085, 0.085))
ellip((0.13, 0, 0.004), (0.09, 0.075, 0.068))
ellip((-0.13, 0, 0.012), (0.12, 0.045, 0.048))
ellip((-0.25, 0, 0.055), (0.025, 0.016, 0.07), (0, -32, 0))
ellip((-0.245, 0, -0.025), (0.022, 0.016, 0.05), (0, 38, 0))
ellip((-0.005, 0, 0.10), (0.045, 0.016, 0.06), (0, -28, 0))
for s in (1, -1):
    ellip((0.05, s * 0.10, -0.055), (0.06, 0.018, 0.035), (s * -55, 15, s * 30))
bpy.ops.object.select_all(action="DESELECT")
for o in parts:
    o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]
bpy.ops.object.join()
body = bpy.context.object
body.name = "Shark"
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
m = body.modifiers.new("rm", "REMESH")
m.mode = "VOXEL"
m.voxel_size = 0.006
bpy.ops.object.modifier_apply(modifier="rm")
m = body.modifiers.new("sm", "SMOOTH")
m.iterations = 4
bpy.ops.object.modifier_apply(modifier="sm")
bpy.ops.object.shade_smooth()

# colour design as a colour attribute: blue-grey back, cream belly, dark fins
TOP, BELLY = Vector((0.20, 0.26, 0.38)), Vector((0.80, 0.77, 0.72))
ca = body.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
for v in body.data.vertices:
    p = v.co
    t = (p.z + 0.012 + 0.010 * math.sin(p.x * 60)) / 0.02
    belly = max(0.0, min(1.0, 0.5 - t))
    if p.x < -0.2 or abs(p.y) > 0.11:
        belly = 0.0
    ca.data[v.index].color = (*TOP.lerp(BELLY, belly), 1)
body.data.color_attributes.active_color = ca

# ------------------------------------------------------------------ rig
arm_d = bpy.data.armatures.new("SharkRig")
arm = bpy.data.objects.new("SharkRig", arm_d)
scn.collection.objects.link(arm)
bpy.ops.object.select_all(action="DESELECT")
bpy.context.view_layer.objects.active = arm
arm.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")
xs = [0.22, 0.08, -0.06, -0.17, -0.31]
prev = None
for i in range(4):
    b = arm_d.edit_bones.new(f"b{i}")
    b.head = (xs[i], 0, 0.01)
    b.tail = (xs[i + 1], 0, 0.01)
    if prev:
        b.parent = prev
        b.use_connect = True
    prev = b
bpy.ops.object.mode_set(mode="OBJECT")
bpy.ops.object.select_all(action="DESELECT")
body.select_set(True)
arm.select_set(True)
bpy.context.view_layer.objects.active = arm
bpy.ops.object.parent_set(type="ARMATURE_AUTO")
arm.hide_render = True

# button eyes on the head bone
eye_m = bpy.data.materials.new("Button")
eye_m.use_nodes = True
eye_m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.01, 0.01, 0.012, 1)
eye_m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.12
for s in (1, -1):
    ok, loc, nrm, _ = body.ray_cast(Vector((0.17, s * 0.4, 0.03)), Vector((0, -s, 0)))
    if not ok:
        continue
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0115, location=loc + nrm * 0.008)
    eye = bpy.context.object
    eye.data.materials.append(eye_m)
    bpy.ops.object.shade_smooth()
    bpy.ops.object.select_all(action="DESELECT")
    eye.select_set(True)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    arm.data.bones.active = arm.data.bones["b0"]
    bpy.ops.object.parent_set(type="BONE")

# ------------------------------------------------------------------ Kagibari
st = body.kagibari
st.color_source = "ATTRIBUTE"
st.start_axis = "POS_X"   # magic ring at the snout
st.color_count = 4
bpy.ops.object.select_all(action="DESELECT")
body.select_set(True)
bpy.context.view_layer.objects.active = body
res = core.crochetify(bpy.context, body)


def set_pose(on):
    for name, ang in (("b1", 14), ("b2", 22), ("b3", 30)):
        pb = arm.pose.bones[name]
        pb.rotation_mode = "XYZ"
        pb.rotation_euler = (0, 0, math.radians(ang if on else 0))
    pb = arm.pose.bones["b0"]
    pb.rotation_mode = "XYZ"
    pb.rotation_euler = (math.radians(-6), 0, math.radians(-8)) if on else (0, 0, 0)


# ------------------------------------------------------------------ studio
tgt = bpy.data.objects.new("Target", None)
scn.collection.objects.link(tgt)
tgt.location = (-0.01, 0, 0)
bpy.ops.object.camera_add(location=(0.55, -0.85, 0.22))
cam = bpy.context.object
scn.camera = cam
cam.data.lens = 60
cam.constraints.new("TRACK_TO").target = tgt
for loc, en, size in [((0.7, -0.6, 0.9), 22, 0.7), ((-0.8, -0.3, 0.2), 7, 0.9), ((-0.3, 0.9, 0.7), 14, 0.5)]:
    bpy.ops.object.light_add(type="AREA", location=loc)
    lt = bpy.context.object
    lt.data.energy = en
    lt.data.size = size
    lt.constraints.new("TRACK_TO").target = tgt
world = bpy.data.worlds.new("Studio")
scn.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.36, 0.36, 0.37, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.5

scn.render.engine = "CYCLES"
prefs = bpy.context.preferences.addons["cycles"].preferences
try:
    prefs.compute_device_type = "OPTIX"
    prefs.get_devices()
    for d in prefs.devices:
        d.use = True
    scn.cycles.device = "GPU"
except Exception as ex:  # noqa: BLE001
    print("GPU setup failed:", ex)
scn.cycles.samples = SAMPLES
scn.cycles.use_denoising = True
scn.render.resolution_x, scn.render.resolution_y = 1200, 900
scn.view_settings.view_transform = "AgX"
scn.view_settings.look = "AgX - Medium High Contrast"

set_pose(True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "shark_demo.blend"))
for shot in SHOTS:
    if shot == "hero":
        cam.location = (0.55, -0.85, 0.22)
        set_pose(True)
    elif shot == "plush":
        cam.location = (0.55, -0.85, 0.22)
        set_pose(True)
        st.look = "PLUSH"
        core.crochetify(bpy.context, body)
    else:
        cam.location = (-0.02, 0.0, 1.3)
        set_pose(shot == "top_pose")
    scn.render.filepath = os.path.join(OUT, f"shark_{shot}.png")
    bpy.ops.render.render(write_still=True)
    print("rendered", scn.render.filepath)
