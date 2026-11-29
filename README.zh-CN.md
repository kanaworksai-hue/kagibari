<div align="center">

<img src="docs/assets/banner-zh.jpg" alt="Kagibari：一键变成钩针玩偶。免费的 Blender 插件" width="820">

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

<p><a href="https://github.com/kanaworksai-hue"><img src="docs/brand/kanaworks-mark.png" height="22" alt="" align="absmiddle"></a>&nbsp;<a href="https://github.com/kanaworksai-hue"><b>KanaWorks_AI 的项目</b></a>&nbsp;·&nbsp;<a href="#-kanaworks-插件">系列一览</a></p>

[日本語](README.md) | [English](README.en.md) | **简体中文** | [한국어](README.ko.md)

[🎨 作品展示](#-作品展示) · [🚀 快速上手](#-快速上手) · [🎛️ 可调整的内容](#️-可调整的内容) · [❓ 常见问题](#-常见问题) · [⭐ 点个 Star](#-点个-star-支持一下)

</div>

**Kagibari（かぎ針，日语“钩针”）** 是一款免费的 Blender 插件，一键就能把任何网格变成**钩针编织玩偶**或**毛茸茸的毛绒玩具**。选中模型，点 **一键钩织**，整个模型就会被毛线针目包住。针目像真正的钩针玩偶一样，从“魔术环”起针，一圈一圈向外钩。毛线颜色取自模型自己的贴图，针目下面有塞满棉花的身体，表面还有一层柔软的绒毛。

绑了骨骼的角色照样能动：针目会跟着骨架走，钩针玩偶也能走路、跳舞。从安装到最终渲染，都可以一句话交给 AI 智能体。

<p align="center">
  <img src="docs/images/hero_before_after.jpg" alt="五个玩具模型（上）和一键钩织之后（下）" width="820">
  <br><sub>上：原始模型。下：点一次“一键钩织”之后，参数全部默认。</sub>
</p>

## ✨ 特点

<table>
<tr>
<td align="center" width="25%"><img src="docs/assets/icon-click.png" width="72" alt=""><br><b>一键完成</b><br><sub>针目、毛线颜色、填充棉和绒毛一次搞定</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-yarn.png" width="72" alt=""><br><b>钩织或毛绒</b><br><sub>清晰可数的毛线针目，或浓密柔软的绒毛</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-rig.png" width="72" alt=""><br><b>骨骼动画照样动</b><br><sub>针目跟随骨架、形态键等变形</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-agent.png" width="72" alt=""><br><b>交给 AI 智能体</b><br><sub>一句话完成安装、钩织和预览</sub></td>
</tr>
</table>

- **和真钩织一样的圈：** 网格中每个独立的部件都有自己的起针点（魔术环）。圈沿着表面从起针点向外扩，每圈都是整数针，每隔一圈错开半针，看起来就像用短针一圈圈螺旋钩出来的。
- **毛线颜色来自模型：** 材质的基础色（有图像纹理时按 UV 取色）、颜色属性，或者你指定的单色。颜色会合并成几种毛线色（默认 8 种），所以印花般的贴图看起来是换线钩出来的色块，而不是一张照片。
- **两种外观：** **钩织**显示 V 字针目和轻微绒毛；**毛绒**用浓密的毛盖住针目，像摇粒绒或水晶超柔面料的玩具。切换后点“重新生成”即可。
- **跟随动画：** 模型变形时（骨架、形态键、晶格等），针目始终贴在表面上。一键钩织按静止姿势（rest pose）的形状计算，所以角色摆着什么姿势都能直接用。
- **外观实时调整：** 毛线粗细、针目鼓起程度、大小和角度随机、填充棉以及所有绒毛参数，在面板里一改就生效，不用重新生成。
- **适合 AI 生成的模型：** AI 3D 生成的超高密度网格会在排针前自动减面；三角形再乱也不会卡住。
- **不破坏原模型：** 原物体会保留（渲染时隐藏，视图里显示为线框）。点 **删除钩织** 就恢复原样。
- **界面支持 English、日本語、简体中文、한국어：** 自动跟随 Blender 的语言设置。

## 🎨 作品展示

### 毛线森林小场景

画面里的所有东西都经过了“一键钩织”：小动物、蘑菇屋、树、篝火、木柴，还有草地。

![钩针森林：小熊、猫头鹰、河童和兔子围着毛线篝火；松树和蘑菇屋组成的完整小场景](docs/images/forest.jpg)

![从篝火开始向外，森林小场景一针一针变成毛线](docs/images/knit_wave.gif)

### 钩织还是毛绒

同一条鲨鱼的两种外观，点一下切换，再点“重新生成”。

![钩织（看得到针目）和毛绒（柔软绒毛）的鲨鱼玩偶](docs/images/looks.jpg)

### 骨骼动画照样动

用骨架摆姿势，针目跟着一起动。

![静止姿势的鲨鱼和被骨架弯曲的鲨鱼，针目随之变形](docs/images/rig_follow.jpg)

## 🧭 原理

```mermaid
flowchart LR
    M["你的网格<br/>（带不带骨骼都行）"] --> W["工作网格<br/>静止姿势 · 三角形加密<br/>高密度网格先减面"]
    W --> R["圈<br/>从每个部件的魔术环<br/>沿表面量距离"]
    R --> S["针目<br/>每圈整数针<br/>错开半针 · 毛线颜色"]
    S --> G["几何节点<br/>V 字针目 · 填充棉<br/>绒毛曲线 · 跟随变形"]
    G --> D["钩针玩偶"]
```

1. **工作网格：** 按静止姿势读取网格，把三角形细分到明显小于一针。超高密度的网格会先合并顶点降低密度。
2. **圈：** 对每个独立部件，沿表面测量到起针点的距离（近似测地距离）。每隔一个行高取一条等距线，就是一圈。
3. **针目：** 把每个闭合的圈均分成整数个针目，每隔一圈错开半针。每个针目从模型取色，并记录这一圈的方向。
4. **几何节点：** **Kagibari Crochet** 节点组把针目点变成填充棉上的 V 字毛线圈，并让它们在变形时始终贴在表面上；**Kagibari Fuzz** 在上面长出绒毛曲线。两者都是存在文件里的普通节点组，没装插件的电脑也能渲染出一样的效果。

## 🚀 快速上手

### 交给 AI 智能体（推荐）

如果你在用能操作电脑的 AI 智能体（Claude Code、Codex 等），只要发这一句：

> 按照 https://github.com/kanaworksai-hue/kagibari 的 AGENTS.md 安装 Kagibari，然后在 Blender 里把我的角色变成钩针玩偶。

之后看着预览，用平常的话微调就行：

- “改成毛绒玩具的感觉。”
- “毛线再粗一点。”
- “毛线只用四种颜色。”
- “全部用米白色的毛线。”
- “从头顶开始钩。”

### 自己安装

**需要：** Blender 5.0 及以上（已在 Blender 5.0 上测试）。最终渲染推荐用 Cycles。

1. 从 [Releases](https://github.com/kanaworksai-hue/kagibari/releases/latest) 下载 `kagibari-x.y.z.zip`（不要解压）
2. Blender → 编辑 → 偏好设置 → 获取扩展 → 右上角 ⌄ → **从磁盘安装…** → 选择这个 zip

![从磁盘安装](docs/images/install.jpg)

### 使用方法

1. 在 3D 视图中按 **N** → **Kagibari** 标签
2. 选中网格，点 **一键钩织**。模型很密时需要等一会儿，完成后会显示针数
3. 选择 **钩织** 或 **毛绒**，在 **外观（实时）** 里调整毛线
4. 改了 **针目宽度**、**起针** 或颜色后点 **重新生成**；点 **删除钩织** 恢复原样
5. 用 Cycles 渲染（**F12**）

<p align="center">
  <img src="docs/images/panel.jpg" alt="Blender 中的 Kagibari 面板（English、日本語、简体中文、한국어）" width="820">
</p>

### 效果更好的小技巧

Kagibari 会一针一针地照着模型的形状和颜色钩，所以模型本身比任何参数都重要。

- **简单圆润的模型效果最好：** 大圆脑袋、胖乎乎的身体、短手短脚、连指手套一样的手、3–4 种纯色、豆豆眼。这正是真钩针玩偶的设计方式。手指、细尖刺，以及比一针还小的花纹，钩出来会皱成一团或者糊掉。
- **眼睛要够大：** 眼睛最好至少有三四针宽。把眼睛做成独立物体（珠子或纽扣），钩出来就很清晰。
- **应用缩放：** 物体被拉伸过的话，针目也会被拉伸（Ctrl+A → 缩放）。
- **按真实尺寸来想：** 默认一针 1.2 cm，适合高约 30 cm 的玩具。模型更大时，调大“针目宽度”（针数更少、更粗），或者把模型缩小。

<details>
<summary><b>用 AI 做适合钩织的模型</b></summary>

先用图像生成 AI 出设计图，再用任意一个图生 3D 服务转成 3D 模型，然后用默认参数点“一键钩织”。效果不错的提示词（直接用英文即可）：

```
3D render of a cute chibi <character> toy figure designed to be made as a crocheted amigurumi doll:
big round head, chunky round body, short stubby legs, mitten hands (no fingers), <one or two simple features>.
Only 3-4 flat solid colors: <list>. Eyes are two glossy round black beads, tiny nose.
No gradients, no painted shading, no small details, no patterns, no text. Smooth matte vinyl toy surface.
Full body, front view turned slightly (3/4), centered, plain pure white background, soft even studio light.
```

如果生成的模型带底座或一个小的辅助球体，请在“一键钩织”之前删掉。
</details>

## 🎛️ 可调整的内容

<details>
<summary><b>Kagibari 钩针编织面板</b></summary>

| 设置 | 作用 |
|---|---|
| 一键钩织 / 重新生成 | 用针目包住当前网格（改了下面的设置后再点一次） |
| 钩织 / 毛绒 | 外观：带轻微绒毛的针目，或盖住针目的浓密绒毛 |
| 针目宽度 / 行高 | 一针的大小和圈与圈的间距（世界单位） |
| 起针：轴向 / 3D 游标 | 第一圈（魔术环）的位置：每个部件沿轴向的末端（自动 = 最长的轴），或离 3D 游标最近的部件从游标处起针 |
| 颜色：材质 / 颜色属性 / 单色 | 毛线颜色从哪里来；单色使用“毛线颜色” |
| 毛线色数 | 把颜色合并成这么多种毛线色（0 = 保留所有颜色） |
| 随机种子 | 换一组针目扭转和颜色归类的随机变化 |
| 删除钩织 | 删除钩织，重新显示原物体 |

</details>

<details>
<summary><b>外观（实时）</b></summary>

| 设置 | 作用 |
|---|---|
| 毛线粗细 | 毛线半径（相对针目宽度） |
| 针目鼓起 | 针目线圈鼓起的程度 |
| 大小随机 / 角度随机 | 每个针目随机的大小和扭转，更有手工感 |
| 填充棉 | 针目下面塞满棉花的身体（填住缝隙） |
| 渲染时关闭绒毛 / 视图中显示绒毛 | 渲染时不要绒毛 / 在视图中显示绒毛（很耗性能，默认关闭） |
| 绒毛密度 / 根部 / 末端 | 纤维数量（按物体未缩放时的表面，每平方厘米），以及纤维起始处和最长纤维末端离身体的高度 |
| 绒毛粗细 / 散开 | 纤维半径，以及偏离表面的倾斜程度 |

这些值同时也是 `_Crochet` 和 `_Fuzz` 物体上 **Kagibari** 修改器的输入，所以也可以打关键帧做动画。点“一键钩织”或“重新生成”时，绒毛参数会恢复为所选外观的默认值。
</details>

## ❓ 常见问题

<details>
<summary><b>用 Cycles 还是 EEVEE？</b></summary>

两个都能渲染。毛线颜色和柔软的绒毛在 Cycles 里最准确，最终出图推荐 Cycles。EEVEE 里针目颜色会稍微偏淡。
</details>

<details>
<summary><b>绑了骨骼的角色能用吗？</b></summary>

能。一键钩织按静止姿势读取网格，之后针目会跟随骨架、形态键和其他变形修改器。照常给角色做动画就行。
</details>

<details>
<summary><b>眼睛变成了一团色块。</b></summary>

因为眼睛只有两三针宽。把“针目宽度”调小、把模型的眼睛做大，或者把眼睛做成独立物体。也请看[效果更好的小技巧](#效果更好的小技巧)。
</details>

<details>
<summary><b>针目看起来被拉伸了。</b></summary>

物体的缩放不均匀（面板上也会提示）。用 Ctrl+A → 缩放 应用缩放，再点“重新生成”。
</details>

<details>
<summary><b>会很卡吗？</b></summary>

每个针目都是实例，绒毛在视图中默认关闭。钩了很多物体的大场景，针目和绒毛都会很多：可以调低“绒毛密度”，或者给离镜头远的物体勾上“渲染时关闭绒毛”。几百万面的网格要先减面，所以“一键钩织”会多花一些时间。
</details>

<details>
<summary><b>导入的模型多了一个小毛线球。</b></summary>

有些 AI 3D 生成服务会在文件里放一个小的辅助球体。请在“一键钩织”之前删掉它（智能体脚本会自动去掉没有材质的小网格）。
</details>

<details>
<summary><b>做出来的图片和视频可以商用吗？</b></summary>

可以。用 Kagibari 渲染的图片和视频属于你，可以自由使用，包括商用。GPL 只约束插件的代码，不约束你用它做出来的作品。不需要署名，但如果加上 `Made with Kagibari by @KanaWorks_AI`，我们会很开心。
</details>

## 📝 署名

Kagibari 免费，也可以商用。

**再分发、修改或打包本插件时**（fork、修改版、移植版、包含它的合集或产品，无论收费与否），**必须**在插件说明和文档中原样保留以下署名（依据 GPL-3.0 第 7 条 (b) 的附加条款，详见 [NOTICE.md](NOTICE.md)）：

```
Kagibari by KanaWorks_AI (@KanaWorks_AI) — https://github.com/kanaworksai-hue/kagibari
```

**你做出的图片和视频**不需要署名。如果愿意，在帖子或简介里加上这一行我们会很开心：

```
Made with Kagibari by @KanaWorks_AI
```

## ⭐ 点个 Star 支持一下

如果你喜欢 Kagibari，欢迎在[仓库页面](https://github.com/kanaworksai-hue/kagibari)右上角点一下 **⭐ Star**。免费，只要一秒。

- **让更多人看到：** Star 越多，在 GitHub 上越容易被发现。
- **让更新持续下去：** 这是继续做新外观和新针法的真正动力。

也欢迎在 [Issue](https://github.com/kanaworksai-hue/kagibari/issues) 里反馈 bug 和想要的功能，或者在 X 上带上 [@KanaWorks_AI](https://x.com/KanaWorks_AI) 分享你的钩织作品。

## 🧩 KanaWorks 插件

同一作者的免费开源 Blender 插件。每一个都可以一句话交给 AI 智能体来用。

<table>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kagibari"><img src="docs/social_preview.png" width="300" alt="Kagibari"></a><br><b>Kagibari</b>（本页）<br><sub>任何网格一键变成钩针玩偶或毛绒玩具，带骨骼也行</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/harappa"><img src="https://raw.githubusercontent.com/kanaworksai-hue/harappa/main/docs/social_preview.png" width="300" alt="Harappa"></a><br><b><a href="https://github.com/kanaworksai-hue/harappa">Harappa</a></b><br><sub>一键生成动画背景的原野、树和天空，还有池塘、瀑布和天气</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/senga-sketch"><img src="https://raw.githubusercontent.com/kanaworksai-hue/senga-sketch/main/docs/social_preview.png" width="300" alt="Senga Sketch"></a><br><b><a href="https://github.com/kanaworksai-hue/senga-sketch">Senga Sketch</a></b><br><sub>把 3D 变成钢笔线画：排线、铅笔、铜版画、网点</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/painterly-25d"><img src="https://raw.githubusercontent.com/kanaworksai-hue/painterly-25d/main/docs/social_preview.png" width="300" alt="Painterly 2.5D"></a><br><b><a href="https://github.com/kanaworksai-hue/painterly-25d">Painterly 2.5D</a></b><br><sub>把 3D 变成手绘画：油画、水彩、蜡笔、赛璐璐</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kirapaint"><img src="https://raw.githubusercontent.com/kanaworksai-hue/kirapaint/main/docs/social_preview.png" width="300" alt="KiraPaint"></a><br><b><a href="https://github.com/kanaworksai-hue/kirapaint">KiraPaint</a></b><br><sub>把 3D 变成闪闪发光的绘画风 2.5D：碎钻光泽和星光</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/mochitoon"><img src="https://raw.githubusercontent.com/kanaworksai-hue/mochitoon/main/docs/social_preview.png" width="300" alt="MochiToon"></a><br><b><a href="https://github.com/kanaworksai-hue/mochitoon">MochiToon</a></b><br><sub>把 3D 变成可爱漫画风：彩色阴影、爱心和星星网点</sub></td>
</tr>
</table>

## 🛠️ 开发

```bash
# 无界面测试
blender -b --factory-startup --python-exit-code 1 -P tests/run_tests.py

# 钩织并渲染一条带骨骼的演示鲨鱼（同时保存 shark_demo.blend）
blender -b --factory-startup --python-exit-code 1 -P examples/demo_shark.py -- out/ 64

# 把可安装的 zip 打包到 dist/
BLENDER=blender ./build.sh
```

```
kagibari/
  __init__.py      设置、操作符、面板
  core.py          一键钩织 / 重新生成 / 删除、两种外观、高密度网格减面
  rounds.py        工作网格、测地距离、圈和针目（numpy）
  colors.py        从材质、贴图、颜色属性取毛线颜色；k-means 减色
  nodes.py         Kagibari Crochet 和 Kagibari Fuzz 节点组
  translations.py  界面翻译（日本語、简体中文、한국어）
agent/kagibari_agent.py  给 AI 智能体用的命令行
examples/demo_shark.py   带骨骼的演示模型
```

## 📄 许可与致谢

- **本插件：** Copyright © 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)，以 [GPL-3.0-or-later](LICENSE) 发布（附带再分发时需署名的附加条款，见 [NOTICE.md](NOTICE.md)）。
- **品牌：** KanaWorks_AI 的名称、logo 和角色 Kana 的权利归東京AI映像合同会社所有，**不在** GPL 授权范围内，详见 [docs/brand](docs/brand/README.md)。
- 图中的角色和道具是为本项目用图像生成 AI 设计、再用图生 3D 服务转成模型，最后用 Kagibari 钩织出来的。
- **Blender** 是 Blender Foundation 的商标。本项目是独立项目，与 Blender Foundation 无关，也未获其认可。

<br>

<div align="center">

<a href="https://x.com/KanaWorks_AI"><img src="docs/brand/kana-wave.png" width="150" alt="挥手的 KanaWorks_AI 吉祥物 Kana"></a>

<p><b>Made with ♥ by <a href="https://x.com/KanaWorks_AI">KanaWorks_AI</a></b></p>

<p><sub>如果 Kagibari 对你有帮助，一个 ⭐ 就是下一次更新的动力。更多项目：<a href="https://github.com/kanaworksai-hue">github.com/kanaworksai-hue</a></sub></p>

</div>
