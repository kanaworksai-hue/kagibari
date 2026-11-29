<div align="center">

<img src="docs/assets/banner-ko.jpg" alt="Kagibari: 클릭 한 번으로 코바늘 인형으로. Blender용 무료 애드온" width="820">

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

<p><a href="https://github.com/kanaworksai-hue"><img src="docs/brand/kanaworks-mark.png" height="22" alt="" align="absmiddle"></a>&nbsp;<a href="https://github.com/kanaworksai-hue"><b>KanaWorks_AI 프로젝트</b></a>&nbsp;·&nbsp;<a href="#-kanaworks-애드온">시리즈 보기</a></p>

[日本語](README.md) | [English](README.en.md) | [简体中文](README.zh-CN.md) | **한국어**

[🎨 갤러리](#-갤러리) · [🚀 시작하기](#-시작하기) · [🎛️ 조정할 수 있는 항목](#️-조정할-수-있는-항목) · [❓ 자주 묻는 질문](#-자주-묻는-질문) · [⭐ 별 누르기](#-별로-응원하기)

</div>

**Kagibari**(かぎ針, 일본어로 '코바늘')는 어떤 메시든 클릭 한 번으로 **코바늘 아미구루미 인형**이나 **복슬복슬한 봉제 인형**으로 바꿔 주는 무료 Blender 애드온입니다. 모델을 선택하고 **코바늘 뜨개로 변환**을 누르면 모델 전체가 털실 코로 덮입니다. 코는 진짜 아미구루미처럼 매직링에서 시작해 한 단씩 바깥으로 떠 나갑니다. 털실 색은 모델의 텍스처에서 가져오고, 코 안쪽에는 솜을 채운 몸체가, 겉에는 부드러운 보풀이 생깁니다.

리그가 있는 캐릭터도 그대로 움직입니다. 코가 아마추어를 따라가기 때문에 코바늘 인형이 걷고 춤출 수 있습니다. 설치부터 최종 렌더링까지 AI 에이전트에게 한 문장으로 맡길 수도 있습니다.

<p align="center">
  <img src="docs/images/hero_before_after.jpg" alt="장난감 모델 다섯 개(위)와 코바늘 뜨개로 변환한 뒤(아래)" width="820">
  <br><sub>위: 원래 모델. 아래: '코바늘 뜨개로 변환'을 한 번 누른 뒤(기본 설정 그대로).</sub>
</p>

## ✨ 주요 기능

<table>
<tr>
<td align="center" width="25%"><img src="docs/assets/icon-click.png" width="72" alt=""><br><b>클릭 한 번</b><br><sub>코, 털실 색, 솜, 보풀을 한꺼번에</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-yarn.png" width="72" alt=""><br><b>코바늘 뜨개 또는 봉제 인형</b><br><sub>셀 수 있을 만큼 또렷한 코, 또는 촘촘하고 부드러운 털</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-rig.png" width="72" alt=""><br><b>리그 그대로 움직임</b><br><sub>코가 아마추어, 셰이프 키 등의 변형을 따라감</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-agent.png" width="72" alt=""><br><b>AI 에이전트에게 맡기기</b><br><sub>한 문장으로 설치, 뜨개, 미리보기까지</sub></td>
</tr>
</table>

- **진짜 뜨개와 같은 단:** 메시에서 떨어져 있는 파츠마다 시작점(매직링)이 따로 있고, 단은 표면을 따라 시작점에서 바깥으로 퍼집니다. 모든 단의 코 수는 정수이고 한 단 걸러 반 코씩 엇갈리게 놓여, 짧은뜨기로 나선형으로 떠 나간 것처럼 보입니다.
- **털실 색은 모델에서:** 머티리얼의 베이스 색상(이미지 텍스처는 UV로 색을 가져옵니다), 색상 속성, 또는 원하는 단색 중에서 고릅니다. 색은 몇 가지 털실 색(기본 8색)으로 줄어들기 때문에, 프린트 같은 텍스처도 사진이 아니라 실을 바꿔 뜬 배색으로 보입니다.
- **두 가지 외관:** **코바늘 뜨개**는 V자 코에 살짝 보풀이 있고, **봉제 인형**은 촘촘한 털이 코를 덮어 플리스나 밍키 원단 인형처럼 보입니다. 바꾼 뒤 '다시 만들기'를 누르세요.
- **애니메이션을 따라감:** 모델이 변형되어도(아마추어, 셰이프 키, 래티스 등) 코는 표면에 붙어 있습니다. 레스트 포즈 형태로 뜨기 때문에 캐릭터가 어떤 포즈든 그대로 쓸 수 있습니다.
- **외관은 실시간으로:** 털실 굵기, 코 볼륨, 크기·각도 무작위, 솜 채움, 모든 보풀 설정은 패널에서 바꾸면 바로 반영됩니다. 다시 만들 필요가 없습니다.
- **AI 생성 모델도 문제없음:** AI 3D 생성으로 만든 아주 촘촘한 메시는 코를 배치하기 전에 자동으로 가볍게 줄입니다. 지저분한 삼각형이 있어도 멈추지 않습니다.
- **원본은 그대로:** 원래 오브젝트는 남아 있습니다(렌더링에서는 숨김, 뷰포트에서는 와이어프레임). **뜨개 삭제**를 누르면 원래대로 돌아갑니다.
- **English, 日本語, 简体中文, 한국어 UI:** Blender의 언어 설정을 자동으로 따릅니다.

## 🎨 갤러리

### 코바늘 숲 디오라마

여기 보이는 모든 것이 '코바늘 뜨개로 변환'을 거쳤습니다. 동물들, 버섯 집, 나무, 모닥불, 장작, 풀밭까지.

![코바늘 숲: 털실 모닥불을 둘러싼 곰, 부엉이, 갓파, 토끼, 그리고 소나무와 버섯 집이 있는 디오라마 전체](docs/images/forest.jpg)

![모닥불에서 바깥으로, 숲 디오라마가 한 코씩 털실로 바뀌는 모습](docs/images/knit_wave.gif)

### 코바늘 뜨개 또는 봉제 인형

같은 상어를 두 가지 외관으로. 클릭 한 번으로 바꾸고 '다시 만들기'를 누르면 됩니다.

![코바늘 뜨개(코가 보임)와 봉제 인형(부드러운 털) 상어](docs/images/looks.jpg)

### 리그 그대로 움직임

아마추어로 포즈를 잡으면 코도 함께 움직입니다.

![레스트 포즈의 상어와 아마추어로 구부린 상어, 코가 따라감](docs/images/rig_follow.jpg)

## 🧭 작동 원리

```mermaid
flowchart LR
    M["내 메시<br/>(리그가 있어도 OK)"] --> W["작업용 메시<br/>레스트 포즈 · 삼각형 세분화<br/>촘촘한 메시는 줄이기"]
    W --> R["단<br/>파츠마다 매직링에서<br/>표면을 따라 잰 거리"]
    R --> S["코<br/>단마다 정수 개의 코<br/>반 코 엇갈림 · 털실 색"]
    S --> G["지오메트리 노드<br/>V자 코 · 솜 채움 몸체<br/>보풀 커브 · 변형 추종"]
    G --> D["코바늘 인형"]
```

1. **작업용 메시:** 메시를 레스트 포즈 형태로 읽고, 삼각형이 코보다 충분히 작아질 때까지 나눕니다. 아주 촘촘한 메시는 먼저 버텍스를 합쳐 가볍게 만듭니다.
2. **단:** 떨어져 있는 파츠마다 시작점에서의 거리를 표면을 따라 잽니다(근사 측지 거리). 단 높이 간격의 등거리선이 각각 한 단이 됩니다.
3. **코:** 닫힌 단을 정수 개의 코로 나누고, 한 단 걸러 반 코씩 엇갈리게 놓습니다. 코마다 모델에서 색을 가져오고 단의 방향을 기록합니다.
4. **지오메트리 노드:** **Kagibari Crochet** 노드 그룹이 코 점들을 솜 채움 몸체 위의 V자 털실 고리로 바꾸고, 변형되어도 표면에 붙어 있게 합니다. **Kagibari Fuzz**는 그 위에 보풀 커브를 자라게 합니다. 둘 다 파일 안에 들어가는 평범한 노드 그룹이라, 애드온이 없는 환경에서도 똑같이 렌더링됩니다.

## 🚀 시작하기

### AI 에이전트에게 맡기기 (추천)

컴퓨터를 조작할 수 있는 AI 에이전트(Claude Code, Codex 등)를 쓰고 있다면, 이렇게만 보내면 됩니다.

> https://github.com/kanaworksai-hue/kagibari 의 AGENTS.md를 따라 Kagibari를 설치하고, Blender에서 내 캐릭터를 코바늘 아미구루미 인형으로 만들어 줘.

그다음에는 미리보기를 보면서 평소 말투로 다듬어 가면 됩니다.

- "봉제 인형 느낌으로 바꿔 줘."
- "털실을 더 굵게."
- "털실 색은 네 가지만."
- "전부 크림색 털실로."
- "머리 꼭대기부터 떠 줘."

### 직접 설치하기

**필요한 것:** Blender 5.0 이상(Blender 5.0에서 동작 확인). 최종 렌더링은 Cycles를 추천합니다.

1. [Releases](https://github.com/kanaworksai-hue/kagibari/releases/latest)에서 `kagibari-x.y.z.zip`을 다운로드합니다(압축은 풀지 마세요)
2. Blender → 편집(Edit) → 환경 설정(Preferences) → 확장 기능 받기(Get Extensions) → 오른쪽 위의 ⌄ → **디스크에서 설치…(Install from Disk…)** → zip 파일 선택

![디스크에서 설치 (Install from Disk)](docs/images/install.jpg)

### 사용법

1. 3D 뷰에서 **N** → **Kagibari** 탭
2. 메시를 선택하고 **코바늘 뜨개로 변환**. 촘촘한 모델은 시간이 조금 걸리며, 끝나면 코 수가 표시됩니다
3. **코바늘 뜨개** 또는 **봉제 인형**을 고르고 **외관 (실시간)** 패널에서 털실을 조정
4. **코 너비**, **시작점**, 색을 바꿨다면 **다시 만들기**. **뜨개 삭제**를 누르면 원래대로 돌아갑니다
5. Cycles로 렌더링(**F12**)

<p align="center">
  <img src="docs/images/panel.jpg" alt="Blender의 Kagibari 패널 (English, 日本語, 简体中文, 한국어)" width="820">
</p>

### 잘 나오게 하는 요령

Kagibari는 모델의 형태와 색을 한 코씩 그대로 옮겨 뜹니다. 그래서 어떤 설정보다도 원래 모델이 결과를 좌우합니다.

- **단순하고 둥근 모델이 가장 예쁩니다:** 크고 둥근 머리, 통통한 몸, 짧은 팔다리, 벙어리장갑 같은 손, 그러데이션 없는 3~4가지 색, 구슬 눈. 진짜 아미구루미의 디자인 그대로입니다. 손가락, 가는 가시, 코보다 작은 그림 같은 디테일은 구겨지거나 뭉개집니다.
- **눈은 크게:** 눈의 너비는 적어도 서너 코는 되는 게 좋습니다. 눈을 별도 오브젝트(구슬이나 단추)로 만들어 두면 또렷하게 나옵니다.
- **스케일 적용:** 오브젝트가 늘어나 있으면 코도 늘어납니다(Ctrl+A → 스케일).
- **실제 크기로 생각하기:** 기본 코 너비는 1.2 cm로, 높이 30 cm 정도의 장난감에 맞춰져 있습니다. 큰 모델이라면 '코 너비'를 키우거나(코가 적고 굵어짐) 모델을 줄이세요.

<details>
<summary><b>AI로 아미구루미에 어울리는 모델 만들기</b></summary>

이미지 생성 AI로 디자인 그림을 만들고, 원하는 이미지→3D 생성 서비스로 3D 모델로 바꾼 다음, 기본 설정 그대로 '코바늘 뜨개로 변환'을 누르세요. 잘 되는 프롬프트 예시(영어 그대로 쓰면 됩니다):

```
3D render of a cute chibi <character> toy figure designed to be made as a crocheted amigurumi doll:
big round head, chunky round body, short stubby legs, mitten hands (no fingers), <one or two simple features>.
Only 3-4 flat solid colors: <list>. Eyes are two glossy round black beads, tiny nose.
No gradients, no painted shading, no small details, no patterns, no text. Smooth matte vinyl toy surface.
Full body, front view turned slightly (3/4), centered, plain pure white background, soft even studio light.
```

생성된 모델에 받침대나 작은 보조용 구가 붙어 있으면 '코바늘 뜨개로 변환' 전에 삭제하세요.
</details>

## 🎛️ 조정할 수 있는 항목

<details>
<summary><b>Kagibari 코바늘 뜨개 패널</b></summary>

| 설정 | 하는 일 |
|---|---|
| 코바늘 뜨개로 변환 / 다시 만들기 | 활성 메시를 코로 덮습니다(아래 설정을 바꾼 뒤에는 다시 한 번) |
| 코바늘 뜨개 / 봉제 인형 | 외관: 살짝 보풀이 있는 코, 또는 코를 덮는 촘촘한 털 |
| 코 너비 / 단 높이 | 코 하나의 크기와 단 사이 간격(월드 단위) |
| 시작점: 축 / 3D 커서 | 첫 단(매직링)의 위치: 각 파츠의 축 방향 끝(자동 = 가장 긴 축), 또는 3D 커서와 가장 가까운 파츠를 커서 위치에서 시작 |
| 색상: 머티리얼 / 색상 속성 / 단색 | 털실 색을 어디서 가져올지. 단색은 '털실 색'을 사용 |
| 털실 색 수 | 털실 색을 이 개수로 줄임(0 = 모든 색 유지) |
| 시드 | 코의 비틀림과 색 묶음의 무작위 패턴을 다른 것으로 |
| 뜨개 삭제 | 뜨개를 지우고 원래 오브젝트를 다시 표시 |

</details>

<details>
<summary><b>외관 (실시간)</b></summary>

| 설정 | 하는 일 |
|---|---|
| 털실 굵기 | 코 너비 대비 털실 반지름 |
| 코 볼륨 | 코가 통통하게 부풀어 오르는 정도 |
| 크기 무작위 / 각도 무작위 | 코마다 무작위 크기와 비틀림, 손뜨개 느낌 |
| 솜 채움 몸체 | 코 안쪽의 솜을 채운 몸체(틈을 메움) |
| 렌더링에서 보풀 끄기 / 뷰포트에 보풀 표시 | 렌더링 시 보풀을 숨기거나, 뷰포트에서 보풀을 보여 줍니다(무거워서 기본은 꺼짐) |
| 보풀 밀도 / 시작 높이 / 최대 높이 | 섬유 수(스케일을 적용하기 전 오브젝트 표면 1cm²당), 섬유가 시작되는 높이와 가장 긴 섬유의 끝 높이 |
| 보풀 굵기 / 퍼짐 | 섬유 반지름과 표면에서 기울어지는 정도 |

같은 값이 `_Crochet`과 `_Fuzz` 오브젝트에 있는 **Kagibari** 모디파이어의 입력이기도 해서 애니메이션도 가능합니다. '코바늘 뜨개로 변환'이나 '다시 만들기'를 누르면 보풀 값은 선택한 외관의 기본값으로 돌아갑니다.
</details>

## ❓ 자주 묻는 질문

<details>
<summary><b>Cycles와 EEVEE 중 어느 쪽으로 쓰나요?</b></summary>

둘 다 렌더링됩니다. 털실 색과 부드러운 보풀이 제대로 나오는 건 Cycles이니 최종 이미지는 Cycles를 추천합니다. EEVEE에서는 코 색이 조금 연하게 보입니다.
</details>

<details>
<summary><b>리그가 있는 캐릭터에도 쓸 수 있나요?</b></summary>

네. '코바늘 뜨개로 변환'은 메시를 레스트 포즈 형태로 읽고, 그 뒤로는 코가 아마추어, 셰이프 키, 다른 변형 모디파이어를 따라갑니다. 평소처럼 애니메이션을 넣으면 됩니다.
</details>

<details>
<summary><b>눈이 색 덩어리가 되어 버렸어요.</b></summary>

눈 너비가 두세 코밖에 안 되기 때문입니다. '코 너비'를 줄이거나, 모델의 눈을 키우거나, 눈을 별도 오브젝트로 만드세요. [잘 나오게 하는 요령](#잘-나오게-하는-요령)도 참고하세요.
</details>

<details>
<summary><b>코가 늘어나 보여요.</b></summary>

오브젝트 스케일이 균일하지 않습니다(패널에도 경고가 나옵니다). Ctrl+A → 스케일로 적용한 뒤 '다시 만들기'를 누르세요.
</details>

<details>
<summary><b>무겁지 않나요?</b></summary>

코는 하나하나 인스턴스이고, 보풀은 뷰포트에서 기본으로 꺼져 있습니다. 많은 오브젝트를 뜬 큰 장면에서는 코와 보풀이 많아지므로 '보풀 밀도'를 낮추거나, 카메라에서 먼 오브젝트는 '렌더링에서 보풀 끄기'를 켜세요. 면이 수백만 개인 메시는 먼저 면 수를 줄이는 과정이 있어서 '코바늘 뜨개로 변환'에 시간이 더 걸립니다.
</details>

<details>
<summary><b>가져온 모델에 작은 털실 공이 하나 더 생겼어요.</b></summary>

AI 3D 생성 서비스 중에는 파일에 작은 보조용 구를 넣는 곳이 있습니다. '코바늘 뜨개로 변환' 전에 삭제하세요(에이전트용 스크립트는 머티리얼이 없는 작은 메시를 자동으로 지웁니다).
</details>

<details>
<summary><b>만든 이미지와 영상을 상업적으로 써도 되나요?</b></summary>

네. Kagibari로 만든 렌더링 이미지와 영상은 여러분의 작품이며 상업적 이용을 포함해 자유롭게 쓸 수 있습니다. GPL은 애드온의 코드에 적용되며, 애드온으로 만든 결과물에는 적용되지 않습니다. 크레딧은 필요 없지만 `Made with Kagibari by @KanaWorks_AI`를 적어 주시면 큰 힘이 됩니다.
</details>

## 📝 크레딧

Kagibari는 상업적 이용을 포함해 무료입니다.

**애드온을 재배포, 수정 또는 번들링할 때는**(포크, 수정판, 이식판, 애드온을 포함한 팩이나 제품 등 유료·무료 불문) 애드온 설명과 문서에 다음 한 줄을 그대로 남기는 것이 **필수**입니다(GPLv3 제7조 (b)에 따른 추가 조항, [NOTICE.md](NOTICE.md) 참고).

```
Kagibari by KanaWorks_AI (@KanaWorks_AI) — https://github.com/kanaworksai-hue/kagibari
```

**직접 만든 이미지와 영상**에는 크레딧이 필요 없습니다. 넣고 싶으시다면 게시물이나 설명란에 이 한 줄을 적어 주세요. 정말 기쁘겠습니다.

```
Made with Kagibari by @KanaWorks_AI
```

## ⭐ 별로 응원하기

Kagibari가 마음에 드셨다면 [저장소 페이지](https://github.com/kanaworksai-hue/kagibari) 오른쪽 위의 **⭐ Star**를 눌러 주세요. 큰 힘이 됩니다. 무료이고 1초면 끝납니다.

- **더 많은 사람에게 닿습니다:** 별이 많을수록 GitHub에서 찾기 쉬워집니다.
- **업데이트가 계속됩니다:** 새 외관과 뜨개 방식을 만드는 큰 원동력이 됩니다.

버그 제보와 기능 아이디어는 [Issues](https://github.com/kanaworksai-hue/kagibari/issues)에 남겨 주시고, 직접 뜬 렌더링은 X에서 [@KanaWorks_AI](https://x.com/KanaWorks_AI)를 태그해 올려 주세요. 모두 환영합니다.

## 🧩 KanaWorks 애드온

같은 제작자가 만든 무료 오픈소스 Blender 애드온입니다. 모두 AI 에이전트에게 한 문장으로 부탁하면 됩니다.

<table>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kagibari"><img src="docs/social_preview.png" width="300" alt="Kagibari"></a><br><b>Kagibari</b> (이 페이지)<br><sub>어떤 메시든 코바늘 아미구루미나 봉제 인형으로, 리그가 있어도 그대로</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/harappa"><img src="https://raw.githubusercontent.com/kanaworksai-hue/harappa/main/docs/social_preview.png" width="300" alt="Harappa"></a><br><b><a href="https://github.com/kanaworksai-hue/harappa">Harappa</a></b><br><sub>애니 배경풍 초원, 나무, 하늘에 연못, 폭포, 날씨까지 클릭 한 번으로</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/senga-sketch"><img src="https://raw.githubusercontent.com/kanaworksai-hue/senga-sketch/main/docs/social_preview.png" width="300" alt="Senga Sketch"></a><br><b><a href="https://github.com/kanaworksai-hue/senga-sketch">Senga Sketch</a></b><br><sub>3D를 펜화 선화로: 해칭, 연필, 판화, 스크린톤</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/painterly-25d"><img src="https://raw.githubusercontent.com/kanaworksai-hue/painterly-25d/main/docs/social_preview.png" width="300" alt="Painterly 2.5D"></a><br><b><a href="https://github.com/kanaworksai-hue/painterly-25d">Painterly 2.5D</a></b><br><sub>3D를 손으로 칠한 그림으로: 유화, 수채화, 크레용, 애니 셀</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kirapaint"><img src="https://raw.githubusercontent.com/kanaworksai-hue/kirapaint/main/docs/social_preview.png" width="300" alt="KiraPaint"></a><br><b><a href="https://github.com/kanaworksai-hue/kirapaint">KiraPaint</a></b><br><sub>3D를 반짝이는 회화풍 2.5D로: 다이아몬드 가루 같은 광택과 별빛</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/mochitoon"><img src="https://raw.githubusercontent.com/kanaworksai-hue/mochitoon/main/docs/social_preview.png" width="300" alt="MochiToon"></a><br><b><a href="https://github.com/kanaworksai-hue/mochitoon">MochiToon</a></b><br><sub>3D를 귀여운 코믹풍으로: 컬러 그림자, 하트와 별 하프톤</sub></td>
</tr>
</table>

## 🛠️ 개발

```bash
# 헤드리스 테스트
blender -b --factory-startup --python-exit-code 1 -P tests/run_tests.py

# 리그가 있는 데모 상어를 뜨고 렌더링(shark_demo.blend도 저장)
blender -b --factory-startup --python-exit-code 1 -P examples/demo_shark.py -- out/ 64

# 설치용 zip을 dist/에 빌드
BLENDER=blender ./build.sh
```

```
kagibari/
  __init__.py      설정, 오퍼레이터, 패널
  core.py          코바늘 뜨개로 변환 / 다시 만들기 / 삭제, 두 가지 외관, 촘촘한 메시 줄이기
  rounds.py        작업용 메시, 측지 거리, 단과 코(numpy)
  colors.py        머티리얼·텍스처·색상 속성에서 털실 색 가져오기, k-means 감색
  nodes.py         Kagibari Crochet와 Kagibari Fuzz 노드 그룹
  translations.py  UI 번역(日本語, 简体中文, 한국어)
agent/kagibari_agent.py  AI 에이전트용 명령줄
examples/demo_shark.py   리그가 있는 데모 모델
```

## 📄 라이선스 및 크레딧

- **이 애드온:** Copyright © 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC). [GPL-3.0-or-later](LICENSE)로 공개되며, 재배포 시 출처 표기에 관한 추가 조항이 있습니다([NOTICE.md](NOTICE.md)).
- **브랜드:** KanaWorks_AI라는 이름, 로고, 캐릭터 Kana는 東京AI映像合同会社의 소유이며 GPL의 적용 대상이 **아닙니다**. [docs/brand](docs/brand/README.md)를 참고하세요.
- 이미지에 나오는 캐릭터와 소품은 이 프로젝트를 위해 이미지 생성 AI로 디자인하고, 이미지→3D 생성 서비스로 3D 모델로 만든 뒤 Kagibari로 뜬 것입니다.
- **Blender**는 Blender Foundation의 상표입니다. 이 프로젝트는 독립 프로젝트이며 Blender Foundation과 제휴하거나 보증을 받은 것이 아닙니다.

<br>

<div align="center">

<a href="https://x.com/KanaWorks_AI"><img src="docs/brand/kana-wave.png" width="150" alt="손을 흔드는 KanaWorks_AI의 마스코트 Kana"></a>

<p><b>Made with ♥ by <a href="https://x.com/KanaWorks_AI">KanaWorks_AI</a></b></p>

<p><sub>Kagibari가 도움이 되셨다면 ⭐ 하나가 다음 업데이트의 힘이 됩니다. 다른 프로젝트: <a href="https://github.com/kanaworksai-hue">github.com/kanaworksai-hue</a></sub></p>

</div>
