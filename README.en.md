<div align="center">

<img src="docs/assets/banner-en.jpg" alt="Kagibari: one click to a crochet doll. A free add-on for Blender" width="820">

<p>
  <a href="https://github.com/kanaworksai-hue/kagibari/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/kanaworksai-hue/kagibari?style=flat-square&color=7cc243&label=release"></a>
  <img alt="Blender 5.0+" src="https://img.shields.io/badge/Blender-5.0%2B-e87d0d?style=flat-square&logo=blender&logoColor=white">
  <img alt="Render: Cycles" src="https://img.shields.io/badge/render-Cycles-8a5cf6?style=flat-square">
  <img alt="AI agent ready" src="https://img.shields.io/badge/AI_agent-ready-19b8d6?style=flat-square">
  <img alt="Free" src="https://img.shields.io/badge/price-free-2ea44f?style=flat-square">
  <a href="LICENSE"><img alt="License: GPL-3.0-or-later" src="https://img.shields.io/badge/license-GPL--3.0--or--later-6b4dff?style=flat-square"></a>
  <a href="NOTICE.md"><img alt="Credit: KanaWorks_AI" src="https://img.shields.io/badge/credit-%40KanaWorks__AI-ff6aa2?style=flat-square"></a>
  <a href="https://github.com/kanaworksai-hue/kagibari/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/kanaworksai-hue/kagibari?style=flat-square&logo=github&label=stars&color=f5c518"></a>
</p>

<p><a href="https://github.com/kanaworksai-hue"><img src="docs/brand/kanaworks-mark.png" height="22" alt="" align="absmiddle"></a>&nbsp;<a href="https://github.com/kanaworksai-hue"><b>A KanaWorks_AI project</b></a>&nbsp;·&nbsp;<a href="#-kanaworks-add-ons">See the series</a></p>

[日本語](README.md) | **English** | [简体中文](README.zh-CN.md) | [한국어](README.ko.md)

