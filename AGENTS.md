# Kagibari — instructions for AI agents

The human only says something like *"make my character a crocheted doll"*, *「このキャラをあみぐるみにして」* or
*「把这个模型变成钩针玩偶」*. You do everything: install, crochet, show a preview.
Do not ask the human to click anything in Blender.

## 1. Find Blender
- macOS: `/Applications/Blender*.app/Contents/MacOS/Blender`
- Windows: `C:\Program Files\Blender Foundation\Blender */blender.exe`
- Linux: `blender` on PATH

Needs **5.0+**. Folder names don't always show the version, so ask each one and pick the newest:
```bash
for b in /Applications/Blender*.app/Contents/MacOS/Blender; do echo "$("$b" --version | head -1) | $b"; done
```

## 2. Install (once)
Get the latest `kagibari-<version>.zip` from https://github.com/kanaworksai-hue/kagibari/releases
and `agent/kagibari_agent.py` from the repository:
```bash
git clone --depth 1 https://github.com/kanaworksai-hue/kagibari.git
gh release download -R kanaworksai-hue/kagibari -p 'kagibari-*.zip'      # with gh
# or without gh:
curl -sL "$(curl -s https://api.github.com/repos/kanaworksai-hue/kagibari/releases/latest \
  | grep -o 'https://[^"]*kagibari-[^"]*\.zip' | head -1)" -o kagibari-latest.zip
```
Then:
```bash
<blender> -b --python kagibari/agent/kagibari_agent.py -- --install kagibari-<version>.zip   # or kagibari-latest.zip
```
Never add `--factory-startup` to the install command — the install is saved into the user's
preferences and factory startup would overwrite them. The script refuses in that case.
Success = last line starts with `KAGIBARI OK`.

## 3. Crochet

### a) A model file (.glb / .gltf / .fbx / .obj), Blender closed, headless
```bash
<blender> -b --python kagibari/agent/kagibari_agent.py -- \
    --import character.glb --render preview.png --save character_crochet.blend
```
Blender's untouched startup cube, light and camera are removed, the model is scaled to a 30 cm toy (`--fit 0.3`;
`--fit 0` keeps its size), tiny helper meshes without a material are dropped, every mesh is crocheted with one shared
stitch size and the default look, and `preview.png` is rendered from a framing camera with studio light (Cycles).
Show the human `preview.png`. A model with millions of faces takes a few minutes.

### b) Objects in the human's own .blend
```bash
<blender> -b scene.blend --python kagibari/agent/kagibari_agent.py -- \
    --objects Body,Hat --look PLUSH --stitches 48 --save scene_crochet.blend --render preview.png
```
Without `--objects`, every mesh with a material is crocheted — in a real scene that includes the ground, so name the
objects. Rigged characters keep animating: the stitches follow the armature. `--remove --objects Body` takes the
crochet off again and shows the original. Save to a new file unless they asked to overwrite. The preview adds its
own camera and lights (`KGB_Preview*`) after `--save`, so the saved file keeps the human's camera and lighting.

All options: `--look CROCHET|PLUSH`, `--stitches N` (stitches from the bottom to the top of all the crocheted objects
together, default 64) or `--stitch-width M` (metres), `--colors N` (yarn colours, default 8, 0 = all),
`--color-source MATERIAL|ATTRIBUTE|SINGLE`, `--yarn-color F3EAD8` (hex, implies SINGLE; quote it if you add `#`),
`--start AUTO|TOP|BOTTOM|+X|-X|+Y|-Y`, `--set "NAME=VALUE"` (live look inputs, repeatable), `--preview-size P`,
`--samples N`. Errors end with a `KAGIBARI ERROR` line; an unknown `--set` name lists the valid names, and a
`KAGIBARI WARNING` line means the object has a non-uniform scale (stretched stitches).

### c) Into a running Blender (e.g. through a Blender MCP / Python console)
```python
import bpy
ob = bpy.context.active_object                 # a mesh
st = ob.kagibari
st.look = "PLUSH"                              # CROCHET / PLUSH
st.stitch_width, st.row_height = 0.012, 0.0095 # metres (row height = 0.8 x width is a good default)
st.start_mode, st.start_axis = "AXIS", "AUTO"  # or start_mode "CURSOR": the piece nearest the 3D cursor starts there
st.color_source = "MATERIAL"                   # MATERIAL / ATTRIBUTE / SINGLE (st.single_color)
st.color_count = 6                             # 0 keeps every colour
bpy.ops.kagibari.crochetify()                  # also = Rebuild after changing the settings above
st.result, st.fuzz                             # the "<name>_Crochet" and "<name>_Fuzz" objects
bpy.ops.kagibari.remove()                      # back to the original
```
Live look values are inputs of the modifier named **Kagibari** on `st.result` (node group "Kagibari Crochet") and on
`st.fuzz` (node group "Kagibari Fuzz"). Find the input by its name in `mod.node_group.interface.items_tree` and set
`mod[item.identifier]`: Yarn Thickness, Stitch Puff, Size Jitter, Angle Jitter, Core (crochet); Fuzz Density, Fuzz
Root, Fuzz Tip, Fuzz Thickness, Fuzz Spread, Fuzz in Viewport (fuzz). Fuzz values are in the source object's own
units (Fuzz Density = fibres per cm² of its unscaled surface). Changing `st.look` takes effect on the next
`crochetify()`, which also resets the fuzz values to that look.

