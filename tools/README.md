# 제작 도구

그림, 3D 모델, 웹 지도를 만들 때 쓴 Python과 Rust 코드입니다. 자세한 방법은 [사용법.txt](사용법.txt)에 있습니다.

- 필요한 것: Python 3, numpy, pillow, scipy, [BodyParts3D 공식 OBJ 파일](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html)
- `사용법.txt`의 `99_도구`는 이 `tools` 폴더입니다.
- 모식도의 원본 OBJ와 위치 측정값(`lm.npz`)은 Releases의 `anatomy-tools.zip`에 있습니다.
- 가속 모듈(DLL)은 넣지 않았습니다. 필요하면 `raster.rs`와 `지도/qem.rs`를 `rustc -O --crate-type cdylib`로 빌드하세요.
- 일부 스크립트의 파일 경로는 제작 당시 위치라 고쳐야 합니다.
