# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Geometry Nodes groups + materials.

"Kagibari Crochet" runs on the generated stitch-point object (mesh, parented to the source):
  * reads the evaluated (deformed) source through Object Info and its `rest_position`
  * moves every stitch point (laid out in rest pose) onto the deformed surface and rebuilds the
    stitch frame there -> follows armatures, shape keys, any deform modifier
  * instances a single-crochet "V" made from two Bezier legs swept with a circle
  * core: the deformed source with a darkened yarn colour, closes the gaps between stitches
"Kagibari Fuzz" runs on a separate Curves object (Blender 5.0 does not render GN hair curves that
a mesh object outputs): fibres distributed on the REST surface (stable while animating), moved to
the deformed surface, coloured like the nearest stitch.
Sockets are always addressed by name (Blender adds sockets between versions).
"""
import bpy

GROUP_VERSION = 2
ATTR_COL = "kgb_col"
ATTR_TAN = "kgb_tan"
ATTR_RND = "kgb_rnd"

# (name, socket type, default, min, max, subtype, description)
CROCHET_INPUTS = [
    ("Source", "NodeSocketObject", None, None, None, None, "Mesh the stitches are wrapped around"),
    ("Stitch Width", "NodeSocketFloat", 0.012, 0.0005, 1.0, "DISTANCE", "Width of one stitch (set by Crochetify)"),
    ("Row Height", "NodeSocketFloat", 0.0095, 0.0005, 1.0, "DISTANCE", "Height of one round (set by Crochetify)"),
    ("Yarn Thickness", "NodeSocketFloat", 0.28, 0.05, 0.6, "FACTOR", "Yarn radius relative to the stitch width"),
    ("Stitch Puff", "NodeSocketFloat", 0.55, 0.0, 1.5, "FACTOR", "How far the stitch loops bulge out, relative to the row height"),
    ("Size Jitter", "NodeSocketFloat", 0.1, 0.0, 0.5, "FACTOR", "Random size variation, hand-made look"),
    ("Angle Jitter", "NodeSocketFloat", 0.12, 0.0, 1.0, "ANGLE", "Random twist of each stitch"),
    ("Yarn Material", "NodeSocketMaterial", None, None, None, None, ""),
    ("Core", "NodeSocketBool", True, None, None, None, "Render the stuffed body under the stitches"),
    ("Core Material", "NodeSocketMaterial", None, None, None, None, ""),
]
FUZZ_INPUTS = [
    ("Source", "NodeSocketObject", None, None, None, None, "Mesh the stitches are wrapped around"),
    ("Crochet", "NodeSocketObject", None, None, None, None, "Generated stitch object (fibre colours)"),
    ("Fuzz in Viewport", "NodeSocketBool", False, None, None, None, "Fuzz is heavy; off in the viewport by default"),
    ("Fuzz Density", "NodeSocketFloat", 300.0, 0.0, 3000.0, None, "Fibres per square centimetre"),
    ("Fuzz Root", "NodeSocketFloat", 0.003, 0.0, 0.1, "DISTANCE", "Height above the body where fibres start"),
    ("Fuzz Tip", "NodeSocketFloat", 0.015, 0.0, 0.2, "DISTANCE", "Height above the body where the longest fibres end"),
    ("Fuzz Thickness", "NodeSocketFloat", 0.0001, 0.000005, 0.002, "DISTANCE", "Fibre radius"),
    ("Fuzz Spread", "NodeSocketFloat", 1.1, 0.0, 1.57, "ANGLE", "Random tilt of fibres away from the normal"),
    ("Fuzz Material", "NodeSocketMaterial", None, None, None, None, ""),
]
GROUPS = {"crochet": ("Kagibari Crochet", CROCHET_INPUTS), "fuzz": ("Kagibari Fuzz", FUZZ_INPUTS)}


def socket_id(group, name):
    for item in group.interface.items_tree:
        if item.item_type == "SOCKET" and item.in_out == "INPUT" and item.name == name:
            return item.identifier
    raise KeyError(name)


def si(node, name):
    """Enabled input socket by name (several nodes keep hidden same-named sockets per data type)."""
    for s in node.inputs:
        if s.name == name and s.enabled:
            return s
    return node.inputs[name]


def so(node, name):
    for s in node.outputs:
        if s.name == name and s.enabled:
            return s
    return node.outputs[name]


# --------------------------------------------------------------------------- helpers
class _B:
    def __init__(self, ng):
        self.ng = ng
        self.x = 0

    def n(self, idname, **props):
        node = self.ng.nodes.new(idname)
        for k, v in props.items():
            setattr(node, k, v)
        node.location = (self.x, 0)
        self.x += 40
        return node

    def link(self, a, b):
        self.ng.links.new(a, b)

    def named(self, name, dtype):
        na = self.n("GeometryNodeInputNamedAttribute", data_type=dtype)
        si(na, "Name").default_value = name
        return na

    def store(self, geo, name, dtype, value, domain="POINT"):
        st = self.n("GeometryNodeStoreNamedAttribute", data_type=dtype, domain=domain)
        si(st, "Name").default_value = name
        self.link(geo, si(st, "Geometry"))
        self.link(value, si(st, "Value"))
        return so(st, "Geometry")

    def vmath(self, op, a=None, b=None, scale=None):
        node = self.n("ShaderNodeVectorMath", operation=op)
        if a is not None:
            self._feed(node.inputs[0], a)
        if b is not None:
            self._feed(node.inputs[1], b)
        if scale is not None:
            self._feed(si(node, "Scale"), scale)
        return so(node, "Vector") if op not in ("LENGTH", "DOT_PRODUCT", "DISTANCE") else so(node, "Value")

    def math(self, op, a, b=None):
        node = self.n("ShaderNodeMath", operation=op)
        self._feed(node.inputs[0], a)
        if b is not None:
            self._feed(node.inputs[1], b)
        return so(node, "Value")

    def combine(self, x=0.0, y=0.0, z=0.0):
        node = self.n("ShaderNodeCombineXYZ")
        for sock, v in zip(("X", "Y", "Z"), (x, y, z)):
            self._feed(si(node, sock), v)
        return so(node, "Vector")

    def _feed(self, sock, v):
        if isinstance(v, bpy.types.NodeSocket):
            self.link(v, sock)
        else:
            sock.default_value = v


def build_group(kind="crochet"):
    name, inputs = GROUPS[kind]
    ng = bpy.data.node_groups.get(name)
    if ng is not None and ng.get("kagibari_version") == GROUP_VERSION:
        return ng
    if ng is None:
        ng = bpy.data.node_groups.new(name, "GeometryNodeTree")
    ng.nodes.clear()
    ng.interface.clear()  # identifiers change: callers re-assign every modifier input afterwards
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    for sname, stype, default, lo, hi, sub, desc in inputs:
        s = ng.interface.new_socket(sname, in_out="INPUT", socket_type=stype)
        s.description = desc
        if default is not None:
            s.default_value = default
        if lo is not None:
            s.min_value, s.max_value = lo, hi
        if sub:
            s.subtype = sub
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    ng["kagibari_version"] = GROUP_VERSION
    (_build_crochet if kind == "crochet" else _build_fuzz)(ng)
    return ng


def _source_block(b, I):  # noqa: E741
    """Evaluated source with kgb_defpos / kgb_defnrm stored, and its rest-position field."""
    info = b.n("GeometryNodeObjectInfo", transform_space="ORIGINAL")
    b.link(I["Source"], si(info, "Object"))
    src = b.n("GeometryNodeRealizeInstances")
    b.link(so(info, "Geometry"), si(src, "Geometry"))
    rest = b.named("rest_position", "FLOAT_VECTOR")
    pos = so(b.n("GeometryNodeInputPosition"), "Position")
    rest_sw = b.n("GeometryNodeSwitch", input_type="VECTOR")
    b.link(so(rest, "Exists"), si(rest_sw, "Switch"))
    b.link(pos, si(rest_sw, "False"))
    b.link(so(rest, "Attribute"), si(rest_sw, "True"))
    body = b.store(so(src, "Geometry"), "kgb_defpos", "FLOAT_VECTOR", pos)
    body = b.store(body, "kgb_defnrm", "FLOAT_VECTOR", so(b.n("GeometryNodeInputNormal"), "Normal"))
    return body, so(rest_sw, "Output")


def _to_rest(b, body, rest_pos):
    rs = b.n("GeometryNodeSetPosition")
    b.link(body, si(rs, "Geometry"))
    b.link(rest_pos, si(rs, "Position"))
    return so(rs, "Geometry")


# --------------------------------------------------------------------------- crochet group
def _build_crochet(ng):
    b = _B(ng)
    gi = b.n("NodeGroupInput")
    go = b.n("NodeGroupOutput")
    I = gi.outputs  # noqa: E741
    body, rest_pos = _source_block(b, I)

    # body colour = colour of the nearest stitch (looked up in rest space)
    near = b.n("GeometryNodeSampleNearest", domain="POINT")
    b.link(I["Geometry"], si(near, "Geometry"))
    b.link(rest_pos, si(near, "Sample Position"))
    sidx = b.n("GeometryNodeSampleIndex", data_type="FLOAT_COLOR", domain="POINT")
    b.link(I["Geometry"], si(sidx, "Geometry"))
    b.link(so(b.named(ATTR_COL, "FLOAT_COLOR"), "Attribute"), si(sidx, "Value"))
    b.link(so(near, "Index"), si(sidx, "Index"))
    body_def = b.store(body, ATTR_COL, "FLOAT_COLOR", so(sidx, "Value"))
    body_rest = _to_rest(b, body_def, rest_pos)

    def sample_surface(value_name, at, dtype="FLOAT_VECTOR"):
        s = b.n("GeometryNodeSampleNearestSurface", data_type=dtype)
        b.link(body_rest, si(s, "Mesh"))
        b.link(so(b.named(value_name, dtype), "Attribute"), si(s, "Value"))
        b.link(at, si(s, "Sample Position"))
        return so(s, "Value")

    # ---- stitches: rest layout -> deformed surface ----------------------------------------
    p = so(b.n("GeometryNodeInputPosition"), "Position")
    tan = so(b.named(ATTR_TAN, "FLOAT_VECTOR"), "Attribute")
    probe = b.vmath("ADD", p, b.vmath("SCALE", tan, scale=I["Stitch Width"]))
    d0 = sample_surface("kgb_defpos", p)
    d1 = sample_surface("kgb_defpos", probe)
    dn = sample_surface("kgb_defnrm", p)
    a2r = b.n("FunctionNodeAxesToRotation", primary_axis="Z", secondary_axis="X")
    b.link(dn, si(a2r, "Primary Axis"))
    b.link(b.vmath("SUBTRACT", d1, d0), si(a2r, "Secondary Axis"))
    # hand-made twist
    rnd = so(b.named(ATTR_RND, "FLOAT"), "Attribute")
    twist = b.math("MULTIPLY", b.math("SUBTRACT", rnd, 0.5), b.math("MULTIPLY", I["Angle Jitter"], 2.0))
    e2r = b.n("FunctionNodeEulerToRotation")
    b.link(b.combine(0.0, 0.0, twist), si(e2r, "Euler"))
    rr = b.n("FunctionNodeRotateRotation", rotation_space="LOCAL")
    b.link(so(a2r, "Rotation"), si(rr, "Rotation"))
    b.link(so(e2r, "Rotation"), si(rr, "Rotate By"))
    pts = b.store(I["Geometry"], "kgb_rot", "QUATERNION", so(rr, "Rotation"))
    move = b.n("GeometryNodeSetPosition")
    b.link(pts, si(move, "Geometry"))
    b.link(d0, si(move, "Position"))

    # ---- stitch geometry: two legs of a "V" ------------------------------------------------
    w, h = I["Stitch Width"], I["Row Height"]
    puff = b.math("MULTIPLY", h, I["Stitch Puff"])
    legs = b.n("GeometryNodeJoinGeometry")
    for side in (-1.0, 1.0):
        bez = b.n("GeometryNodeCurveQuadraticBezier")
        si(bez, "Resolution").default_value = 8
        b.link(b.combine(b.math("MULTIPLY", w, 0.5 * side), b.math("MULTIPLY", h, 0.62), 0.0), si(bez, "Start"))
        b.link(b.combine(b.math("MULTIPLY", w, 0.30 * side), b.math("MULTIPLY", h, 0.05), puff), si(bez, "Middle"))
        b.link(b.combine(b.math("MULTIPLY", w, 0.04 * side), b.math("MULTIPLY", h, -0.58), 0.0), si(bez, "End"))
        b.link(so(bez, "Curve"), si(legs, "Geometry"))
    prof = b.n("GeometryNodeCurvePrimitiveCircle", mode="RADIUS")
    si(prof, "Resolution").default_value = 8
    b.link(b.math("MULTIPLY", w, I["Yarn Thickness"]), si(prof, "Radius"))
    tube = b.n("GeometryNodeCurveToMesh")
    b.link(so(legs, "Geometry"), si(tube, "Curve"))
    b.link(so(prof, "Curve"), si(tube, "Profile Curve"))
    smooth = b.n("GeometryNodeSetShadeSmooth")
    b.link(so(tube, "Mesh"), si(smooth, "Geometry"))
    ymat = b.n("GeometryNodeSetMaterial")
    b.link(so(smooth, "Geometry"), si(ymat, "Geometry"))
    b.link(I["Yarn Material"], si(ymat, "Material"))

    sj = b.n("FunctionNodeRandomValue", data_type="FLOAT")
    si(sj, "Seed").default_value = 11
    b.link(b.math("SUBTRACT", 1.0, I["Size Jitter"]), si(sj, "Min"))
    b.link(b.math("ADD", 1.0, I["Size Jitter"]), si(sj, "Max"))
    inst = b.n("GeometryNodeInstanceOnPoints")
    b.link(so(move, "Geometry"), si(inst, "Points"))
    b.link(so(ymat, "Geometry"), si(inst, "Instance"))
    b.link(so(b.named("kgb_rot", "QUATERNION"), "Attribute"), si(inst, "Rotation"))
    b.link(so(sj, "Value"), si(inst, "Scale"))

    # ---- core ----------------------------------------------------------------------------------
    cmat = b.n("GeometryNodeSetMaterial")
    b.link(body_def, si(cmat, "Geometry"))
    b.link(I["Core Material"], si(cmat, "Material"))
    csw = b.n("GeometryNodeSwitch", input_type="GEOMETRY")
    b.link(I["Core"], si(csw, "Switch"))
    b.link(so(cmat, "Geometry"), si(csw, "True"))

    join = b.n("GeometryNodeJoinGeometry")
    for g in (so(inst, "Instances"), so(csw, "Output")):
        b.link(g, si(join, "Geometry"))
    b.link(so(join, "Geometry"), si(go, "Geometry"))


# --------------------------------------------------------------------------- fuzz group
def _build_fuzz(ng):
    b = _B(ng)
    gi = b.n("NodeGroupInput")
    go = b.n("NodeGroupOutput")
    I = gi.outputs  # noqa: E741
    body, rest_pos = _source_block(b, I)
    body_rest = _to_rest(b, body, rest_pos)

    dens = b.math("MULTIPLY", I["Fuzz Density"], 10000.0)  # per cm^2 -> per m^2 (local units)
    dist = b.n("GeometryNodeDistributePointsOnFaces", distribute_method="RANDOM")
    b.link(body_rest, si(dist, "Mesh"))
    b.link(dens, si(dist, "Density"))
    fmove = b.n("GeometryNodeSetPosition")
    b.link(so(dist, "Points"), si(fmove, "Geometry"))
    b.link(so(b.named("kgb_defpos", "FLOAT_VECTOR"), "Attribute"), si(fmove, "Position"))
    align = b.n("FunctionNodeAlignRotationToVector", axis="Z")
    b.link(so(b.named("kgb_defnrm", "FLOAT_VECTOR"), "Attribute"), si(align, "Vector"))
    tilt_r = b.n("FunctionNodeRandomValue", data_type="FLOAT_VECTOR")
    si(tilt_r, "Seed").default_value = 3
    neg = b.math("MULTIPLY", I["Fuzz Spread"], -1.0)
    b.link(b.combine(neg, neg, -3.1416), si(tilt_r, "Min"))
    b.link(b.combine(I["Fuzz Spread"], I["Fuzz Spread"], 3.1416), si(tilt_r, "Max"))
    te = b.n("FunctionNodeEulerToRotation")
    b.link(so(tilt_r, "Value"), si(te, "Euler"))
    frot = b.n("FunctionNodeRotateRotation", rotation_space="LOCAL")
    b.link(so(align, "Rotation"), si(frot, "Rotation"))
    b.link(so(te, "Rotation"), si(frot, "Rotate By"))
    # fibre: 3 points so it can bend a little; root inside the stitch layer
    line = b.n("GeometryNodeCurvePrimitiveLine")
    b.link(b.combine(0.0, 0.0, I["Fuzz Root"]), si(line, "Start"))
    b.link(b.combine(0.0, 0.0, I["Fuzz Tip"]), si(line, "End"))
    res = b.n("GeometryNodeResampleCurve")
    b.link(so(line, "Curve"), si(res, "Curve"))
    si(res, "Count").default_value = 3
    lscale = b.n("FunctionNodeRandomValue", data_type="FLOAT")
    si(lscale, "Min").default_value = 0.55
    si(lscale, "Max").default_value = 1.0
    si(lscale, "Seed").default_value = 7
    finst = b.n("GeometryNodeInstanceOnPoints")
    b.link(so(fmove, "Geometry"), si(finst, "Points"))
    b.link(so(res, "Curve"), si(finst, "Instance"))
    b.link(so(frot, "Rotation"), si(finst, "Rotation"))
    b.link(so(lscale, "Value"), si(finst, "Scale"))
    freal = b.n("GeometryNodeRealizeInstances")
    b.link(so(finst, "Instances"), si(freal, "Geometry"))
    frad = b.n("GeometryNodeSetCurveRadius")
    b.link(so(freal, "Geometry"), si(frad, "Curve"))
    b.link(I["Fuzz Thickness"], si(frad, "Radius"))
    fmat = b.n("GeometryNodeSetMaterial")
    b.link(so(frad, "Curve"), si(fmat, "Geometry"))
    b.link(I["Fuzz Material"], si(fmat, "Material"))

    # colour: nearest stitch of the generated crochet object (deformed space)
    cinfo = b.n("GeometryNodeObjectInfo", transform_space="ORIGINAL")
    b.link(I["Crochet"], si(cinfo, "Object"))
    sep = b.n("GeometryNodeSeparateComponents")
    b.link(so(cinfo, "Geometry"), si(sep, "Geometry"))
    i2p = b.n("GeometryNodeInstancesToPoints")
    b.link(so(sep, "Instances"), si(i2p, "Instances"))
    near = b.n("GeometryNodeSampleNearest", domain="POINT")
    b.link(so(i2p, "Points"), si(near, "Geometry"))
    sidx = b.n("GeometryNodeSampleIndex", data_type="FLOAT_COLOR", domain="POINT")
    b.link(so(i2p, "Points"), si(sidx, "Geometry"))
    b.link(so(b.named(ATTR_COL, "FLOAT_COLOR"), "Attribute"), si(sidx, "Value"))
    b.link(so(near, "Index"), si(sidx, "Index"))
    colored = b.store(so(fmat, "Geometry"), ATTR_COL, "FLOAT_COLOR", so(sidx, "Value"))

    # on/off: always in renders, in the viewport only when asked
    isvp = b.n("GeometryNodeIsViewport")
    not_vp = b.n("FunctionNodeBooleanMath", operation="NOT")
    b.link(so(isvp, "Is Viewport"), not_vp.inputs[0])
    show = b.n("FunctionNodeBooleanMath", operation="OR")
    b.link(so(not_vp, "Boolean"), show.inputs[0])
    b.link(I["Fuzz in Viewport"], show.inputs[1])
    fsw = b.n("GeometryNodeSwitch", input_type="GEOMETRY")
    b.link(so(show, "Boolean"), si(fsw, "Switch"))
    b.link(colored, si(fsw, "True"))
    b.link(so(fsw, "Output"), si(go, "Geometry"))


# --------------------------------------------------------------------------- materials
def _mat(name):
    m = bpy.data.materials.get(name)
    if m is None:
        m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.node_tree.nodes.clear()
    return m, m.node_tree.nodes, m.node_tree.links


def make_yarn_material(name="Kagibari Yarn"):
    m, ns, ln = _mat(name)
    out = ns.new("ShaderNodeOutputMaterial")
    bsdf = ns.new("ShaderNodeBsdfPrincipled")
    ln.new(so(bsdf, "BSDF"), si(out, "Surface"))
    si(bsdf, "Roughness").default_value = 0.9
    si(bsdf, "Sheen Weight").default_value = 0.6
    si(bsdf, "Sheen Roughness").default_value = 0.4
    si(bsdf, "Subsurface Weight").default_value = 0.1
    si(bsdf, "Subsurface Radius").default_value = (0.003, 0.002, 0.0015)
    # plied yarn: diagonal bands in instance object space
    tc = ns.new("ShaderNodeTexCoord")
    wave = ns.new("ShaderNodeTexWave")
    wave.wave_type = "BANDS"
    wave.bands_direction = "DIAGONAL"
    si(wave, "Scale").default_value = 230.0
    si(wave, "Distortion").default_value = 1.5
    ln.new(so(tc, "Object"), si(wave, "Vector"))
    bump = ns.new("ShaderNodeBump")
    si(bump, "Strength").default_value = 0.5
    ln.new(so(wave, "Fac"), si(bump, "Height"))
    ln.new(so(bump, "Normal"), si(bsdf, "Normal"))
    attr = ns.new("ShaderNodeAttribute")
    attr.attribute_type = "INSTANCER"
    attr.attribute_name = ATTR_COL
    mul = ns.new("ShaderNodeMix")
    mul.data_type = "RGBA"
    mul.blend_type = "MULTIPLY"
    si(mul, "Factor").default_value = 0.3
    ln.new(so(attr, "Color"), si(mul, "A"))
    ln.new(so(wave, "Color"), si(mul, "B"))
    ln.new(so(mul, "Result"), si(bsdf, "Base Color"))
    return m


def make_fuzz_material(name="Kagibari Fuzz"):
    m, ns, ln = _mat(name)
    out = ns.new("ShaderNodeOutputMaterial")
    hb = ns.new("ShaderNodeBsdfHairPrincipled")
    hb.parametrization = "COLOR"
    si(hb, "Roughness").default_value = 0.45
    si(hb, "Radial Roughness").default_value = 0.9
    attr = ns.new("ShaderNodeAttribute")
    attr.attribute_name = ATTR_COL
    ln.new(so(attr, "Color"), si(hb, "Color"))
    ln.new(so(hb, "BSDF"), si(out, "Surface"))
    return m


def make_core_material(name="Kagibari Core"):
    m, ns, ln = _mat(name)
    out = ns.new("ShaderNodeOutputMaterial")
    bsdf = ns.new("ShaderNodeBsdfPrincipled")
    si(bsdf, "Roughness").default_value = 1.0
    ln.new(so(bsdf, "BSDF"), si(out, "Surface"))
    attr = ns.new("ShaderNodeAttribute")
    attr.attribute_name = ATTR_COL
    dk = ns.new("ShaderNodeMix")
    dk.data_type = "RGBA"
    dk.blend_type = "MULTIPLY"
    si(dk, "Factor").default_value = 1.0
    si(dk, "B").default_value = (0.65, 0.65, 0.65, 1.0)  # gaps read as yarn in shadow, not black holes
    ln.new(so(attr, "Color"), si(dk, "A"))
    ln.new(so(dk, "Result"), si(bsdf, "Base Color"))
    return m
