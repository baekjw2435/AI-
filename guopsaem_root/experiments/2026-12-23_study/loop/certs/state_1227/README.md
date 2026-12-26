면회객을 되살리던 중간 상태(12월 27일 0시 45분, 한국 시각). 완성된 증명이 아니다.

- 바탕 상자: `cat gcx20M85.ck.xz.a* | xz -d > lp/gcx20M85.ck` (약 2GB)
- 장부: `gcx20.lj`, `gcx20.key`, `gcx20.need` 를 `lp/` 에, `cur.txt` 는 `lp/gcx20.cur` 로 둔다. 장부에 적힌 조각 파일은 용량 때문에 여기 없으므로, 없는 것은 다시 풀어야 한다.
- 17개만 남은 증명 `gcx20X38`, 옮겨 쓴 증명 `gcx20X33`: `xz -d` 로 풀어 `lp/` 에 둔다.
- 이어 하기: `python3 lp/pilot.py` (작업 폴더 전체 설명은 `HANDOFF_KO.md`)