## 4. Turning the human's words into options

**If the human gives no style at all** ("make it crocheted"), use the defaults. On later tweaks, change only what
they mention — but every run crochets again and resets the fuzz to the look, so repeat earlier fuzz `--set` values.

| They say | option |
|---|---|
| crochet, knitted, amigurumi, yarn, あみぐるみ, かぎ針, 編みぐるみ, 钩针, 毛线, 针织 (default) | `--look CROCHET` |
| plush, fluffy, fleece, stuffed toy, ぬいぐるみ, もふもふ, ふわふわ, 毛绒, 毛茸茸, 玩偶 | `--look PLUSH` |
| chunkier / bigger stitches, thick yarn, 太い毛糸, 粗毛线 | `--stitches 40` (or lower) |
| finer / smaller stitches, more detail, 細かく, 细一点 | `--stitches 90` (or higher) |
| fewer colours, simpler colours, 色を減らして, 颜色少一点 | `--colors 4` |
| one colour, all white / cream / pink…, 単色, 白い毛糸, 单色, 白色毛线 | `--yarn-color F3EAD8` (cream; any hex) |
| keep the colours exactly, 色をそのまま, 保持原色 | `--colors 0` |
| thicker / thinner yarn, 毛糸を太く, 毛线粗一点 | `--set "Yarn Thickness=0.4"` / `0.2` |
| puffier stitches, もっとふっくら, 更鼓 | `--set "Stitch Puff=0.8"` |
| tidier stitches, machine-made, 整った編み目, 整齐一点 | `--set "Size Jitter=0" --set "Angle Jitter=0"` |
| less fuzz / no fuzz, 毛羽を少なく, 少点绒毛 | `--set "Fuzz Density=20"` / `--set "Fuzz Density=0"` |
| longer fur, もっと毛足を長く, 毛长一点 | `--look PLUSH`, then raise `Fuzz Tip` with `--set` (object units; the look puts it about one stitch width above the stitches) |
| start at the top / bottom, 頭から編んで, 从头顶开始 | `--start TOP` / `--start BOTTOM` |
| take it off, back to normal, 元に戻して, 恢复原样 | `--remove --objects <names>` |

## Getting the best result (do this, the human won't ask)
1. Render a preview (`--render preview.png`) and look at it before reporting back.
2. Check the model first. Kagibari copies shape and colour stitch by stitch: eyes, prints and parts smaller than
   about three stitches come out as blobs. If the eyes are tiny, raise `--stitches` (finer stitches) or tell the human
   that a simpler model will look better. Simple rounded toys with 3–4 flat colours and bead eyes look best.
3. If the human has no suitable model, offer to make one: an image model with the prompt in the README
   ("Making your own amigurumi-friendly model with AI"), then any image-to-3D service, then `--import`. Delete a
   display base if the generator adds one.
4. A non-uniformly scaled object gets stretched stitches: apply its scale first
   (`bpy.ops.object.transform_apply(scale=True)`), unless it is parented to a rig in a way that would break.
5. Offer two looks as small previews (e.g. CROCHET and PLUSH, or 48 and 80 stitches) and let the human pick in
   one word.
6. Report what you changed in one sentence, with the preview.

## Notes
- Don't mix up the commands: **installing** must not use `--factory-startup`; the README's Development section uses it
  only for tests and builds.
- Render with Cycles for final images (EEVEE shows the stitch colours paler). The fibres are hair curves on a separate
  `<name>_Fuzz` object; they are hidden in the viewport by default.
- The original object stays in the file (hidden in renders, wireframe in the viewport). The crochet is plain Geometry
  Nodes, so the saved .blend renders the same without the add-on.
- Sister add-ons: [Harappa](https://github.com/kanaworksai-hue/harappa/blob/main/AGENTS.md) (anime meadows),
  [Senga Sketch](https://github.com/kanaworksai-hue/senga-sketch/blob/main/AGENTS.md) (pen & ink),
  [Painterly 2.5D](https://github.com/kanaworksai-hue/painterly-25d/blob/main/AGENTS.md) (oil / watercolour / anime
  paint), [KiraPaint](https://github.com/kanaworksai-hue/kirapaint/blob/main/AGENTS.md) (sparkly) and
  [MochiToon](https://github.com/kanaworksai-hue/mochitoon/blob/main/AGENTS.md) (cute comic toon).
