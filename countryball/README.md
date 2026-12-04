# 컨트리볼 애니메이션

코드로 컨트리볼을 그려 MP4로 만드는 작업 폴더입니다. 봇(`main.py`)과는 상관없습니다.

- `cbkit.py`: 공 그리기(몸, 외곽선, 그림자, 눈과 표정)와 걷기·영상 출력 도구
- `test_gray_ball.py`: 테스트 영상. 흰 배경의 회색 공이 왼쪽→오른쪽→가운데로 걷고, 눈웃음을 지은 뒤 ^ ^ 로 눈을 감습니다.
- `scenery.py`: 배경 재료. 눈 쌓인 가문비나무·자작나무·덤불 스프라이트, 눈송이, 이음매 없이 반복되는 눈보라 안개, 영화 느낌 후처리(색조, 비네팅, 필름 그레인, 위아래 검은 띠)
- `snow_forest.py`: 눈보라 숲 영상(18.5초). 1인칭으로 숲길을 걷다가 눈보라에 화면이 하얘지고, 옆에서 본 화면으로 바뀌어 회색 공이 걸어와 멈춘 뒤 정면을 보고 하늘을 올려다봅니다. 옆 화면은 먼 능선, 숲 세 줄, 가까운 나무, 길, 흐릿한 앞쪽 나무 기둥이 서로 다른 속도로 움직여 깊이가 보입니다.
- `out/`: 만들어진 영상

## 실행

```
pip install -r countryball/requirements.txt   # cairocffi (시스템에 libcairo 필요)
python countryball/test_gray_ball.py           # out/test_gray_ball.mp4 생성 (ffmpeg 필요)
python countryball/test_gray_ball.py out.mp4 --png frames/   # 프레임 PNG도 저장
python countryball/snow_forest.py              # out/snow_forest.mp4 생성 (CPU 코어를 모두 써서 4코어 기준 약 3분)
python countryball/snow_forest.py --png frames/ --frames 300:330   # 일부 프레임만 PNG로
```

`snow_forest.py` 옵션: `--jobs N`(프로세스 수), `--crf N`(화질, 기본 22, 낮을수록 고화질·큰 파일), `--grain X`(필름 그레인, 기본 2.2).

## 예시 영상에서 잰 기준

- 공 모양: 위아래가 거의 대칭인 살짝 각진 원, 세로/가로 0.98
- 걷기: 바닥은 붙은 채 아래 가운데를 기준으로 눌렸다 늘어남. 최대로 눌릴 때 세로 −9.5 %, 가로 +5.5 %. 0.33초(30fps 10프레임)마다 한 번, 거의 일정한 속도로 변함. 앞으로는 1초에 공 너비 약 1.2개만큼 일정하게 이동. 앞뒤로 기울지 않음.
- 눈: 동공 없는 흰 눈에 검은 외곽선. 걸을 때는 가는 방향 쪽으로 눈이 옮겨 가고 바깥쪽 눈은 좁아짐.
- 눈웃음: 흰 눈의 아래쪽이 완만한 아치로 밀려 올라간 모양
- ^ ^: 흰 부분 없이 검은 ∩ 선만, 위쪽 끝은 원래 눈 위치와 같음
