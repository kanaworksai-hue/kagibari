# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Per-stitch yarn colour from the source object's look.

Modes
  MATERIAL   Base Color of each material slot: image texture (via UV) or flat colour
  ATTRIBUTE  the active colour attribute (vertex colours)
  SINGLE     one colour
Optionally the colours are reduced to N yarn colours (k-means), because real amigurumi uses a
handful of flat yarns, not gradients.
All colours are scene-linear RGB.
"""
import numpy as np


def srgb_to_linear(c):
    c = np.asarray(c, dtype=np.float64)
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


# --------------------------------------------------------------------------- material analysis
_PASS_THROUGH = {"ShaderNodeMix", "ShaderNodeMixRGB", "ShaderNodeHueSaturation", "ShaderNodeGamma",
                 "ShaderNodeBrightContrast", "ShaderNodeRGBCurve", "ShaderNodeInvert"}


def _find_image(socket, depth=0):
    """Follow links upstream from a colour socket to the first Image Texture node."""
    if depth > 4 or not socket.is_linked:
        return None
    node = socket.links[0].from_node
    if node.bl_idname == "ShaderNodeTexImage" and node.image is not None:
        return node
    if node.bl_idname in _PASS_THROUGH:
        for inp in node.inputs:
            if inp.type == "RGBA":
                found = _find_image(inp, depth + 1)
                if found:
                    return found
    return None


def material_source(mat):
    """('IMAGE', image, uv_map_name) or ('FLAT', rgb) for one material."""
    if mat is None:
        return ("FLAT", (0.8, 0.8, 0.8))
    if mat.node_tree is not None:
        out = next((n for n in mat.node_tree.nodes if n.bl_idname == "ShaderNodeOutputMaterial" and n.is_active_output), None)
        if out is None:
            out = next((n for n in mat.node_tree.nodes if n.bl_idname == "ShaderNodeOutputMaterial"), None)
        shader = out.inputs["Surface"].links[0].from_node if out and out.inputs["Surface"].is_linked else None
        if shader is not None:
            sock = shader.inputs.get("Base Color") or shader.inputs.get("Color")
            if sock is not None:
                img_node = _find_image(sock)
                if img_node is not None:
                    uv_name = ""
                    vec = img_node.inputs.get("Vector")
                    if vec is not None and vec.is_linked and vec.links[0].from_node.bl_idname == "ShaderNodeUVMap":
                        uv_name = vec.links[0].from_node.uv_map
                    return ("IMAGE", img_node.image, uv_name)
                if not sock.is_linked:
                    return ("FLAT", tuple(sock.default_value[:3]))
    return ("FLAT", tuple(mat.diffuse_color[:3]))


class ImageSampler:
    """Nearest-texel lookup into a Blender image, returns linear RGB."""

    def __init__(self, image, max_size=2048):
        w, h = image.size
        if w == 0 or h == 0:
            raise ValueError("image has no pixels: " + image.name)
        px = np.empty(w * h * image.channels, dtype=np.float32)
        image.pixels.foreach_get(px)
        px = px.reshape(h, w, image.channels)[:, :, :3]
        step = max(1, int(np.ceil(max(w, h) / max_size)))
        self.px = px[::step, ::step].astype(np.float64)
        self.h, self.w = self.px.shape[:2]
        cs = image.colorspace_settings.name.lower()
        if not image.is_float and ("srgb" in cs or cs == ""):
            self.px = srgb_to_linear(self.px)

    def sample(self, uv):
        uv = np.asarray(uv, dtype=np.float64).reshape(-1, 2)
        x = np.clip(((uv[:, 0] % 1.0) * self.w).astype(np.int64), 0, self.w - 1)
        y = np.clip(((uv[:, 1] % 1.0) * self.h).astype(np.int64), 0, self.h - 1)
        return self.px[y, x]


# --------------------------------------------------------------------------- per-crossing payload
class ColorProbe:
    """Payload sampler used while contouring (vectorised), and payload -> colour afterwards.

    Payload rows: MATERIAL -> (material index, u, v); ATTRIBUTE -> linear rgb; SINGLE -> nothing.
    """

    def __init__(self, ob, bm, mode, single_color=(0.8, 0.8, 0.8)):
        self.mode = mode
        self.single = np.array(single_color[:3], dtype=np.float64)
        self.samplers = {}
        nf = len(bm.faces)
        if mode == "MATERIAL":
            mats = [s.material for s in ob.material_slots] or [None]
            self.sources = [material_source(m) for m in mats]
            self.mi = np.array([f.material_index for f in bm.faces], dtype=np.int64)
            self.mi = np.clip(self.mi, 0, len(self.sources) - 1)
            self.uv = np.zeros((nf, 3, 2))
            names = {src[2] for src in self.sources if src[0] == "IMAGE"}
            for name in names:
                lay = bm.loops.layers.uv.get(name) if name else bm.loops.layers.uv.active
                if lay is None:
                    continue
                arr = np.array([[l[lay].uv[:] for l in f.loops] for f in bm.faces]).reshape(nf, 3, 2)
                use = np.array([self.sources[i][0] == "IMAGE" and self.sources[i][2] == name
                                for i in range(len(self.sources))])[self.mi]
                self.uv[use] = arr[use]
        elif mode == "ATTRIBUTE":
            self.rgb = None
            attr = ob.data.color_attributes.active_color
            if attr is not None:
                byte = attr.data_type == "BYTE_COLOR"
                if attr.domain == "POINT":
                    lay = (bm.verts.layers.color if byte else bm.verts.layers.float_color).get(attr.name)
                    get = (lambda l: l.vert[lay][:3]) if lay is not None else None
                else:
                    lay = (bm.loops.layers.color if byte else bm.loops.layers.float_color).get(attr.name)
                    get = (lambda l: l[lay][:3]) if lay is not None else None
                if get is not None:
                    rgb = np.array([[get(l) for l in f.loops] for f in bm.faces]).reshape(nf, 3, 3)
                    self.rgb = srgb_to_linear(rgb) if byte else rgb

    def __call__(self, fidx, ca, cb, t):
        if self.mode == "MATERIAL":
            uva, uvb = self.uv[fidx, ca], self.uv[fidx, cb]
            uv = uva + (uvb - uva) * t[:, None]
            return np.column_stack([self.mi[fidx].astype(np.float64), uv])
        if self.mode == "ATTRIBUTE" and self.rgb is not None:
            a, b = self.rgb[fidx, ca], self.rgb[fidx, cb]
            return a + (b - a) * t[:, None]
        return np.zeros((len(fidx), 0))

    def colors(self, payload):
        n = len(payload)
        if n == 0:
            return np.zeros((0, 3))
        if self.mode == "MATERIAL":
            mi = payload[:, 0].astype(np.int64)
            out = np.zeros((n, 3))
            for i, src in enumerate(self.sources):
                sel = mi == i
                if not sel.any():
                    continue
                if src[0] == "IMAGE":
                    img = src[1]
                    if img.name not in self.samplers:
                        try:
                            self.samplers[img.name] = ImageSampler(img)
                        except ValueError:
                            self.samplers[img.name] = None
                    smp = self.samplers[img.name]
                    out[sel] = smp.sample(payload[sel, 1:3]) if smp else 0.8
                else:
                    out[sel] = np.array(src[1][:3])
            return out
        if self.mode == "ATTRIBUTE" and payload.shape[1] == 3:
            return payload.copy()
        return np.tile(self.single, (n, 1))


# --------------------------------------------------------------------------- yarn palette
def quantize(colors, k, seed=0, iters=12):
    """Reduce to k yarn colours (k-means in a perceptual-ish space). k <= 0 keeps colours."""
    n = len(colors)
    if k <= 0 or n <= k:
        return colors
    x = np.cbrt(np.clip(colors, 0, None))  # roughly perceptual
    rng = np.random.default_rng(seed)
    # k-means++ init
    cent = [x[rng.integers(n)]]
    for _ in range(1, k):
        d = np.min(((x[:, None, :] - np.array(cent)[None]) ** 2).sum(2), axis=1)
        if d.sum() <= 0:
            break
        cent.append(x[rng.choice(n, p=d / d.sum())])
    cent = np.array(cent)
    for _ in range(iters):
        lab = np.argmin(((x[:, None, :] - cent[None]) ** 2).sum(2), axis=1)
        for j in range(len(cent)):
            sel = lab == j
            if sel.any():
                cent[j] = x[sel].mean(0)
    lab = np.argmin(((x[:, None, :] - cent[None]) ** 2).sum(2), axis=1)
    return cent[lab] ** 3
