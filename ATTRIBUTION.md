# 출처와 바꾼 내용

## 원본

BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International

- 라이선스: https://creativecommons.org/licenses/by/4.0/
- 공식 라이선스 페이지: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html (2025-02-27 갱신본, 2026-12-24 확인)
- 내려받기: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html
- 논문: Mitsuhashi 외 (2009), BodyParts3D: 3D structure database for anatomical concepts. https://doi.org/10.1093/nar/gkn613

예전 자료와 원본 OBJ 파일 안에는 CC BY-SA 2.1 Japan이라고 적힌 곳이 있습니다. 이 저장소는 현재 공식 페이지에 적힌 CC BY 4.0을 따릅니다.

이 저장소는 BodyParts3D 제작 기관과 관련이 없으며, 제작 기관의 보증을 받지 않았습니다.

## 사용한 판과 바꾼 내용

- 대부분 BodyParts3D 4.0을 썼습니다. 근육 29개와 심장, 허파, 샅고랑인대는 3.0을 썼습니다. 항목별 판은 JSON의 `image_source` 또는 `source`에 있습니다.
- GLB로 변환하고(미터, Y축 위) 색과 재질을 더했으며, 투명 배경 PNG로 그렸습니다.
- 근육의 섬유 결과 힘줄 색은 원본에 없는 표현입니다.
- 긴목근은 원본에 왼쪽만 있어 좌우를 뒤집었습니다.
- 원본에 섞여 있던 작은 조각은 뺐습니다. 안구 그림은 홍채가 보이도록 각막을 뺐습니다.
- 인대는 뼈와 함께 있는 그림에서 잘 보이도록 하늘색으로 칠했습니다. 실제 색은 흰색에 가깝습니다.
- 웹 지도는 모델을 단순화했습니다(삼각형 약 499만 개 → 147만 개). 3.0 모델은 4.0 뼈에 맞춰 옮기고 조금 변형했습니다. 소뇌천막은 원본에 오른쪽만 있어 웹 지도에서 왼쪽을 거울상으로 채웠습니다. 팔다리의 왼쪽과 왼쪽 근육·신경은 오른쪽을 뒤집은 것입니다.

## 직접 그린 모식도

파일 이름에 `_schematic`이 붙은 구조는 원본에 없습니다. BodyParts3D의 뼈와 주변 구조의 위치를 기준으로 그렸으며, 재거나 스캔한 모양이 아닙니다.

- 신경 80개, 척수, 작은허리근
- 갑상샘, 귀밑샘, 여성 생식기관, 귀
- 관절 인대와 반달, 척주 인대
- 사랑니(원본의 둘째큰어금니를 줄이고 옮긴 것)

## 글과 용어

- 근육 정보는 Wikidata(CC0)와 영어 위키백과의 사실 정보와 대조했습니다. 문장이나 그림은 복사하지 않았습니다.
- 308개 항목은 Gray's Anatomy 20판(1918, 저작권 만료)이나 OpenStax Anatomy and Physiology 2e(https://openstax.org/details/books/anatomy-and-physiology-2e, CC BY-NC-SA)와도 대조했습니다. 사실만 확인했고 문장, 표, 그림은 옮기지 않았습니다.
- 용어 확인 상태는 `data/terms.csv`에 있습니다.
- 구용어 중 부착 부위 이름은 대응표로 자동 변환한 초안입니다.