[🎨 Gallery](#-gallery) · [🚀 Get started](#-get-started) · [🎛️ What you can tweak](#️-what-you-can-tweak) · [❓ FAQ](#-faq) · [⭐ Star it](#-support-with-a-star)

</div>

**Kagibari** (かぎ針, "crochet hook") is a free Blender add-on that turns any mesh into a **crocheted amigurumi doll** or a **fluffy plush toy** with one click. Select a model and press **Crochetify**: it is covered in yarn stitches, laid out in rounds that start from a magic ring the way real amigurumi are made. The yarn colours come from your model's own textures, and there is a stuffed body under the stitches and a soft halo of fibres on top.

Rigged characters keep moving: the stitches follow the armature, so a crocheted doll can walk and dance. An AI agent can do everything for you, from the install to the finished render.

<p align="center">
  <img src="docs/images/hero_before_after.jpg" alt="Five toy models (top) and the same models after Crochetify (bottom)" width="820">
  <br><sub>Top: the models as they came in. Bottom: after one click on Crochetify, default settings.</sub>
</p>

## ✨ Features

<table>
<tr>
<td align="center" width="25%"><img src="docs/assets/icon-click.png" width="72" alt=""><br><b>One click</b><br><sub>Stitches, yarn colours, stuffing and fuzz, all at once</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-yarn.png" width="72" alt=""><br><b>Crochet or plush</b><br><sub>Yarn stitches you can count, or dense soft fur</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-rig.png" width="72" alt=""><br><b>Rigs keep moving</b><br><sub>Stitches follow the armature, shape keys and other deforms</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-agent.png" width="72" alt=""><br><b>Ask your AI agent</b><br><sub>One sentence: install, crochet and preview, done for you</sub></td>
</tr>
</table>

- **Real crochet rounds:** every separate piece of the mesh gets its own starting point (the magic ring). Rounds run outward from it along the surface, each round has a whole number of stitches, and every other round is offset by half a stitch, like single crochet worked in a spiral.
- **Yarn colours from your model:** the material's Base Color, including image textures (picked by UV), a colour attribute, or one colour of your choice. The colours are reduced to a few yarn colours (8 by default), so printed textures read as yarn changes, not as a photo.
- **Two looks:** **Crochet** shows the V-shaped stitches with a light halo of fibres; **Plush** covers them with dense fur, like a fleece or minky toy. Switch and press Rebuild.
- **Follows animation:** the stitches stick to the surface as the model deforms (armature, shape keys, lattice…). Crochetify works from the rest pose, so you can press it on a character in any pose.
- **Live look:** yarn thickness, how much the stitches puff out, random size and twist, the stuffed core and every fuzz setting change instantly in the panel, no rebuild needed.
- **Ready for generated models:** very dense meshes from AI 3D generators are thinned out automatically before the stitches are laid out, and messy triangles don't hang the layout.
- **Non-destructive:** your original object is kept (hidden in renders, shown as a wireframe). **Remove Crochet** brings it back exactly as it was.
- **UI in English, 日本語, 简体中文 and 한국어:** follows Blender's language setting automatically.

## 🎨 Gallery

### A cozy crocheted forest

Every object here went through Crochetify: the animals, the mushroom house, the trees, the campfire, the logs and the grass.

![A crocheted forest: a bear, an owl, a kappa and a bunny around a crocheted campfire; the whole diorama with pine trees and a mushroom house](docs/images/forest.jpg)

![The forest diorama turning into yarn, stitch by stitch, from the campfire outward](docs/images/knit_wave.gif)

### Crochet or plush

The same shark in both looks. Switch with one click and Rebuild.

![A shark doll as crochet (stitches visible) and as a plush (soft fur)](docs/images/looks.jpg)

### Rigs keep moving

Pose the armature and the stitches go with it.

![A rigged shark doll in its rest pose and bent by its armature, stitches following](docs/images/rig_follow.jpg)

## 🧭 How it works

```mermaid
flowchart LR
    M["Your mesh<br/>(rigged or not)"] --> W["Work mesh<br/>rest pose · finer triangles<br/>dense meshes thinned out"]
    W --> R["Rounds<br/>distance along the surface<br/>from a magic ring per piece"]
    R --> S["Stitches<br/>whole stitches per round<br/>half-stitch offset · yarn colours"]
    S --> G["Geometry Nodes<br/>V stitches · stuffed core<br/>fuzz curves · follows deforms"]
    G --> D["Crocheted doll"]
```

1. **Work mesh:** the mesh is read in its rest pose and its triangles are split until they are small compared with a stitch. Very dense meshes are merged down first.
2. **Rounds:** for each separate piece, the distance from its starting point is measured along the surface (an approximate geodesic distance). Lines of equal distance, one row height apart, are the rounds.
3. **Stitches:** each closed round is divided into a whole number of stitches, and every other round is shifted by half a stitch. Each stitch takes its colour from the model and stores the round's direction.
4. **Geometry Nodes:** the **Kagibari Crochet** node group turns the stitch points into V-shaped yarn loops on a stuffed core and keeps them on the surface as it deforms. **Kagibari Fuzz** grows fibre curves over it. Both are ordinary node groups in your file, so it renders the same without the add-on installed.

## 🚀 Get started

### Ask your AI agent (recommended)

If you use an AI agent that can operate your computer (Claude Code, Codex, …), just send this:

> Follow the AGENTS.md at https://github.com/kanaworksai-hue/kagibari to install Kagibari and turn my character into a crocheted amigurumi in Blender.

Then fine-tune it in plain words while you look at the preview:

- "Make it a fluffy plush instead."
- "Chunkier yarn."
- "Only four yarn colours."
- "Do the whole thing in cream yarn."
- "Start the rounds at the top of the head."

### Install it yourself

**You need:** Blender 5.0 or newer (tested on Blender 5.0). Cycles is recommended for the final render.

1. Download `kagibari-x.y.z.zip` from [Releases](https://github.com/kanaworksai-hue/kagibari/releases/latest) (don't unzip it)
2. Blender → Edit → Preferences → Get Extensions → ⌄ at the top right → **Install from Disk…** → pick the zip

![Install from Disk](docs/images/install.jpg)

### Use it

1. In the 3D view press **N** → **Kagibari** tab
2. Select a mesh and press **Crochetify**. On a dense model this takes a little while; the stitch count shows when it's done.
3. Pick **Crochet** or **Plush**, and tune the yarn in **Look (live)**
4. Change **Stitch Width**, **Start** or the colours and press **Rebuild**. **Remove Crochet** gives you the original back
5. Render with Cycles (**F12**)

<p align="center">
  <img src="docs/images/panel.jpg" alt="The Kagibari panel in Blender (English, 日本語, 简体中文, 한국어)" width="820">
</p>

### Tips for the best result

Kagibari copies your model's shape and colours stitch by stitch, so the model matters more than any setting.

- **Simple, rounded models look best:** a big round head, a chunky body, short limbs, mitten hands, 3–4 flat colours, two bead eyes. That is how real amigurumi are designed. Fingers, thin spikes and painted detail smaller than a stitch come out crumpled or blurred.
- **Make eyes big enough:** an eye should be at least three or four stitches wide. Eyes modelled as separate objects (beads or buttons) come out crisp.
- **Apply the scale** (Ctrl+A → Scale) if the object is stretched; otherwise the stitches are stretched too.
- **Think in real size:** the default stitch is 1.2 cm, a toy about 30 cm tall. For a bigger model, raise Stitch Width (fewer, chunkier stitches) or scale the model down.

<details>
<summary><b>Making your own amigurumi-friendly model with AI</b></summary>

Generate a design picture with an image model, turn it into 3D with any image-to-3D service, then Crochetify with the default settings. A prompt that works well:

```
3D render of a cute chibi <character> toy figure designed to be made as a crocheted amigurumi doll:
big round head, chunky round body, short stubby legs, mitten hands (no fingers), <one or two simple features>.
Only 3-4 flat solid colors: <list>. Eyes are two glossy round black beads, tiny nose.
No gradients, no painted shading, no small details, no patterns, no text. Smooth matte vinyl toy surface.
Full body, front view turned slightly (3/4), centered, plain pure white background, soft even studio light.
```

If the generated model comes with a display base or a small helper sphere, delete those before Crochetify.
</details>

## 🎛️ What you can tweak

<details>
<summary><b>Kagibari Crochet panel</b></summary>

| Setting | What it does |
|---|---|
| Crochetify / Rebuild | Cover the active mesh with stitches (again after you change something below) |
| Crochet / Plush | The look: stitches with a light halo, or dense fur over the stitches |
| Stitch Width / Row Height | Size of one stitch and the distance between rounds, in world units |
| Start: Axis / 3D Cursor | Where the first round (magic ring) is: the tip of each piece along an axis (Auto = its longest axis), or the piece nearest the 3D cursor starts at the cursor |
| Color: Material / Color Attribute / Single | Where the yarn colours come from; Single uses one Yarn Color |
| Yarn Colors | Reduce to this many yarn colours (0 keeps every colour) |
| Seed | Another random variation of the stitch twist and the colour grouping |
| Remove Crochet | Delete the crochet and show the original object again |

</details>

<details>
<summary><b>Look (live)</b></summary>

| Setting | What it does |
|---|---|
| Yarn Thickness | Yarn radius relative to the stitch width |
| Stitch Puff | How far the stitch loops bulge out |
| Size Jitter / Angle Jitter | Random size and twist per stitch, for a hand-made look |
| Core | The stuffed body under the stitches (fills the gaps) |
| Fuzz off in renders / Fuzz in Viewport | Turn the fibres off for renders, or show them in the viewport (off by default, they are heavy) |
| Fuzz Density / Root / Tip | How many fibres (per cm² of the object's unscaled surface), and the height above the body where they start and end |
| Fuzz Thickness / Spread | Fibre radius and how much they tilt away from the surface |

The same values are inputs of the **Kagibari** modifiers on the `_Crochet` and `_Fuzz` objects, so they can also be animated. Crochetify and Rebuild reset the fuzz values to the chosen look.
</details>

## ❓ FAQ

<details>
<summary><b>Cycles or EEVEE?</b></summary>

Both render it. Cycles gives the right yarn colours and soft fibres, so use it for final images. In EEVEE the stitch colours look a little paler.
</details>

<details>
<summary><b>Does it work on rigged characters?</b></summary>

Yes. Crochetify reads the mesh in its rest pose and the stitches follow the armature, shape keys and other deforming modifiers from then on. Animate the character as usual.
</details>

<details>
<summary><b>The eyes turned into a blob of colour.</b></summary>

They are only two or three stitches wide. Make the stitches smaller (Stitch Width), make the eyes bigger in the model, or model them as separate objects. See [Tips for the best result](#tips-for-the-best-result).
</details>

<details>
<summary><b>The stitches look stretched.</b></summary>

The object has a non-uniform scale (the panel warns about it). Apply the scale with Ctrl+A → Scale and press Rebuild.
</details>

<details>
<summary><b>Is it heavy?</b></summary>

Each stitch is an instance, and the fibres are off in the viewport by default. Big scenes with many crocheted objects have a lot of stitches and fibres: lower Fuzz Density, or use Fuzz off in renders for objects far from the camera. Crochetify on a mesh with millions of faces takes longer, because it thins the mesh out first.
</details>

<details>
<summary><b>An imported model got an extra little crocheted ball.</b></summary>

Some AI 3D generators put a small helper sphere into their files. Delete it before Crochetify (the agent script drops small meshes without a material for you).
</details>

<details>
<summary><b>Can I use the images and videos I make commercially?</b></summary>

Yes. Renders and videos made with Kagibari are your own work and free to use, commercially too. The GPL applies to the add-on's code, not to what you make with it. No credit is required, but `Made with Kagibari by @KanaWorks_AI` is always appreciated.
</details>

## 📝 Credit

Kagibari is free, commercial use included.

**When you redistribute, modify or bundle the add-on** (forks, modified versions, ports, packs or products that include it, free or paid), keeping this line unchanged in the add-on's description and its documentation is **required** (an additional term under GPLv3 section 7(b); see [NOTICE.md](NOTICE.md)):

```
Kagibari by KanaWorks_AI (@KanaWorks_AI) — https://github.com/kanaworksai-hue/kagibari
```

**Images and videos you make** need no credit. If you'd like to add one, this line in the post or description is very welcome:

```
Made with Kagibari by @KanaWorks_AI
```

## ⭐ Support with a star

If you like Kagibari, a **⭐ Star** at the top right of the [repository page](https://github.com/kanaworksai-hue/kagibari) means a lot. It's free and takes one second.

- **It reaches more people:** more stars make it easier to find on GitHub.
- **It keeps updates coming:** it's real motivation for new looks and stitches.

Bug reports and feature ideas in [Issues](https://github.com/kanaworksai-hue/kagibari/issues), and your crocheted renders tagged [@KanaWorks_AI](https://x.com/KanaWorks_AI) on X, are just as welcome.

## 🧩 KanaWorks add-ons

Free, open-source Blender add-ons by the same author. Every one of them works with a one-sentence request to an AI agent.

<table>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kagibari"><img src="docs/social_preview.png" width="300" alt="Kagibari"></a><br><b>Kagibari</b> (this page)<br><sub>Any mesh into a crocheted amigurumi or a plush toy, rigs included</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/harappa"><img src="https://raw.githubusercontent.com/kanaworksai-hue/harappa/main/docs/social_preview.png" width="300" alt="Harappa"></a><br><b><a href="https://github.com/kanaworksai-hue/harappa">Harappa</a></b><br><sub>Anime-background meadows, trees and sky, plus ponds, waterfalls and weather, in one click</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/senga-sketch"><img src="https://raw.githubusercontent.com/kanaworksai-hue/senga-sketch/main/docs/social_preview.png" width="300" alt="Senga Sketch"></a><br><b><a href="https://github.com/kanaworksai-hue/senga-sketch">Senga Sketch</a></b><br><sub>3D into pen-and-ink line art: hatching, pencil, engraving, screentone</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/painterly-25d"><img src="https://raw.githubusercontent.com/kanaworksai-hue/painterly-25d/main/docs/social_preview.png" width="300" alt="Painterly 2.5D"></a><br><b><a href="https://github.com/kanaworksai-hue/painterly-25d">Painterly 2.5D</a></b><br><sub>3D into hand-painted art: oil, watercolour, crayon, anime cel</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kirapaint"><img src="https://raw.githubusercontent.com/kanaworksai-hue/kirapaint/main/docs/social_preview.png" width="300" alt="KiraPaint"></a><br><b><a href="https://github.com/kanaworksai-hue/kirapaint">KiraPaint</a></b><br><sub>3D into sparkly painterly 2.5D: crushed-diamond gloss and starlight</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/mochitoon"><img src="https://raw.githubusercontent.com/kanaworksai-hue/mochitoon/main/docs/social_preview.png" width="300" alt="MochiToon"></a><br><b><a href="https://github.com/kanaworksai-hue/mochitoon">MochiToon</a></b><br><sub>3D into a cute comic look: coloured shadows, heart and star halftones</sub></td>
</tr>
</table>

## 🛠️ Development

```bash
# Headless tests
blender -b --factory-startup --python-exit-code 1 -P tests/run_tests.py

# A rigged demo shark, crocheted and rendered (also saves shark_demo.blend)
blender -b --factory-startup --python-exit-code 1 -P examples/demo_shark.py -- out/ 64

# Build the installable zip into dist/
BLENDER=blender ./build.sh
```

```
kagibari/
  __init__.py      settings, operators, panels
  core.py          Crochetify / Rebuild / Remove, the two looks, thinning dense meshes
  rounds.py        work mesh, geodesic distance, rounds and stitches (numpy)
  colors.py        yarn colours from materials, textures and colour attributes; k-means reduction
  nodes.py         the Kagibari Crochet and Kagibari Fuzz node groups
  translations.py  UI translations (日本語, 简体中文, 한국어)
agent/kagibari_agent.py  command line for AI agents
examples/demo_shark.py   rigged demo model
```

## 📄 License & credits

- **This add-on:** Copyright © 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC), released under [GPL-3.0-or-later](LICENSE) with an additional attribution term for redistribution ([NOTICE.md](NOTICE.md)).
- **Brand:** the KanaWorks_AI name, logo and the character Kana belong to 東京AI映像合同会社 and are **not** covered by the GPL. See [docs/brand](docs/brand/README.md).
- The characters and props in the pictures were designed for this project with an image model, turned into 3D with an image-to-3D service, and crocheted with Kagibari.
- **Blender** is a trademark of the Blender Foundation. This is an independent project, not affiliated with or endorsed by the Blender Foundation.

<br>

<div align="center">

<a href="https://x.com/KanaWorks_AI"><img src="docs/brand/kana-wave.png" width="150" alt="Kana, the KanaWorks_AI mascot, waving"></a>

<p><b>Made with ♥ by <a href="https://x.com/KanaWorks_AI">KanaWorks_AI</a></b></p>

<p><sub>If Kagibari helped you, a ⭐ keeps the next update coming. More projects: <a href="https://github.com/kanaworksai-hue">github.com/kanaworksai-hue</a></sub></p>

</div>
