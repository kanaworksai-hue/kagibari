# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Kagibari (かぎ針) — one-click amigurumi (crochet) and plush look for any mesh, rigged characters included.

by KanaWorks_AI · Tokyo AI Visuals LLC · https://x.com/KanaWorks_AI
Redistribution or modification must keep the attribution in NOTICE.md (GPLv3 section 7(b)).
UI: 3D Viewport > Sidebar (N) > Kagibari.
"""
import bpy
from bpy.props import (BoolProperty, EnumProperty, FloatProperty, FloatVectorProperty, IntProperty,
                       PointerProperty)

from . import core, nodes, translations
from .translations import CTX, iface, tip

AXIS_ITEMS = [
    ("AUTO", "Auto", "Tip of each piece along its longest axis"),
    ("POS_X", "+X", ""), ("NEG_X", "-X", ""),
    ("POS_Y", "+Y", ""), ("NEG_Y", "-Y", ""),
    ("POS_Z", "+Z", ""), ("NEG_Z", "-Z", ""),
]


class KAGIBARI_Settings(bpy.types.PropertyGroup):
    look: EnumProperty(translation_context=CTX, name="Look", items=[
        ("CROCHET", "Crochet", "Yarn stitches with a light fibre halo (amigurumi)"),
        ("PLUSH", "Plush", "Dense fur over the stitches (fleece / minky plush toy)"),
    ], default="CROCHET")
    stitch_width: FloatProperty(translation_context=CTX, name="Stitch Width", default=0.012, min=0.0005, soft_max=0.1, subtype="DISTANCE",
                                unit="LENGTH", precision=4, description="Width of one stitch in world units")
    row_height: FloatProperty(translation_context=CTX, name="Row Height", default=0.0095, min=0.0005, soft_max=0.1, subtype="DISTANCE",
                              unit="LENGTH", precision=4, description="Distance between crochet rounds")
    start_mode: EnumProperty(translation_context=CTX, name="Start", items=[
        ("AXIS", "Axis", "Start every piece at its tip along an axis"),
        ("CURSOR", "3D Cursor", "Start the piece nearest to the 3D cursor at the cursor"),
    ], default="AXIS", description="Where the first round (magic ring) is")
    start_axis: EnumProperty(translation_context=CTX, name="Axis", items=AXIS_ITEMS, default="AUTO")
    color_source: EnumProperty(translation_context=CTX, name="Color", items=[
        ("MATERIAL", "Material", "Base Color of the materials (image textures are sampled by UV)"),
        ("ATTRIBUTE", "Color Attribute", "Active color attribute (vertex colors)"),
        ("SINGLE", "Single", "One yarn color"),
    ], default="MATERIAL")
    single_color: FloatVectorProperty(translation_context=CTX, name="Yarn Color", subtype="COLOR", size=3, min=0.0, max=1.0,
                                      default=(0.35, 0.45, 0.6))
    color_count: IntProperty(translation_context=CTX, name="Yarn Colors", default=8, min=0, max=32,
                             description="Reduce to this many yarn colors (0 = keep every color)")
    seed: IntProperty(translation_context=CTX, name="Seed", default=0, min=0)
    result: PointerProperty(type=bpy.types.Object)
    fuzz: PointerProperty(type=bpy.types.Object)
    yarn_material: PointerProperty(type=bpy.types.Material)
    fuzz_material: PointerProperty(type=bpy.types.Material)
    core_material: PointerProperty(type=bpy.types.Material)


def _source(context):
    ob = context.active_object
    if ob is None:
        return None
    # the generated object points back to its source
    par = ob.parent
    if par is not None and par.type == "MESH" and ob in (par.kagibari.result, par.kagibari.fuzz):
        return par
    return ob if ob.type == "MESH" else None


class KAGIBARI_OT_crochetify(bpy.types.Operator):
    bl_idname = "kagibari.crochetify"
    bl_label = "Crochetify"
    bl_translation_context = CTX
    bl_description = "Cover the active mesh with crochet stitches (rebuilds if it already has them)"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return _source(context) is not None and context.mode == "OBJECT"

    def execute(self, context):
        ob = _source(context)
        try:
            res = core.crochetify(context, ob, cursor_world=context.scene.cursor.location.copy(),
                                  log=lambda m: print(m))
        except Exception as ex:  # report instead of a traceback dialog
            self.report({"ERROR"}, "Kagibari: " + tip(str(ex)))
            return {"CANCELLED"}
        n = ob.kagibari.get("kgb_stitches", 0)
        msg = iface("Kagibari: {} stitches").format(n)
        if ob.kagibari.get("kgb_aniso", 1.0) > 1.01:
            msg += " (" + tip("non-uniform object scale: stitches will be stretched, apply scale first") + ")"
            self.report({"WARNING"}, msg)
        else:
            self.report({"INFO"}, msg)
        return {"FINISHED"}


class KAGIBARI_OT_remove(bpy.types.Operator):
    bl_idname = "kagibari.remove"
    bl_label = "Remove Crochet"
    bl_translation_context = CTX
    bl_description = "Delete the crochet object and restore the source object's visibility"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        ob = _source(context)
        return ob is not None and ob.kagibari.result is not None

    def execute(self, context):
        core.remove(_source(context))
        return {"FINISHED"}


class KAGIBARI_PT_main(bpy.types.Panel):
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Kagibari"
    bl_label = "Kagibari Crochet"
    bl_translation_context = CTX

    def draw(self, context):
        lay = self.layout
        ob = _source(context)
        if ob is None:
            lay.label(text="Select a mesh object", text_ctxt=CTX, icon="INFO")
            return
        st = ob.kagibari
        lay.prop(st, "look", expand=True)
        col = lay.column(align=True)
        col.prop(st, "stitch_width")
        col.prop(st, "row_height")
        col = lay.column(align=True)
        col.prop(st, "start_mode")
        if st.start_mode == "AXIS":
            col.prop(st, "start_axis")
        col = lay.column(align=True)
        col.prop(st, "color_source")
        if st.color_source == "SINGLE":
            col.prop(st, "single_color")
        col.prop(st, "color_count")
        col.prop(st, "seed")
        row = lay.row(align=True)
        row.scale_y = 1.6
        row.operator("kagibari.crochetify", icon="MOD_PARTICLES",
                     text="Rebuild" if st.result else "Crochetify", text_ctxt=CTX)
        if st.result:
            lay.operator("kagibari.remove", icon="X")
            lay.label(text=iface("{} stitches").format(st.get("kgb_stitches", 0)), translate=False)


class KAGIBARI_PT_look(bpy.types.Panel):
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Kagibari"
    bl_label = "Look (live)"
    bl_translation_context = CTX
    bl_parent_id = "KAGIBARI_PT_main"

    @classmethod
    def poll(cls, context):
        ob = _source(context)
        return ob is not None and ob.kagibari.result is not None and ob.kagibari.result.modifiers.get("Kagibari")

    def draw(self, context):
        ob = _source(context)
        st = ob.kagibari
        col = self.layout.column()
        mod = st.result.modifiers["Kagibari"]
        for name in ("Yarn Thickness", "Stitch Puff", "Size Jitter", "Angle Jitter", "Core"):
            _prop(col, mod, name)
        fz = st.fuzz
        if fz is not None and fz.modifiers.get("Kagibari"):
            col.separator()
            row = col.row()
            row.prop(fz, "hide_render", text="Fuzz off in renders", text_ctxt=CTX, toggle=False)
            fmod = fz.modifiers["Kagibari"]
            for name in ("Fuzz in Viewport", "Fuzz Density", "Fuzz Root", "Fuzz Tip", "Fuzz Thickness", "Fuzz Spread"):
                _prop(col, fmod, name)


class KAGIBARI_PT_about(bpy.types.Panel):
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Kagibari"
    bl_label = "About"
    bl_translation_context = CTX
    bl_parent_id = "KAGIBARI_PT_main"
    bl_options = {"DEFAULT_CLOSED"}

    def draw(self, context):
        col = self.layout.column(align=True)
        col.label(text="Kagibari by KanaWorks_AI", translate=False)
        col.operator("wm.url_open", text=iface("Free add-ons (GitHub)"), translate=False,
                     icon="URL").url = "https://github.com/kanaworksai-hue"
        col.operator("wm.url_open", text="X @KanaWorks_AI", translate=False,
                     icon="URL").url = "https://x.com/KanaWorks_AI"


def _prop(layout, mod, name):
    try:
        layout.prop(mod, f'["{nodes.socket_id(mod.node_group, name)}"]', text=name, text_ctxt=CTX)
    except KeyError:
        pass


classes = (KAGIBARI_Settings, KAGIBARI_OT_crochetify, KAGIBARI_OT_remove, KAGIBARI_PT_main, KAGIBARI_PT_look,
           KAGIBARI_PT_about)


def register():
    translations.register()
    for c in classes:
        bpy.utils.register_class(c)
    bpy.types.Object.kagibari = PointerProperty(type=KAGIBARI_Settings)


def unregister():
    del bpy.types.Object.kagibari
    for c in reversed(classes):
        bpy.utils.unregister_class(c)
    translations.unregister()
