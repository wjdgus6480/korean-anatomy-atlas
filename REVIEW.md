# 해부학 자료 점검·보강 보고서

작성 2026-12-25 · 대상 01_뼈 ~ 09_치아, 해부학지도.html

> 2026-12-26 고침: 물리치료사인 제작자의 검수를 반영했습니다. 책과 맞춰 본 항목은 308개에서 305개로 바로잡았습니다. 신경 3개는 영어 위키백과와만 맞춰 본 항목이었습니다.

## 결론

해부학 책 두 권과 맞춰 본 결과, 기존 근육의 기시와 정지는 대체로 맞았습니다. 부족했던 것은 뼈 설명, 신경의 감각영역, 그리고 목 안쪽 근육·얕은 신경·주요 혈관 같은 빠진 항목이었습니다. 이를 채웠고, 근육 20개와 인대 2개, 신경 1개의 내용을 고쳤습니다.

뇌·혈관·내장·감각기관·인대·치아의 설명은 책과 문장 단위로 맞춰 보지 못했습니다.

| 자료 | 보강 전 | 보강 후 | 새 항목 중 글만 있는 것 | 책과 맞춰 본 항목 |
|---|---|---|---|---|
| 01_뼈 | 119 | 119 | 0 | 53 |
| 02_근육 | 179 | 227 | 20 | 221 |
| 03_신경 | 68 | 99 | 9 | 31 |
| 04_뇌와척수 | 26 | 35 | 3 | 0 |
| 05_심장과혈관 | 42 | 61 | 6 | 0 |
| 06_내장기관 | 40 | 54 | 9 | 0 |
| 07_감각기관 | 16 | 16 | 0 | 0 |
| 08_연골과인대 | 36 | 56 | 11 | 0 |
| 09_치아 | 19 | 19 | 0 | 0 |
| 합계 | 545 | 686 | 58 | 305 |

## 맞춰 본 책

- **Gray's Anatomy 20판(1918)**: 저작권이 끝난 책으로 archive.org 스캔본을 읽었습니다. 100년 전 책이라 옛 이름을 쓰고, 신경뿌리는 지금과 다른 곳이 있어 그대로 옮기지 않았습니다.
- **OpenStax Anatomy and Physiology 2e**: 무료 공개 교과서의 근육 장(11장), 뼈 장(8장), 말초신경 절(13.4)을 읽었습니다. 사실만 확인하고 문장이나 표는 옮기지 않았습니다.
- **보지 못한 책**: 최신판 Gray's, Netter, Moore 같은 유료 교재와 대한해부학회 용어집은 내용을 볼 수 없어 맞춰 보지 못했습니다.

각 항목의 `checked_against`(CSV의 "대조한 자료")에 맞춰 본 책을 적었습니다. 비어 있으면 아직 맞춰 보지 못한 항목입니다. 근육에 적힌 OpenStax 표시는 그 책의 근육 표에 이름이 나온다는 뜻이며, 모든 칸이 그 책에서 확인됐다는 뜻은 아닙니다. 뼈의 표시는 "관절하는 뼈"에만 해당합니다.

## 찾은 문제와 처리

| 문제 | 처리 |
|---|---|
| 뼈 119개 중 116개에 표지점이 없고, 모든 뼈에 설명과 관절 정보가 없음 | 119개 모두에 설명, 관절하는 뼈, 표지점(모두 464개)을 넣음 |
| 신경 68개 중 57개에 감각영역이나 그 밖의 지배 영역이 비어 있음 | 주요 신경 27개를 채움. 근육만 지배하는 작은 가지는 지배 근육으로 표시 |
| 인두·물렁입천장·후두 근육, 등의 깊은 작은 근육, 샅 근육이 없음 | 근육 48개 추가(그림과 3D 28개, 글만 20개) |
| 삼차신경 줄기와 위·아래턱신경, 혀인두신경, 후두신경, 목과 팔다리의 피부신경이 없음 | 신경 31개 추가(원본 모델 6개, 모식 경로 16개, 글만 9개) |
| 온목동맥, 척추동맥, 속목정맥, 소뇌천막, 고환, 발꿈치힘줄 등이 따로 없음 | 구조 62개 추가(그림과 3D 33개, 글만 29개) |
| 일부 근육의 기시·정지·작용이 책보다 모자라거나 틀림 | 아래 "고친 내용" 참고 |
| 지도에서 뼈를 눌러도 이름밖에 안 나옴 | 설명, 관절하는 뼈, 표지점이 나오게 함. 그림이 없는 항목은 목록에 "글만"으로 표시 |

