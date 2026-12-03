# 강의 영상 자료: 표준사전 어인정 루트전

## 오프닝 (흰 바탕, 6초)

- `out/spqr_opening_white_1080p60.mp4`: 1920×1080, 60fps, H.264, 6.0초, 소리 없음. 강의 영상 맨 앞에 붙여 씁니다.
- 흐름: 붉은 리본 → 월계관 줄기가 아래에서 위로 그려지며 잎이 돋아남 → SPQR이 넓은 자간에서 모이며 선명해지고 금속 광이 흐름 → 금색 선 → 제목 글자가 떠오름 → 금빛이 글자 위를 스침 → 끝 글자 '전'이 붉게 물듦 → "끝말잇기 강의" → 반짝임.
- `out/opening_last_frame_1920x1080.png`: 마지막 장면 한 장.

## 썸네일

- `out/thumbnail_0강_OT_1280x720.jpg`(유튜브용, 68KB), 같은 그림의 `.png`, 큰 판 `out/thumbnail_0강_OT_1920x1080.png`.
- 오프닝의 마지막 장면 아래에 강 번호 배지("0강 · OT")를 넣은 것입니다.
- 1강: `out/thumbnail_1강_즈제시루트_1280x720.jpg`(유튜브용), 같은 그림의 `.png`, 큰 판 `_1920x1080.png`. 배지 "1강 · 즈 제시 루트".
- 2강: `out/thumbnail_2강_죄보호막전_*`. 3강: `out/thumbnail_3강_템턴보호막전_*`(배지 "3강 · 템과 턴 보호막전").

## 다시 만들기

```sh
python3 eoinjeong_root/lecture/build_intro.py                    # intro.html
node eoinjeong_root/lecture/render_intro.js OUT_DIR "1강 · 후공이 이기는 음절"   # 영상 + 그 강의 썸네일
```

- `intro.html`은 CSS 애니메이션만 씁니다. `render_intro.js`가 모든 애니메이션을 멈추고 프레임마다 정확한 시각으로 맞춘 뒤 한 장씩 찍어 ffmpeg(libx264)로 묶습니다.
- `intro.html?mode=thumb&ep=…`는 애니메이션 없이 마지막 장면과 배지를 보여 줍니다(썸네일용).
- 글꼴은 Google Fonts의 나눔명조(제목)와 Noto Sans KR(배지)입니다.

## 1편 · 즈 제시 루트 (애니메이션 강의)

- `lecture1/lecture1.html` — 대본 한 줄이 슬라이드 한 장(106장). 화살표·Space 다음, ← 이전, A 자동 넘김(대본 길이에 맞춤),
  S 자막, R 다시, F 전체 화면. 1920×1080 무대라 그대로 화면 녹화하면 영상이 됩니다.
- `lecture1/build_lecture1.py` — 대본과 수순 데이터로 `lecture1.html`을 만듭니다(`template.html`은 장면 엔진).
- `lecture1/lines_zeu.json` — 두 판의 수순과 수마다 이기는 수·지는 수(법원주림·짝꿍을 뺀 619단어 루트,
  그 판에서 쓴 단어까지 넣고 계산). 지는 쪽의 수는 '가장 오래 버틸 것 같은 수'로 고른 한 예시입니다.
- `lecture1/script_KO.txt`(슬라이드 순서 대본), `script_tts_KO.txt`(읽는 줄만), `voice_KO.mp3`(TTS 음성),
  `tts_timeline.json`(줄마다 음성 시작·끝). 영상은 `tools/`로 만듭니다:
  `python3 tools/make_video.py lecture1/lecture1.html lecture1/tts_timeline.json OUT --name lecture1_zeu`
  (자세한 건 [tools/README_KO.md](tools/README_KO.md)).

## 2강 · 죄 보호막전 (애니메이션 강의)

- `lecture2/lecture2.html` — 대본 한 줄이 슬라이드 한 장(82장). 조작은 1강과 같습니다.
- `lecture2/build_lecture2.py` — `script_KO.txt`(대본)를 그대로 읽어 장면과 짝짓습니다(대본이 바뀌면 다시 실행).
  엔진은 1강 `template.html`, 2강 장면은 `scenes2.js`(보호막 방패, 수마다 보호막이 붙은 수순 흐름,
  이을 단어 수와 보호막 0~12 눈금, 낼 수 있는 수 전부, 12칸 승패표).
- `lecture2/extract_joe.py` → `data_joe.json` — 화면에 쓰는 단어 목록을 ~죄 보호막 증명서(`shield/examples/joe`)와 전체 사전에서 뽑습니다.
- `lecture2/script_tts_KO.txt` — TTS에 붙여 넣는 판(【 】와 제목 줄 표시 없음). 음성이 오면:
  `python3 tools/tts_align.py lecture2/script_KO.txt 음성.mp3 lecture2/tts_timeline.json` →
  `python3 tools/make_video.py lecture2/lecture2.html lecture2/tts_timeline.json OUT --name lecture2_joe --opening out/spqr_opening_white_1080p60.mp4`
- 2강부터는 엔진 조립(1강 `template.html` + 보호막 장면 + 강의별 장면)을 `tools/engine2.py`가 맡습니다.

## 3강 · 템과 턴 보호막전 (애니메이션 강의)

- `lecture3/lecture3.html` — 90장. 템을 먼저(1~4장), 턴을 뒤에(5~7장) 보고 정리합니다.
- `lecture3/build_lecture3.py` — 대본과 장면을 짝짓고, 화면에 나오는 모든 수순을 만들 때 검사합니다
  (사전에 있는 단어인지, 끝 음절과 다음 첫 음절이 두음까지 이어지는지, 보호막 k에서 낸 단어의 끝 음절로 이을 단어가 k개 이상인지,
  막힌 수는 k개 미만인지, 보호막이 한 수마다 1씩 주는지, 원 아래 "누가 · 보호막 몇"이 맞는지). 하나라도 틀리면 HTML을 만들지 않습니다.
- 장면: 2강 `scenes2.js` + `lecture3/scenes3.js`(딘의 세 종류 단어, 같은 처지 두 줄 비교, 템 결과를 한 칸 옮겨 턴키시스템 보기,
  칸마다 받은 쪽 무기 표시가 붙은 승패표).
- `lecture3/extract_l3.py` → `data_l3.json` — ~템·~턴 보호막 증명서(`shield/examples/tem`, `teon`)에서 지는 자리의 모든 수와 받아치는 수.
- 음성: `lecture3/voice_KO.mp3`, `lecture3/tts_timeline.json`(90줄, 독립 검증 4명 모두 어긋남 없음).
  `python3 tools/make_video.py lecture3/lecture3.html lecture3/tts_timeline.json OUT --name lecture3_temteon --opening out/spqr_opening_white_1080p60.mp4`
