# 구없샘 1단계 계산 상태 (2027-01-02 19:05 KST에 멈춤)

둑지꽝 뒤 `락` 자리에서 `뉘우춤`을 되살리던 계산(`gr2`)을 그대로 이어 할 수 있게 모두 담았다. **구없샘 전체는 아직 안 풀렸다.** 자체 검사기 통과이며 확정이 아니다.

| 멈춘 때 | 수 |
|---|---|
| 꼭 뚫어야 할 길목 | 304 (`뉘` 213) |
| 원래 자리(바탕) | 10,229 |
| 전체 | 133,670 |
| 푼 `뉘` | 35곳, 모두 검사 통과 |

## 담은 것

- `gp2c.sbx.xz.*` : 바탕이 되는 증명(늠급·뉘우춤을 막은 판). `gp2c.ck`와 한 파일
- `gr2.hd.xz.*`, `gr2.hd1` ~ `gr2.hd73` : 이번 계산이 찾은 상자
- `gr2.hs.npz.xz.*` : 자리 그림과 자리마다의 답
- `tr8.hd.xz.*`, `tr8.hs.npz.xz.*` : 쉬고 있는 3단계(둑슨 뒤 락) 계산
- `small.tar.xz.*` : 도구(원래 이름 그대로), 기록, 설정, `r0b`·`a_he_4` 증명
- `sha_raw.txt` : 풀었을 때의 지문. `sha_xz.txt` : 여기 있는 조각들의 지문. `parts.txt` : 큰 파일 목록

## 되살려 이어 하기

1. `bash restore.sh` (디스크 18GB, 메모리 16GB, 코어 4개, python3 의 numpy·scipy 가 필요하다)
2. `cd /tmp/claude-0/s/277957607726/scratchpad/indep/me`
3. `bash lp/upall.sh 끝시각` (끝시각은 `date -d '내일 08:00' +%s` 처럼 초로). 본 계산기(`gogr2.sh`), 지켜보기, 잎 훑기(`nylite.sh`), 막힌 잎 길게 풀기(`leafp.sh`), 검사(`autochk.sh`)를 차례로 켠다
4. 한 번에 보기: `bash lp/hourly.sh 시:분`. 저장하고 멈추기: `touch lp/gr2.hstop` (그 앞에 다음 멈춤 파일을 먼저 만든다: `lp/night9.stop` `lp/nyleaf.stop` `lp/autochk.stop` `lp/watch.stop` `lp/leafp.stop`)

먼저 읽을 것: `../../../README_KO.md`의 25-25AA(멈춘 상태), 25-25AB(다음에 시도할 생각).

도구들은 놓인 자리 이름을 코드에 적어 두었으므로 `restore.sh`가 놓는 곳을 그대로 쓰는 것이 쉽다.
3단계 `tr8`은 `lp/gotr8.sh`로 켠다. 뜻과 경과는 `../../../README_KO.md` 25절.
