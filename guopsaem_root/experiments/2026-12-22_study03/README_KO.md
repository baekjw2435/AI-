# 연구 03 실험 (예약 정리, 14개 자리, 되돌리기, 첫 단어를 줄인 판)

글은 `theory/2026-12-22/연구03_클로드_예약정리.md`. **확정 인증은 없다.** 기준은 2,276단어 목록이다.

| 파일 | 하는 일 |
|---|---|
| `sink.py`, `side.py` | 막힌 판(면에서 낼 단어를 모두 지운 판) 풀기 |
| `pairs.py`, `ladder.py`, `trip.py`, `trip60.txt` | 면의 첫 단어를 1·2·3개만 남긴 판 풀기 |
| `chk.py`, `all2.py`, `referee_solver/` | 검토자가 따로 짠 풀이기로 1·2개짜리 판을 다시 풀기 |
| `crit.py`, `crit2.py`, `line.py` | 급소 단어 찾기, 늠름·겅겅이 두 번 필요한 수순 |
| `ker.py` | 면벚·면사포구름 두 단어짜리 판의 앞 몇 수 |
| `playret.py` | B가 늘 되돌리기로 두는 실제 대국. 실패는 모두 겅·대칭·벚·사포구름 사이에서 났다 |
| `keep.py`, `keep2.py`, `trees.py`, `t4.py` | 겹치지 않는 되돌리기 길 찾기 (셋보다 많이는 못 짬) |
| `c2.py`, `cert.py`, `slack.py`, `t1.py`, `t3.py` | 예약 표 찾기와 무작위 시험 (틀림 0) |
| `mk163.py`, `table.py` | 163·231단어 표, 전체 사전의 표와 14개 자리 |
| `final.py`, `scale.py`, `rak.py`, `ends.py` | 작은 목록에서 자리 풀기, 목록을 자를 때 생긴 가짜 막다른 음절 세기 |
| `back.py`, `ret2.py`, `ret3.py`, `ret4.py` | 되돌리기 첫 시도. `ret2.py`의 "없음"은 가지를 자른 결과라 증명이 아니다 |
| `gt.py`, `tree.py`, `mong2.py`, `goals.py`, `cmp10.py`, `run9.py`, `patch9.py`, `patch10.py` | 자동으로 목표 쪼개기, 풀이기에 표 찾기 넣기 (성과 없음) |
| `cond.py` | 되돌리기 전략을 A가 끊는 수순 확인 (정리 11의 조건이 전체 사전에서 깨짐) |
| `referee.json`, `referee2.json` | 검토 두 차례의 결과 |
| `referee2_code/` | 두 번째 검토자가 새로 짠 풀이기, 전략 걷기, 되돌리기 판정 |

OR-Tools가 필요하고, `facts2.py`·`dead2.py`는 `2026-12-22_study02`에 있다.