## 고친 내용

| 항목 | 칸 | 까닭 |
|---|---|---|
| Flexor digitorum profundus_깊은손가락굽힘근(심지굴근) | 작용 | OpenStax와 Gray: 손가락 전체를 굽히는데 몸쪽손가락뼈사이관절이 빠져 있었음 |
| Palmar interossei_바닥쪽뼈사이근(장측골간근) | 작용 | OpenStax: 손가락뼈사이관절 폄이 빠져 있었음(폄근널힘줄에 정지) |
| Dorsal interossei (hand)_등쪽뼈사이근(배측골간근) | 작용 | OpenStax: 손가락뼈사이관절 폄이 빠져 있었음(폄근널힘줄에 정지) |
| Plantar interossei_바닥쪽뼈사이근(척측골간근) | 작용 | OpenStax: 발가락뼈사이관절 폄이 빠져 있었음 |
| Dorsal interossei (foot)_발등쪽뼈사이근(족배측골간근) | 작용 | OpenStax: 발가락뼈사이관절 폄이 빠져 있었음 |
| Adductor hallucis_엄지발가락모음근(족무지내전근) | 작용 | OpenStax: 엄지발가락 굽힘을 함께 적음 |
| Semispinalis capitis_머리반가시근(두반극근) | 작용 | OpenStax: 한쪽만 쓰면 가쪽굽힘 |
| Semispinalis capitis_머리반가시근(두반극근) | 비고 | 돌림 방향이 교재마다 달라 비고로 남김 |
| Tensor fasciae latae_넙다리근막긴장근(대퇴근막장근) | 작용 | OpenStax: 엉덩정강띠를 당겨 무릎을 안정시킴 |
| Psoas major_큰허리근(대요근) | 기시 | Gray: 가로돌기 기시는 허리뼈에만 있는데 T12까지 포함되어 있었음 |
| Medial pterygoid_안쪽날개근(내측익돌근) | 기시 | Gray: 입천장뼈 기시가 빠져 있었음 |
| Flexor carpi radialis_노쪽손목굽힘근(요측수근굴근) | 정지 | Gray: 셋째손허리뼈로도 힘줄 가닥을 보냄 |
| Flexor carpi radialis_노쪽손목굽힘근(요측수근굴근) | 비고 | 정지를 고치며 비고도 맞춤 |
| Tibialis anterior_앞정강근(전경골근) | 기시 | Gray와 OpenStax: 뼈사이막 기시가 빠져 있었음 |
| Extensor digitorum longus_긴발가락폄근(장족지신근) | 기시 | Gray와 OpenStax: 뼈사이막 기시가 빠져 있었음 |
| Flexor hallucis longus_긴엄지발가락굽힘근(장족무지굴근) | 기시 | Gray와 OpenStax: 뼈사이막 기시가 빠져 있었음 |
| Soleus_가자미근(넙치근) | 기시 | Gray: 종아리뼈몸통과 정강뼈 안쪽모서리 기시가 빠져 있었음 |
| Adductor hallucis_엄지발가락모음근(족무지내전근) | 기시 | Gray와 OpenStax: 두 갈래를 나누고 힘줄집 기시를 더함 |
| Popliteus_오금근(슬와근) | 기시 | OpenStax: 가쪽반달 기시가 빠져 있었음 |
| Popliteus_오금근(슬와근) | 비고 | 무릎 잠김 풀기 설명이 없었음 |
| Fibularis brevis_짧은종아리근(단비골근) | 기시 | Gray: 범위를 분명히 적음 |
| Flexor pollicis longus_긴엄지굽힘근(장무지굴근) | 비고 | 신경뿌리가 교재마다 다름 |
| Pronator quadratus_네모엎침근(방형회내근) | 비고 | 신경뿌리가 교재마다 다름 |
| Flexor hallucis brevis_짧은엄지발가락굽힘근(단족무지굴근) | 비고 | 신경뿌리가 교재마다 다름 |
| Medial collateral ligament of knee_무릎 안쪽곁인대(슬관절 내측측부인대) | 하는 일 | 힘의 방향 설명이 뒤섞여 있어 고침 |
| Lateral collateral ligament of knee_무릎 가쪽곁인대(슬관절 외측측부인대) | 하는 일 | 힘의 방향 설명이 뒤섞여 있어 고침 |
| Dorsal scapular nerve_등쪽어깨신경(견갑배신경) | 신경뿌리 | 마름근의 신경뿌리(C4–C5)와 달라 C5를 C4–C5로 맞춤 |

