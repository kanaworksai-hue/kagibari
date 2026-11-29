# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""UI translations: English source text -> Japanese, Simplified Chinese, Korean.

Blender picks them up when Preferences > Interface > Translation is set to one of these languages.
Add a row to STRINGS for every new UI string (labels, tooltips, reports); test_translations checks coverage.
"""
import bpy

LOCALES = ("ja_JP", "zh_HANS", "ko_KR")
# Own translation context: Blender's built-in catalog wins over add-on dictionaries for msgids it
# already knows ("Row Height" would show Blender's 列の高さ = column height), a private context avoids that.
CTX = "Kagibari"

# English msgid: (Japanese, Simplified Chinese, Korean)
STRINGS = {
    # panels
    "Kagibari Crochet": ("Kagibari かぎ針編み", "Kagibari 钩针编织", "Kagibari 코바늘 뜨개"),
    "About": ("このアドオンについて", "关于", "정보"),
    "Free add-ons (GitHub)": ("無料アドオン（GitHub）", "免费插件（GitHub）", "무료 애드온 (GitHub)"),
    "Look (live)": ("見た目（リアルタイム）", "外观（实时）", "외관 (실시간)"),
    "Select a mesh object": ("メッシュオブジェクトを選択してください", "请选择一个网格物体", "메시 오브젝트를 선택하세요"),
    "{} stitches": ("{} 目", "{} 针", "{}코"),
    "Fuzz off in renders": ("レンダリングで毛羽を表示しない", "渲染时关闭绒毛", "렌더링에서 보풀 끄기"),
    # operators
    "Crochetify": ("かぎ針編みにする", "一键钩织", "코바늘 뜨개로 변환"),
    "Cover the active mesh with crochet stitches (rebuilds if it already has them)": (
        "アクティブなメッシュをかぎ針編みの編み目で覆います（既にある場合は作り直します）",
        "用针目钩满当前网格（已生成则重新生成）",
        "활성 메시를 코바늘 뜨개 코로 덮습니다 (이미 있으면 다시 만듭니다)"),
    "Rebuild": ("作り直す", "重新生成", "다시 만들기"),
    "Remove Crochet": ("編み目を削除", "删除钩织", "뜨개 삭제"),
    "Delete the crochet object and restore the source object's visibility": (
        "編み目オブジェクトを削除し、元のオブジェクトの表示を元に戻します",
        "删除钩织物体，并恢复原物体的显示",
        "뜨개 오브젝트를 삭제하고 원본 오브젝트의 표시 상태를 되돌립니다"),
    # settings
    "Look": ("見た目", "外观", "외관"),
    "Crochet": ("かぎ針編み", "钩织", "코바늘 뜨개"),
    "Yarn stitches with a light fibre halo (amigurumi)": (
        "毛糸の編み目に、ほんのり毛羽立ちを加えます（あみぐるみ風）",
        "毛线针目，带轻微绒毛（钩织玩偶）",
        "살짝 보풀이 있는 털실 뜨개 (아미구루미)"),
    "Plush": ("ぬいぐるみ", "毛绒", "봉제 인형"),
    "Dense fur over the stitches (fleece / minky plush toy)": (
        "編み目を密な毛で覆います（フリース・ミンキー生地のぬいぐるみ風）",
        "浓密绒毛盖住针目（摇粒绒 / 水晶超柔毛绒玩具）",
        "코 위를 촘촘한 털이 덮은 모양 (플리스/밍키 원단 봉제 인형)"),
    "Stitch Width": ("目の幅", "针目宽度", "코 너비"),
    "Width of one stitch in world units": ("1 目の幅（ワールド単位）", "单个针目的宽度（世界单位）", "코 하나의 너비 (월드 단위)"),
    "Row Height": ("段の高さ", "行高", "단 높이"),
    "Distance between crochet rounds": ("段と段の間隔", "每圈之间的距离", "단과 단 사이의 간격"),
    "Start": ("編み始め", "起针", "시작점"),
    "Where the first round (magic ring) is": (
        "最初の段（わの作り目）を始める位置", "第一圈（魔术环）的位置", "첫 단(매직링)의 위치"),
    "Axis": ("軸", "轴向", "축"),
    "Start every piece at its tip along an axis": (
        "各パーツを、軸方向のいちばん先端から編み始めます",
        "每个部件从沿轴向的末端起针",
        "각 파츠를 축 방향 끝에서 시작합니다"),
    "3D Cursor": ("3Dカーソル", "3D 游标", "3D 커서"),
    "Start the piece nearest to the 3D cursor at the cursor": (
        "3Dカーソルにいちばん近いパーツを、カーソルの位置から編み始めます",
        "离 3D 游标最近的部件从游标处起针",
        "3D 커서와 가장 가까운 파츠를 커서 위치에서 시작합니다"),
    "Auto": ("自動", "自动", "자동"),
    "Tip of each piece along its longest axis": (
        "各パーツのいちばん長い軸の先端", "每个部件最长轴方向的末端", "각 파츠의 가장 긴 축 쪽 끝에서 시작"),
    "Color": ("色", "颜色", "색상"),
    "Material": ("マテリアル", "材质", "머티리얼"),
    "Base Color of the materials (image textures are sampled by UV)": (
        "マテリアルのベースカラー（画像テクスチャは UV で色を拾います）",
        "材质的基础色（有图像纹理时按 UV 取色）",
        "머티리얼의 베이스 색상 (이미지 텍스처는 UV로 색을 가져옵니다)"),
    "Color Attribute": ("カラー属性", "颜色属性", "색상 속성"),
    "Active color attribute (vertex colors)": (
        "アクティブなカラー属性（頂点カラー）", "当前激活的颜色属性（顶点色）", "활성 색상 속성 (버텍스 색상)"),
    "Single": ("単色", "单色", "단색"),
    "One yarn color": ("毛糸 1 色", "只用一种毛线颜色", "털실 한 가지 색"),
    "Yarn Color": ("毛糸の色", "毛线颜色", "털실 색"),
    "Yarn Colors": ("毛糸の色数", "毛线色数", "털실 색 수"),
    "Reduce to this many yarn colors (0 = keep every color)": (
        "毛糸の色をこの数まで減らします（0 = 減らさない）",
        "把颜色合并成这么多种毛线色（0 = 保留所有颜色）",
        "털실 색을 이 개수로 줄입니다 (0 = 모든 색 유지)"),
    "Seed": ("シード", "随机种子", "시드"),
    # live look (geometry-node inputs)
    "Yarn Thickness": ("毛糸の太さ", "毛线粗细", "털실 굵기"),
    "Yarn radius relative to the stitch width": ("毛糸の半径（目の幅に対する比率）", "毛线半径（相对针目宽度）", "코 너비 대비 털실 반지름 비율"),
    "Stitch Puff": ("編み目のふくらみ", "针目鼓起", "코 볼륨"),
    "How far the stitch loops bulge out, relative to the row height": (
        "編み目のループがどれだけふくらむか（段の高さに対する割合）",
        "针目线圈鼓起的程度（相对行高）",
        "코가 통통하게 부풀어 오르는 정도 (단 높이 기준)"),
    "Size Jitter": ("大きさのばらつき", "大小随机", "크기 무작위"),
    "Random size variation, hand-made look": ("大きさをランダムにばらつかせ、手編みらしくします", "随机改变大小，更有手工感", "크기를 무작위로 바꿔 손뜨개 느낌을 냅니다"),
    "Angle Jitter": ("角度のばらつき", "角度随机", "각도 무작위"),
    "Random twist of each stitch": ("編み目ごとのランダムなねじれ", "每个针目随机扭转", "각 코의 무작위 비틀림"),
    "Core": ("中綿", "填充棉", "솜 채움 몸체"),
    "Render the stuffed body under the stitches": (
        "編み目の下に綿の詰まった本体をレンダリングします", "在针目下方渲染填充棉撑起的身体", "코 안쪽에 솜을 채운 몸체를 렌더링합니다"),
    "Fuzz in Viewport": ("ビューポートに毛羽を表示", "视图中显示绒毛", "뷰포트에 보풀 표시"),
    "Fuzz is heavy; off in the viewport by default": (
        "毛羽は重いため、ビューポートでは初期状態でオフです", "绒毛很耗性能，视图中默认关闭", "보풀은 무거워서 뷰포트에서는 기본으로 꺼져 있습니다"),
    "Fuzz Density": ("毛羽の密度", "绒毛密度", "보풀 밀도"),
    "Fibres per square centimetre": ("1 cm² あたりの繊維の本数", "每平方厘米的纤维数", "1cm²당 섬유 수"),
    "Fuzz Root": ("毛羽の根元", "绒毛根部", "보풀 시작 높이"),
    "Height above the body where fibres start": ("繊維が生え始める、本体からの高さ", "纤维起始处离身体的高度", "섬유가 시작되는 몸체로부터의 높이"),
    "Fuzz Tip": ("毛羽の先端", "绒毛末端", "보풀 최대 높이"),
    "Height above the body where the longest fibres end": (
        "いちばん長い繊維の先端の、本体からの高さ", "最长纤维末端离身体的高度", "가장 긴 섬유의 끝이 닿는 몸체로부터의 높이"),
    "Fuzz Thickness": ("毛羽の太さ", "绒毛粗细", "보풀 굵기"),
    "Fibre radius": ("繊維の半径", "纤维半径", "섬유 반지름"),
    "Fuzz Spread": ("毛羽の広がり", "绒毛散开", "보풀 퍼짐"),
    "Random tilt of fibres away from the normal": ("法線からのランダムな傾き", "纤维偏离法线的随机倾斜", "노멀에서 벗어나는 섬유의 무작위 기울기"),
    # reports
    "Kagibari: {} stitches": ("Kagibari：{} 目", "Kagibari：{} 针", "Kagibari: {}코"),
    "non-uniform object scale: stitches will be stretched, apply scale first": (
        "オブジェクトのスケールが不均一なため、編み目が歪みます。先にスケールを適用してください",
        "物体缩放不均匀，针目会被拉伸，请先应用缩放",
        "오브젝트 스케일이 균일하지 않아 코가 늘어나거나 찌그러집니다. 먼저 스케일을 적용하세요"),
    "no stitches: mesh too small for the stitch size?": (
        "編み目を作成できませんでした。目の幅に対してメッシュが小さすぎる可能性があります",
        "未生成针目：网格相对针目宽度可能太小",
        "코가 생성되지 않았습니다. 코 너비에 비해 메시가 너무 작을 수 있습니다"),
}



def _dict():
    out = {}
    for i, loc in enumerate(LOCALES):
        d = {}
        for msg, tr in STRINGS.items():
            d[(CTX, msg)] = tr[i]
            d[("*", msg)] = tr[i]  # tooltips are looked up in the default context
        out[loc] = d
    return out


def register():
    bpy.app.translations.register(__package__, _dict())


def unregister():
    bpy.app.translations.unregister(__package__)


def iface(msg):
    """Translate a UI string (with {} placeholders filled by the caller via .format)."""
    return bpy.app.translations.pgettext_iface(msg, CTX)


def tip(msg):
    return bpy.app.translations.pgettext_tip(msg, CTX)
