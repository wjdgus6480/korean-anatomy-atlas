# 한국어 해부학 자료 모음 (Korean Anatomy Atlas)

뼈, 근육, 신경, 장기 등 686개 구조의 설명과 3D 모델, 투명 배경 그림을 무료로 제공합니다. 이름은 `영어_신용어(구용어)` 순서로 함께 적었습니다.

**[웹에서 3D 지도 열기](https://wjdgus6480.github.io/korean-anatomy-atlas/)** · **[자료 내려받기](https://github.com/wjdgus6480/korean-anatomy-atlas/releases/latest)** · [English](#english)

![전신 해부학 지도 화면](images/atlas.png)

> [!WARNING]
> **교육용 초안입니다. 진단, 치료, 수술 계획에 쓰지 마세요.** 일부만 책과 대조했고, 전문가 검수는 받지 않았습니다. 수업이나 교재에 쓰기 전에 내용을 확인해 주세요.

## 들어 있는 자료

| 분류 | 구조 | 그중 모식도 | 그중 글만 | 내려받기 |
|---|---:|---:|---:|---|
| 뼈 | 119 | 0 | 0 | [383 MB](https://github.com/wjdgus6480/korean-anatomy-atlas/releases/latest/download/anatomy-01-bones.zip) |
| 근육 | 227 | 1 | 20 | [529 MB](https://github.com/wjdgus6480/korean-anatomy-atlas/releases/latest/download/anatomy-02-muscles.zip) |
| 신경 | 99 | 80 | 9 | [117 MB](https://github.com/wjdgus6480/korean-anatomy-atlas/releases/latest/download/anatomy-03-nerves.zip) |
| 뇌와 척수 | 35 | 1 | 3 | [77 MB](https://github.com/wjdgus6480/korean-anatomy-atlas/releases/latest/download/anatomy-04-brain.zip) |
| 심장과 혈관 | 61 | 0 | 6 | [98 MB](https://github.com/wjdgus6480/korean-anatomy-atlas/releases/latest/download/anatomy-05-heart-vessels.zip) |
| 내장기관 | 54 | 7 | 9 | [82 MB](https://github.com/wjdgus6480/korean-anatomy-atlas/releases/latest/download/anatomy-06-organs.zip) |
| 감각기관 | 16 | 8 | 0 | [35 MB](https://github.com/wjdgus6480/korean-anatomy-atlas/releases/latest/download/anatomy-07-senses.zip) |
| 연골과 인대 | 56 | 24 | 11 | [76 MB](https://github.com/wjdgus6480/korean-anatomy-atlas/releases/latest/download/anatomy-08-cartilage-ligaments.zip) |
| 치아 | 19 | 2 | 0 | [42 MB](https://github.com/wjdgus6480/korean-anatomy-atlas/releases/latest/download/anatomy-09-teeth.zip) |
| **합계** | **686** | **123** | **58** | |

구조마다 다음 자료가 있습니다. "글만"인 58개는 그림과 3D 모델 없이 이름과 설명만 있습니다.

- **3D 모델:** GLB 파일. Blender, Unity, Three.js 등에서 열 수 있습니다.
- **2D 그림:** 여러 방향에서 본 투명 배경 PNG
- **이름:** 영어, 신용어, 구용어
- **설명:** 뼈는 관절하는 뼈와 표지점, 근육은 기시·정지·작용·지배신경, 신경은 신경뿌리·지배 근육·감각영역, 장기와 인대 등은 하는 일

**모식도**는 원본 3D 모델에 없어서 뼈와 주변 구조의 위치에 맞춰 직접 그린 것입니다. 실제로 재거나 스캔한 모양이 아니며, 파일 이름에 `_schematic`이 붙어 있습니다.

![앞십자인대를 고른 화면](images/ligament.png)

## 쓰는 방법

### 웹에서 보기
[3D 지도](https://wjdgus6480.github.io/korean-anatomy-atlas/)에서 층을 켜고 끄거나, 구조 하나를 골라 볼 수 있습니다. 최신 Chrome이나 Edge를 권합니다.

### 인터넷 없이 보기
1. [anatomy-atlas-offline.zip](https://github.com/wjdgus6480/korean-anatomy-atlas/releases/latest/download/anatomy-atlas-offline.zip)을 받아 압축을 풉니다.
2. `해부학지도.html`을 더블클릭합니다.
3. 2D 그림도 보려면 필요한 분류의 압축 파일을 **같은 폴더**에 풉니다.

Windows에서는 파일 이름이 길어 오류가 날 수 있으니 `C:\anatomy`처럼 짧은 경로에 풀어 주세요.

### 프로그램에서 쓰기
[`data`](data) 폴더의 JSON과 CSV에 이름, 설명, 파일 위치가 있습니다. JSON에 적힌 그림과 3D 파일의 위치는 압축을 푼 폴더를 기준으로 합니다.

```python
import json
muscles = json.load(open("data/02_muscles.json", encoding="utf-8"))
m = next(x for x in muscles if x["id"] == "sternocleidomastoid")
print(m["name"]["display"])     # Sternocleidomastoid_목빗근(흉쇄유돌근)
print(m["origin"][0]["ko"])     # 복장뼈자루, 빗장뼈 안쪽 1/3
print(m["model_3d"]["glb"])     # 02_근육/3D/…
```

## 알려진 한계

- 원본은 성인 남성 한 명의 모델입니다. 여성 생식기관은 모식도이며, 방광·곧창자와 일부 겹칩니다.
- 정맥과 목동맥은 원본에 없는 부분이 있습니다.
- 용어 921개 중 249개는 Wikidata의 한국어 이름과 일치합니다. 나머지 672개는 학회 용어집 확인이 필요합니다([용어표](data/terms.csv)).
- 686개 중 308개를 Gray's Anatomy 20판(1918)이나 OpenStax Anatomy and Physiology 2e와 대조했습니다. 대조한 책은 항목마다 `checked_against`에 적었으며, 모든 칸을 확인했다는 뜻은 아닙니다. 고친 내용과 남은 문제는 [점검 보고서](REVIEW.md)에 있습니다.
- 장기, 혈관, 뇌, 인대, 치아의 설명은 책과 대조하지 못했습니다. 이 설명과 모든 모식도는 AI 도구의 도움을 받아 일반 해부학 지식으로 만든 초안입니다.

잘못된 내용을 찾으시면 [Issues](https://github.com/wjdgus6480/korean-anatomy-atlas/issues)에 구조 이름과 근거 자료를 함께 남겨 주세요.

## 라이선스와 출처 표시

출처를 밝히면 상업적 이용을 포함해 자유롭게 쓰고, 고치고, 다시 나눌 수 있습니다.

| 대상 | 라이선스 |
|---|---|
| 3D 모델, 그림, 설명, 데이터 | [CC BY 4.0](LICENSE) |
| `tools`의 코드와 웹 지도의 프로그램 코드 | [MIT](LICENSE-CODE) |

자료를 쓸 때는 아래 문구를 함께 적어 주세요. 고쳐서 쓴 경우에는 고쳤다는 사실도 적어야 합니다.

```text
BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International
한국어 해부학 자료 모음 (https://github.com/wjdgus6480/korean-anatomy-atlas), CC BY 4.0
```

원본과 바꾼 내용은 [ATTRIBUTION.md](ATTRIBUTION.md)에 있습니다.

## English

Free 3D models (GLB) and transparent PNG renders of anatomical structures (686 entries, 58 of them text only), with English, current Korean and older Korean terms. Bones include articulations and landmarks; muscles include origin, insertion, action and nerve supply.

- [Open the 3D atlas](https://wjdgus6480.github.io/korean-anatomy-atlas/) (interface in Korean) or [download the files](https://github.com/wjdgus6480/korean-anatomy-atlas/releases/latest).
- Most geometry is adapted from BodyParts3D 4.0 and 3.0. 123 structures are hand-made schematics, not scans, and have `_schematic` in their file names.
- **This is an educational draft.** 308 entries were compared, in part, with Gray's Anatomy (1918) or OpenStax Anatomy and Physiology 2e. Nothing has been reviewed by experts. Do not use it for diagnosis or treatment.
- Models, images and data are licensed under [CC BY 4.0](LICENSE). Code is under [MIT](LICENSE-CODE). Please keep the attribution above and see [ATTRIBUTION.md](ATTRIBUTION.md).