고치기 전과 후의 전체 글은 [changes.json](tools/보강_20261225/changes.json)에 있습니다. 이 밖에 엄지 마디뼈, 목뿔뼈몸통 등 같은 곳을 다르게 적은 한글 이름을 하나로 맞췄습니다.

## 점검을 되풀이하며 다시 잡은 문제

| 차례 | 찾은 것 | 처리 |
|---|---|---|
| 1 | 새 그림 23개에서 힘줄 색이 잘못 나오거나 함께 보여 주는 뼈가 부족함 | 다시 그림 |
| 1 | 발바닥동맥활, 갑상목동맥, 갈비목동맥은 원본이 짧은 토막이거나 꺾인 선임 | 넣지 않음 |
| 2 | 제9등뼈와 열째갈비뼈의 관절이 서로 맞지 않음 | Gray에 맞춰 고침 |
| 2 | 책에서 해당 문단을 찾지 못한 근육에도 "대조함"이 붙음 | 궁둥해면체근, 바깥요도조임근, 깊은샅가로근, 짧은손바닥근 등에서 Gray 표시를 뺌 |
| 3 | 용어를 맞추면서 엄지 마디뼈의 그림 경로 10개가 깨짐 | 원래 이름으로 되돌리고 다시 검사 |

마지막 검사에서는 없는 그림·3D 파일 0개, 지도의 그림 링크 2,190개 중 깨진 것 0개, 겹친 id 0개, 근육과 신경의 연결 오류 0개였습니다. 지도에서 3D가 있는 항목은 하나씩 골라 모두 화면에 나타나는지, 글만 있는 58개는 안내가 뜨는지 확인했습니다.

## 책마다 다른 내용

- **머리반가시근**: 한쪽만 쓸 때 머리가 도는 방향을 같은쪽으로 적은 책도, 반대쪽으로 적은 책도 있습니다. 한쪽으로 정하지 않고 비고에 적었습니다.
- **신경뿌리**: 긴엄지굽힘근, 네모엎침근, 짧은엄지발가락굽힘근은 책마다 달라 비고에 적었습니다.
- **돌림근**: Gray는 등뼈에만 있다고 적습니다. 원본 모델에는 목과 허리에도 있어 함께 넣고 비고를 달았습니다.
- **OpenStax의 오류로 보이는 곳**: 표의 그림 설명에 작은볼기근이 "모음", 발의 바닥쪽뼈사이근이 "벌림"으로 되어 있습니다. 일반적인 설명과 반대라 따르지 않았습니다.

## 남은 한계

1. **뇌·혈관·내장·감각기관·인대·치아**: 이름과 하는 일은 일반적인 해부학 지식으로 썼고, 책과 문장 단위로 맞춰 보지 않았습니다.
2. **뼈 표지점**: 두 책과 이름이 그대로 일치하지 않는 것이 있습니다. 옛 이름 차이가 많지만 하나하나 확인하지는 못했습니다.
3. **한글 용어**: 921개 중 249개만 Wikidata 한국어 이름과 일치했고, 672개는 대한해부학회 용어집으로 확인해야 합니다.
4. **모식 신경**: 새 신경 16개는 뼈와 근육 위치를 기준으로 그린 경로입니다. 실제 굵기나 가지 위치와 다를 수 있습니다.
5. **원본이 불완전한 구조**: 소뇌천막은 원본이 오른쪽뿐이라 지도에서 왼쪽을 거울상으로 채웠습니다. 온목동맥, 속목정맥, 속엉덩동맥은 일부 구간만 있습니다.

## 추가한 항목

### 02_근육 (48개)

**그림과 3D 28개**

