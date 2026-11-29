# 강의 영상 만들기 (TTS 음성 → MP4)

TTS로 대본 전체를 **파일 하나**로 받아 오면, 나머지는 아래 두 줄로 끝납니다.

```
python3 eoinjeong_root/lecture/tools/tts_align.py  대본.txt  음성.mp3  timeline.json
python3 eoinjeong_root/lecture/tools/make_video.py 강의.html timeline.json 출력폴더 --name 파일이름
```

1. `tts_align.py` : 음성에서 쉬는 구간을 찾아, 대본 한 줄(= 슬라이드 한 장)마다 말소리 시작·끝을 찾습니다.
   - 대본 첫 줄은 제목(읽지 않음), 그 뒤 빈 줄이 아닌 줄 하나가 슬라이드 하나입니다. `【 】` 제목 줄도 읽은 것으로 봅니다.
   - 쉼표·마침표 단위 마디와 말소리 덩어리를 길이(음절 수)와 쉼 길이(마침표 뒤는 긴 쉼)로 짝짓습니다.
   - 줄 경계가 짧은 쉼에 걸린 곳, 1:1로 안 맞은 마디를 출력하니 그 부분만 들어 보면 됩니다.
2. `make_video.py` : 슬라이드를 음성 시간에 맞춰 넘기며 1080p 30fps로 한 프레임씩 그리고, 음성을 붙여 MP4와 자막(.srt)을 만듭니다.
   - 슬라이드는 앞 줄 말이 끝난 뒤 쉼의 가운데에서 넘어갑니다.
   - 말이 애니메이션보다 먼저 끝나면 애니메이션이 끝날 때까지(+0.4초) 기다리고, 그만큼 무음을 넣습니다.
   - `--seconds 30` 으로 앞부분만 시험해 볼 수 있습니다. `--workers` 는 동시에 그리는 브라우저 수(기본 3).
   - `--opening eoinjeong_root/lecture/out/spqr_opening_white_1080p60.mp4` 를 주면 맨 앞에 오프닝(6초)을 붙이고
     0.5초 동안 첫 화면으로 겹쳐 넘어갑니다. 자막도 그만큼 뒤로 밉니다. 이미 만든 영상에는 `add_opening.py` 로 따로 붙일 수 있습니다.
3. `render_slides.js` : 위에서 부르는 렌더러. 페이지 안의 시간(setTimeout·requestAnimationFrame·performance.now·Date)과
   난수를 가상으로 바꿔, 모든 애니메이션을 프레임 시각에 정확히 맞춰 그립니다. 그래서 끊기거나 밀리는 프레임이 없고,
   여러 조각으로 나눠 그려 이어 붙여도 결과가 같습니다.

필요한 것: ffmpeg, node + Playwright(Chromium), python3 + numpy, 인터넷(구글 글꼴).
