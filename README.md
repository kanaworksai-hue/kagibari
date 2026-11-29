<div align="center">

<img src="docs/assets/banner-ja.jpg" alt="Kagibari：ボタンひとつで、あみぐるみに。Blender 用の無料アドオン" width="820">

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

<p><a href="https://github.com/kanaworksai-hue"><img src="docs/brand/kanaworks-mark.png" height="22" alt="" align="absmiddle"></a>&nbsp;<a href="https://github.com/kanaworksai-hue"><b>KanaWorks_AI のプロジェクト</b></a>&nbsp;·&nbsp;<a href="#-kanaworks-のアドオン">シリーズ一覧</a></p>

**日本語** | [English](README.en.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md)

[🎨 ギャラリー](#-ギャラリー) · [🚀 はじめかた](#-はじめかた) · [🎛️ 調整できること](#️-調整できること) · [❓ FAQ](#-faq) · [⭐ Star で応援](#-star-で応援する)

</div>

**Kagibari（かぎ針）** は、どんなメッシュもボタンひとつで**かぎ針編みのあみぐるみ**や**ふわふわのぬいぐるみ**にできる無料の Blender アドオンです。モデルを選んで「**かぎ針編みにする**」を押すと、全体が毛糸の編み目で覆われます。編み目は本物のあみぐるみと同じように、「わの作り目」から一段ずつ外へ広がっていきます。毛糸の色はモデル自身のテクスチャから拾い、編み目の下には綿の詰まった本体、表面にはやわらかな毛羽がつきます。

ボーンの入ったキャラクターもそのまま動かせます。編み目がアーマチュアについていくので、あみぐるみが歩いたり踊ったりできます。インストールから仕上がりのレンダリングまで、AI エージェントに一言で頼むこともできます。

<p align="center">
  <img src="docs/images/hero_before_after.jpg" alt="5体のおもちゃのモデル（上）と、かぎ針編みにしたあと（下）" width="820">
  <br><sub>上が元のモデル、下が「かぎ針編みにする」をひと押ししたあと（設定は初期値のまま）。</sub>
</p>

## ✨ 特長

<table>
<tr>
<td align="center" width="25%"><img src="docs/assets/icon-click.png" width="72" alt=""><br><b>ボタンひとつ</b><br><sub>編み目・毛糸の色・中綿・毛羽をまとめて</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-yarn.png" width="72" alt=""><br><b>かぎ針編みもぬいぐるみも</b><br><sub>数えられるほどの編み目か、密でやわらかな毛並み</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-rig.png" width="72" alt=""><br><b>ボーンで動く</b><br><sub>アーマチュアやシェイプキーなどの変形に編み目がついていく</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-agent.png" width="72" alt=""><br><b>AI エージェントに頼める</b><br><sub>一言でインストールから編み上げ・プレビューまで</sub></td>
</tr>
</table>

- **本物と同じ段の編み方：** メッシュの離れたパーツごとに編み始め（わの作り目）があり、そこから表面に沿って一段ずつ外へ広がります。どの段も編み目の数は整数で、一段ごとに半目ずらすので、細編みでぐるぐる編んだように見えます。
- **毛糸の色はモデルから：** マテリアルのベースカラー（画像テクスチャは UV で色を拾います）、カラー属性、好きな単色のどれかから。色は数色の毛糸（初期値 8 色）にまとめるので、プリントのようなテクスチャも写真ではなく毛糸の色替えに見えます。
- **2つの見た目：** **かぎ針編み**は V 字の編み目にほんのり毛羽、**ぬいぐるみ**は編み目を密な毛で覆った、フリースやミンキー生地のような見た目です。切り替えたら「作り直す」を押します。
- **アニメーションについていく：** モデルが変形しても（アーマチュア、シェイプキー、ラティスなど）、編み目は表面に貼りついたままです。レストポーズの形から編むので、どんなポーズのキャラクターにもそのまま使えます。
- **見た目はリアルタイムに：** 毛糸の太さ、編み目のふくらみ、大きさや角度のばらつき、中綿、毛羽の設定は、パネルで変えるとすぐ反映されます。作り直す必要はありません。
- **生成モデルにも強い：** AI の 3D 生成で作ったとても密なメッシュは、編み目を並べる前に自動で間引きます。乱れた三角形があっても止まりません。
- **元のモデルは消えない：** 元のオブジェクトは残ります（レンダリングでは非表示、ビューポートではワイヤーフレーム）。「**編み目を削除**」で元どおりに戻ります。
- **英語・日本語・简体中文・한국어の UI：** Blender の言語設定に合わせて自動で切り替わります。

## 🎨 ギャラリー

### 森のあみぐるみジオラマ

ここに写っているものは全部「かぎ針編みにする」を通しています。動物たち、きのこの家、木、たき火、丸太、草地まで。

![かぎ針編みの森：毛糸のたき火を囲むクマ・フクロウ・かっぱ・うさぎ、松の木ときのこの家のあるジオラマ全体](docs/images/forest.jpg)

![たき火から外へ向かって、森のジオラマが一目ずつ毛糸に変わっていく様子](docs/images/knit_wave.gif)

### かぎ針編みとぬいぐるみ

同じサメを2つの見た目で。ワンクリックで切り替えて「作り直す」を押すだけです。

![かぎ針編み（編み目が見える）とぬいぐるみ（やわらかな毛）のサメ](docs/images/looks.jpg)

### ボーンで動く

アーマチュアでポーズをつけると、編み目もいっしょに動きます。

![レストポーズのサメと、アーマチュアで曲げたサメ。編み目がついていく](docs/images/rig_follow.jpg)

## 🧭 しくみ

```mermaid
flowchart LR
    M["あなたのメッシュ<br/>（ボーンありでも OK）"] --> W["作業用メッシュ<br/>レストポーズ・三角形を細かく<br/>密なメッシュは間引き"]
    W --> R["段<br/>わの作り目からの<br/>表面に沿った距離"]
    R --> S["編み目<br/>段ごとに整数の目数<br/>半目ずらし・毛糸の色"]
    S --> G["Geometry Nodes<br/>V 字の編み目・中綿<br/>毛羽のカーブ・変形に追従"]
    G --> D["あみぐるみ"]
```

1. **作業用メッシュ：** メッシュをレストポーズの形で読み込み、三角形が編み目より十分小さくなるまで分割します。とても密なメッシュは先に頂点をまとめて軽くします。
2. **段：** 離れたパーツごとに、編み始めからの距離を表面に沿って測ります（測地線距離の近似）。段の高さごとの等距離線が、それぞれの段になります。
3. **編み目：** 閉じた段を整数個の編み目に分け、一段おきに半目ずらします。編み目ごとにモデルから色を拾い、段の向きを記録します。
4. **Geometry Nodes：** **Kagibari Crochet** ノードグループが編み目の点を、中綿の上に並ぶ V 字の毛糸ループに変え、変形しても表面から離れないようにします。**Kagibari Fuzz** がその上に毛羽のカーブを生やします。どちらもファイルに入る普通のノードグループなので、アドオンがない環境でも同じようにレンダリングできます。

## 🚀 はじめかた

### AI エージェントに頼む（おすすめ）

パソコンを操作できる AI エージェント（Claude Code、Codex など）を使っているなら、これを送るだけです。

> https://github.com/kanaworksai-hue/kagibari の AGENTS.md に従って Kagibari をインストールして、Blender で私のキャラクターをかぎ針編みのあみぐるみにして。

あとはプレビューを見ながら、ふつうの言葉で調整できます。

- 「ぬいぐるみっぽくして」
- 「もっと太い毛糸で」
- 「毛糸は4色だけにして」
- 「全部クリーム色の毛糸で」
- 「頭のてっぺんから編み始めて」

### 自分でインストールする

**必要なもの：** Blender 5.0 以降（Blender 5.0 で動作確認）。仕上げのレンダリングは Cycles がおすすめです。

1. [Releases](https://github.com/kanaworksai-hue/kagibari/releases/latest) から `kagibari-x.y.z.zip` をダウンロード（解凍しないでください）
2. Blender → 編集 → プリファレンス → エクステンションを入手 → 右上の ⌄ → **ディスクからインストール…** → zip を選ぶ

![ディスクからインストール](docs/images/install.jpg)

### 使い方

1. 3D ビューで **N** キー → **Kagibari** タブ
2. メッシュを選んで「**かぎ針編みにする**」。密なモデルでは少し時間がかかります。終わると編み目の数が表示されます
3. 「**かぎ針編み**」か「**ぬいぐるみ**」を選び、「**見た目（リアルタイム）**」で毛糸を調整
4. 「**目の幅**」「**編み始め**」や色を変えたら「**作り直す**」。「**編み目を削除**」で元に戻ります
5. Cycles でレンダリング（**F12**）

<p align="center">
  <img src="docs/images/panel.jpg" alt="Blender の Kagibari パネル（English、日本語、简体中文、한국어）" width="820">
</p>

### きれいに仕上げるコツ

Kagibari はモデルの形と色を一目ずつ写し取ります。どの設定よりも、元のモデルが仕上がりを左右します。

- **シンプルで丸いモデルがいちばん映えます：** 大きな丸い頭、ずんぐりした体、短い手足、ミトンのような手、3〜4 色のベタ塗り、ビーズの目。本物のあみぐるみと同じデザインです。指や細いトゲ、編み目より小さい描き込みは、しわくちゃになったりぼやけたりします。
- **目は大きめに：** 目の幅は最低でも 3〜4 目ほど欲しいところです。目を別オブジェクト（ビーズやボタン）として作っておけば、くっきり出ます。
- **スケールを適用する：** オブジェクトが引き伸ばされていると、編み目も引き伸ばされます（Ctrl+A → スケール）。
- **実際の大きさで考える：** 初期値の目の幅は 1.2 cm で、高さ 30 cm くらいのおもちゃ向けです。大きなモデルでは「目の幅」を上げる（目が少なく太くなる）か、モデルを縮めてください。

<details>
<summary><b>AI であみぐるみ向けのモデルを作るには</b></summary>

画像生成 AI でデザイン画を作り、好きな画像→3D 生成サービスで 3D にしてから、初期設定のまま「かぎ針編みにする」を押します。うまくいくプロンプトの例（英語のまま使えます）：

```
3D render of a cute chibi <character> toy figure designed to be made as a crocheted amigurumi doll:
big round head, chunky round body, short stubby legs, mitten hands (no fingers), <one or two simple features>.
Only 3-4 flat solid colors: <list>. Eyes are two glossy round black beads, tiny nose.
No gradients, no painted shading, no small details, no patterns, no text. Smooth matte vinyl toy surface.
Full body, front view turned slightly (3/4), centered, plain pure white background, soft even studio light.
```

生成されたモデルに台座や小さな補助用の球がついていたら、「かぎ針編みにする」の前に削除してください。
</details>

## 🎛️ 調整できること

<details>
<summary><b>Kagibari かぎ針編みパネル</b></summary>

| 設定 | 内容 |
|---|---|
| かぎ針編みにする / 作り直す | アクティブなメッシュを編み目で覆う（下の設定を変えたらもう一度） |
| かぎ針編み / ぬいぐるみ | 見た目：ほんのり毛羽のある編み目か、編み目を覆う密な毛 |
| 目の幅 / 段の高さ | 1 目の大きさと段の間隔（ワールド単位） |
| 編み始め：軸 / 3Dカーソル | 最初の段（わの作り目）の位置：各パーツの軸方向の先端（自動 = いちばん長い軸）、または 3Dカーソルにいちばん近いパーツをカーソルの位置から編み始める |
| 色：マテリアル / カラー属性 / 単色 | 毛糸の色をどこから取るか。単色は「毛糸の色」を使います |
| 毛糸の色数 | 毛糸の色をこの数まで減らす（0 = 減らさない） |
| シード | 編み目のねじれと色のまとめ方のばらつきを別のパターンにする |
| 編み目を削除 | 編み目を消して元のオブジェクトを表示に戻す |

</details>

<details>
<summary><b>見た目（リアルタイム）</b></summary>

| 設定 | 内容 |
|---|---|
| 毛糸の太さ | 毛糸の半径（目の幅に対する比率） |
| 編み目のふくらみ | 編み目のループがどれだけふくらむか |
| 大きさのばらつき / 角度のばらつき | 編み目ごとのランダムな大きさとねじれ（手編みらしさ） |
| 中綿 | 編み目の下の綿の詰まった本体（すき間を埋めます） |
| レンダリングで毛羽を表示しない / ビューポートに毛羽を表示 | レンダリングで毛羽を消す / ビューポートに毛羽を出す（重いので初期状態はオフ） |
| 毛羽の密度 / 根元 / 先端 | 繊維の本数（オブジェクトのスケール適用前の表面 1 cm² あたり）と、本体から、繊維が生え始める高さと、いちばん長い繊維の先端までの高さ |
| 毛羽の太さ / 広がり | 繊維の半径と、表面からどれだけ傾くか |

同じ値が `_Crochet` と `_Fuzz` オブジェクトの **Kagibari** モディファイアーの入力にもなっているので、アニメーションもできます。「かぎ針編みにする」「作り直す」を押すと、毛羽の値は選んだ見た目の初期値に戻ります。
</details>

## ❓ FAQ

<details>
<summary><b>Cycles と EEVEE、どちらで使えますか？</b></summary>

どちらでもレンダリングできます。毛糸の色とやわらかな毛羽がきちんと出るのは Cycles なので、仕上げは Cycles がおすすめです。EEVEE では編み目の色が少し淡く見えます。
</details>

<details>
<summary><b>ボーン入りのキャラクターにも使えますか？</b></summary>

はい。「かぎ針編みにする」はメッシュをレストポーズの形で読み込み、そのあとは編み目がアーマチュアやシェイプキー、ほかの変形モディファイアーについていきます。いつもどおりアニメーションをつけてください。
</details>

<details>
<summary><b>目が色のかたまりになってしまいました。</b></summary>

目の幅が 2〜3 目しかないためです。「目の幅」を小さくするか、モデルの目を大きくするか、目を別オブジェクトにしてください。[きれいに仕上げるコツ](#きれいに仕上げるコツ)も見てください。
</details>

<details>
<summary><b>編み目が引き伸ばされて見えます。</b></summary>

オブジェクトのスケールが不均一です（パネルにも注意が出ます）。Ctrl+A → スケールで適用してから「作り直す」を押してください。
</details>

<details>
<summary><b>重くなりませんか？</b></summary>

編み目は1つ1つがインスタンスで、毛羽はビューポートでは初期状態でオフです。たくさんのオブジェクトを編んだ大きなシーンでは編み目も毛羽も多くなるので、「毛羽の密度」を下げるか、カメラから遠いものは「レンダリングで毛羽を表示しない」にしてください。何百万面もあるメッシュは、先に間引くぶん「かぎ針編みにする」に時間がかかります。
</details>

<details>
<summary><b>読み込んだモデルに、かぎ針編みの小さな玉がひとつ増えました。</b></summary>

AI の 3D 生成サービスの中には、ファイルに小さな補助用の球を入れるものがあります。「かぎ針編みにする」の前に削除してください（エージェント用スクリプトは、マテリアルのない小さなメッシュを自動で除きます）。
</details>

<details>
<summary><b>作った画像や動画は商用で使えますか？</b></summary>

はい。Kagibari で作ったレンダリングや動画はあなたの作品で、商用でも自由に使えます。GPL が適用されるのはアドオンのコードだけで、それを使って作った作品には適用されません。クレジットは不要ですが、`Made with Kagibari by @KanaWorks_AI` と入れていただけると嬉しいです。
</details>

## 📝 クレジット表記

Kagibari は無料で、商用でも使えます。

**アドオンを再配布・改変・同梱するとき**（フォーク、改変版、移植版、パックや製品への同梱など。有償・無償を問いません）は、次の表記をアドオンの説明文とドキュメントにそのまま残すことが**必須**です（GPL-3.0 第7条(b)に基づく追加条項。詳しくは [NOTICE.md](NOTICE.md)）。

```
Kagibari by KanaWorks_AI (@KanaWorks_AI) — https://github.com/kanaworksai-hue/kagibari
```

**作った画像や動画**にはクレジットは必要ありません。よければ投稿文や概要欄に入れてもらえると嬉しいです。

```
Made with Kagibari by @KanaWorks_AI
```

## ⭐ Star で応援する

Kagibari を気に入ったら、[リポジトリのページ](https://github.com/kanaworksai-hue/kagibari)の右上にある **⭐ Star** を押してもらえると嬉しいです。無料で、1秒で終わります。

- **もっと多くの人に届く：** Star が増えると GitHub で見つけてもらいやすくなります。
- **アップデートの励みになる：** 新しい見た目や編み方を作り続ける力になります。

ほかにも、バグや欲しい機能を [Issue](https://github.com/kanaworksai-hue/kagibari/issues) で教えてもらったり、X で [@KanaWorks_AI](https://x.com/KanaWorks_AI) をつけて作品を投稿してもらえたりすると、とても励みになります。

## 🧩 KanaWorks のアドオン

同じ作者による、無料でオープンソースの Blender アドオンです。どれも AI エージェントに一言頼むだけで使えます。

<table>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kagibari"><img src="docs/social_preview.png" width="300" alt="Kagibari"></a><br><b>Kagibari</b>（このページ）<br><sub>どんなメッシュもかぎ針編みのあみぐるみやぬいぐるみに。ボーン入りもそのまま</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/harappa"><img src="https://raw.githubusercontent.com/kanaworksai-hue/harappa/main/docs/social_preview.png" width="300" alt="Harappa"></a><br><b><a href="https://github.com/kanaworksai-hue/harappa">Harappa</a></b><br><sub>アニメ背景の原っぱ・木・空に、池・滝・天気までワンクリックで</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/senga-sketch"><img src="https://raw.githubusercontent.com/kanaworksai-hue/senga-sketch/main/docs/social_preview.png" width="300" alt="Senga Sketch"></a><br><b><a href="https://github.com/kanaworksai-hue/senga-sketch">Senga Sketch</a></b><br><sub>3D をペンで描いた線画に。ハッチング・鉛筆・銅版画・トーン</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/painterly-25d"><img src="https://raw.githubusercontent.com/kanaworksai-hue/painterly-25d/main/docs/social_preview.png" width="300" alt="Painterly 2.5D"></a><br><b><a href="https://github.com/kanaworksai-hue/painterly-25d">Painterly 2.5D</a></b><br><sub>3D を手描きの絵に。油絵・水彩・クレヨン・アニメ塗り</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kirapaint"><img src="https://raw.githubusercontent.com/kanaworksai-hue/kirapaint/main/docs/social_preview.png" width="300" alt="KiraPaint"></a><br><b><a href="https://github.com/kanaworksai-hue/kirapaint">KiraPaint</a></b><br><sub>3D をキラキラの絵画風 2.5D に。砕いたダイヤのツヤと星の光</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/mochitoon"><img src="https://raw.githubusercontent.com/kanaworksai-hue/mochitoon/main/docs/social_preview.png" width="300" alt="MochiToon"></a><br><b><a href="https://github.com/kanaworksai-hue/mochitoon">MochiToon</a></b><br><sub>3D をかわいいマンガ風に。色つきの影、ハートや星の網点</sub></td>
</tr>
</table>

## 🛠️ 開発

```bash
# ヘッドレスのテスト
blender -b --factory-startup --python-exit-code 1 -P tests/run_tests.py

# ボーン入りのデモ用サメを編んでレンダリング（shark_demo.blend も保存）
blender -b --factory-startup --python-exit-code 1 -P examples/demo_shark.py -- out/ 64

# インストール用 zip を dist/ に作る
BLENDER=blender ./build.sh
```

```
kagibari/
  __init__.py      設定、オペレーター、パネル
  core.py          かぎ針編みにする / 作り直す / 削除、2つの見た目、密なメッシュの間引き
  rounds.py        作業用メッシュ、測地線距離、段と編み目（numpy）
  colors.py        マテリアル・テクスチャ・カラー属性からの毛糸の色、k-means での減色
  nodes.py         Kagibari Crochet と Kagibari Fuzz のノードグループ
  translations.py  UI の翻訳（日本語、简体中文、한국어）
agent/kagibari_agent.py  AI エージェント用のコマンドライン
examples/demo_shark.py   ボーン入りのデモモデル
```

## 📄 ライセンスとクレジット

- **このアドオン：** Copyright © 2026 東京AI映像合同会社。[GPL-3.0-or-later](LICENSE) で公開しています（再配布時のクレジット表記を求める追加条項付き。[NOTICE.md](NOTICE.md)）。
- **ブランド：** KanaWorks_AI の名称、ロゴ、キャラクター Kana の権利は東京AI映像合同会社に帰属し、GPL の対象**外**です。詳しくは [docs/brand](docs/brand/README.md) を見てください。
- 画像に登場するキャラクターや小物は、このプロジェクトのために画像生成 AI でデザインし、画像→3D 生成サービスで 3D にしてから Kagibari で編んだものです。
- **Blender** は Blender Foundation の商標です。本プロジェクトは独立したプロジェクトで、Blender Foundation とは提携しておらず、承認も受けていません。

<br>

<div align="center">

<a href="https://x.com/KanaWorks_AI"><img src="docs/brand/kana-wave.png" width="150" alt="KanaWorks_AI のマスコット、手を振る Kana"></a>

<p><b>Made with ♥ by <a href="https://x.com/KanaWorks_AI">KanaWorks_AI</a></b></p>

<p><sub>Kagibari が役に立ったら、⭐ が次のアップデートの励みになります。ほかのプロジェクト：<a href="https://github.com/kanaworksai-hue">github.com/kanaworksai-hue</a></sub></p>

</div>