- Superior pharyngeal constrictor_위인두수축근(상인두수축근)
- Middle pharyngeal constrictor_중간인두수축근(중인두수축근)
- Inferior pharyngeal constrictor_아래인두수축근(하인두수축근)
- Stylopharyngeus_붓인두근(경돌인두근)
- Salpingopharyngeus_귀관인두근(이관인두근)
- Palatopharyngeus_입천장인두근(구개인두근)
- Levator veli palatini_입천장올림근(구개거근)
- Tensor veli palatini_입천장긴장근(구개장근)
- Cricothyroid_반지방패근(윤상갑상근)
- Posterior cricoarytenoid_뒤반지모뿔근(후윤상피열근)
- Lateral cricoarytenoid_가쪽반지모뿔근(외측윤상피열근)
- Transverse arytenoid_가로모뿔근(횡피열근)
- Oblique arytenoid_빗모뿔근(사피열근)
- Aryepiglotticus_모뿔후두덮개근(피열후두개근)
- Thyroarytenoid_방패모뿔근(갑상피열근)
- Vocalis_성대근
- Rotatores cervicis_목돌림근(경회선근)
- Rotatores thoracis_등돌림근(흉회선근)
- Rotatores lumborum_허리돌림근(요회선근)
- Interspinales cervicis_목가시사이근(경극간근)
- Interspinales thoracis_등가시사이근(흉극간근)
- Interspinales lumborum_허리가시사이근(요극간근)
- Anterior cervical intertransversarii_앞목가로돌기사이근(전경횡돌간근)
- Posterior cervical intertransversarii_뒤목가로돌기사이근(후경횡돌간근)
- Medial lumbar intertransversarii_안쪽허리가로돌기사이근(내측요횡돌간근)
- Lateral lumbar intertransversarii_가쪽허리가로돌기사이근(외측요횡돌간근)
- Levatores costarum_갈비올림근(늑골거근)
- Innermost intercostal_맨속갈비사이근(최내늑간근)

**글만 20개**

- Styloglossus_붓혀근(경돌설근)
- Palatoglossus_입천장혀근(구개설근)
- Musculus uvulae_목젖근(구개수근)
- Stapedius_등자근(등골근)
- Tensor tympani_고막긴장근(고막장근)
- Auricularis anterior_앞귓바퀴근(전이개근)
- Auricularis superior_위귓바퀴근(상이개근)
- Auricularis posterior_뒤귓바퀴근(후이개근)
- Depressor septi nasi_코중격내림근(비중격하체근)
- Spinalis cervicis_목가시근(경극근)
- Subcostales_갈비밑근(늑하근)
- Cremaster_고환올림근(거고근)
- Palmaris brevis_짧은손바닥근(단장근)
- External anal sphincter_바깥항문조임근(외항문괄약근)
- External urethral sphincter_바깥요도조임근(외요도괄약근)
- Superficial transverse perineal muscle_얕은샅가로근(천회음횡근)
- Deep transverse perineal muscle_깊은샅가로근(심회음횡근)
- Bulbospongiosus_망울해면체근(구해면체근)
- Ischiocavernosus_궁둥해면체근(좌골해면체근)
- Articularis genus_무릎관절근(슬관절근)

### 03_신경 (31개)

**그림과 3D 6개**

- Frontal nerve_이마신경(전두신경)
- Supraorbital nerve_눈확위신경(안와상신경)
- Supratrochlear nerve_도르래위신경(활차상신경)
- Lacrimal nerve_눈물샘신경(누선신경)
- Nasociliary nerve_코섬모체신경(비모양체신경)
- Ciliary ganglion and short ciliary nerves_섬모체신경절과 짧은섬모체신경(모양체신경절과 단모양체신경)

**모식도 16개**

- Trigeminal nerve_삼차신경
- Maxillary nerve_위턱신경(상악신경)
- Mandibular nerve_아래턱신경(하악신경)
- Glossopharyngeal nerve_혀인두신경(설인신경)
- Superior laryngeal nerve_위후두신경(상후두신경)
- Recurrent laryngeal nerve_되돌이후두신경(반회후두신경)
- Greater occipital nerve_큰뒤통수신경(대후두신경)
- Lesser occipital nerve_작은뒤통수신경(소후두신경)
- Great auricular nerve_큰귓바퀴신경(대이개신경)
- Transverse cervical nerve_가로목신경(경횡신경)
- Supraclavicular nerves_빗장위신경(쇄골상신경)
- Medial brachial cutaneous nerve_안쪽위팔피부신경(내측상완피신경)
- Medial antebrachial cutaneous nerve_안쪽아래팔피부신경(내측전완피신경)
- Genitofemoral nerve_음부넙다리신경(음부대퇴신경)
- Posterior femoral cutaneous nerve_뒤넙다리피부신경(후대퇴피신경)
- Sural nerve_장딴지신경(비복신경)

**글만 9개**

- Olfactory nerve_후각신경(후신경)
- Pharyngeal plexus_인두신경얼기(인두신경총)
- Cervical plexus_목신경얼기(경신경총)
- Superficial branch of radial nerve_노신경 얕은가지(요골신경 천지)
- Lateral antebrachial cutaneous nerve_가쪽아래팔피부신경(외측전완피신경)
- Superior lateral brachial cutaneous nerve_위가쪽위팔피부신경(상외측상완피신경)
- Inferior alveolar nerve_아래이틀신경(하치조신경)
- Lingual nerve_혀신경(설신경)
- Infraorbital nerve_눈확아래신경(안와하신경)

### 04_뇌와척수 (9개)

**그림과 3D 6개**

- Anterior commissure_앞맞교차(전교련)
- Mammillary bodies_유두체
- Geniculate bodies_무릎체(슬상체)
- Superior and inferior colliculi_위·아래둔덕(상·하구)
- Choroid plexus of lateral ventricles_가쪽뇌실 맥락얼기(측뇌실 맥락총)
- Tentorium cerebelli_소뇌천막

**글만 3개**

- Meninges_뇌척수막
- Substantia nigra_흑색질(흑질)
- Internal capsule_속섬유막(내포)

### 05_심장과혈관 (19개)

**그림과 3D 13개**

- Common carotid artery_온목동맥(총경동맥)
- Brachiocephalic trunk_팔머리동맥(완두동맥)
- Vertebral artery_척추동맥(추골동맥)
- Internal thoracic artery_속가슴동맥(내흉동맥)
- Superficial palmar arch_얕은손바닥동맥활(천장동맥궁)
- Deep palmar arch_깊은손바닥동맥활(심장동맥궁)
- External iliac artery_바깥엉덩동맥(외장골동맥)
- Internal iliac artery_속엉덩동맥(내장골동맥)
- Internal jugular vein_속목정맥(내경정맥)
- Brachiocephalic veins_팔머리정맥(완두정맥)
- Superior mesenteric vein_위창자간막정맥(상장간막정맥)
- Inferior mesenteric vein_아래창자간막정맥(하장간막정맥)
- Splenic vein_지라정맥(비정맥)

**글만 6개**

- External carotid artery_바깥목동맥(외경동맥)
- External jugular vein_바깥목정맥(외경정맥)
- Fibular artery_종아리동맥(비골동맥)
- Pulmonary trunk_허파동맥줄기(폐동맥간)
- Thoracic duct_가슴림프관(흉관)
- Lymph nodes_림프절(임파절)

### 06_내장기관 (14개)

**그림과 3D 5개**

- Uvula_목젖(구개수)
- Testis_고환(정소)
- Epididymis_부고환(부정소)
- Ductus deferens_정관(수정관)
- Male urethra_남성 요도

**글만 9개**

- Pharynx_인두
- Palatine tonsil_입천장편도(구개편도)
- Parathyroid glands_부갑상샘(부갑상선)
- Sigmoid colon_구불창자(구불결장)
- Anal canal_항문관
- Left lung_왼허파(좌폐)
- Penis_음경
- Female urethra_여성 요도
- Greater omentum_큰그물막(대망)

### 08_연골과인대 (20개)

**그림과 3D 9개**

- Iliotibial tract_엉덩정강띠(장경인대)
- Calcaneal tendon_발꿈치힘줄(종골건)
- Linea alba_백색선(백선)
- Vocal ligament_성대인대
- Conus elasticus_탄력원뿔(탄성원추)
- Thyrohyoid ligaments_방패목뿔인대(갑상설골인대)
- Stylohyoid ligament_붓목뿔인대(경돌설골인대)
- Pterygomandibular raphe_날개아래턱솔기(익돌하악봉선)
- Pharyngeal raphe_인두솔기(인두봉선)

**글만 11개**

- Glenohumeral ligaments_오목위팔인대(관절상완인대)
- Glenoid labrum_오목테두리(관절와순)
- Acetabular labrum_절구테두리(관골구순)
- Ligamenta flava_황색인대
- Interspinous ligament_가시사이인대(극간인대)
- Transverse ligament of atlas_고리뼈가로인대(환추횡인대)
- Pubofemoral ligament_두덩넙다리인대(치골대퇴인대)
- Ischiofemoral ligament_궁둥넙다리인대(좌골대퇴인대)
- Plantar aponeurosis_발바닥널힘줄(족저건막)
- Plantar calcaneonavicular ligament_바닥쪽발꿈치발배인대(저측종주인대)
- Triangular fibrocartilage of wrist_손목 세모섬유연골(삼각섬유연골)
