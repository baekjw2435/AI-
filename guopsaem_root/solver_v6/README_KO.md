# solver_v6 (작업 중, 2026-12-19)

solver_v5를 복사해 이끼식 깊이 우선 탐색(DFS)을 더하는 실험판입니다. 기존 방식은 `../solver_v5/`에 그대로 있고 `../solver_v5/METHOD_KO.md`에 기록했습니다.

## 더한 것
- `--dfs-seconds S` / `--dfs-nodes N`: df-pn 전에 DFS 단계. 증명된 결과만 같은 저장표에 같은 방식으로 저장 → 증명서 출력·verify_v4 검증은 그대로.
- `--dfs-order K`: DFS 수 순서. 0 = 상대 이동 수(nm)·단어 수, 1 = 상대 단어 수, 2 = 이끼 규칙 0(상대 단어 수×1000 − 들어오는 묶음 수), 3 = 2 + 고리 먼저, 4 = 무작위, 5 = nm 후 단어 많은 순.
- `--init 5` / `--init 6`: df-pn 첫값을 상대 단어 수로(6은 핵심부 크기로 곱함).
- 출력 JSON에 `dfs_result`, `dfs_seconds`, `dfs_visits`.

## 지금까지 잰 것 (이끼 대국 후반, 1스레드)
- 순수 DFS(순서 0): 5자리 모두 30초 안에 못 풂(1,900만 방문). 순서에 크게 좌우됨.
- 순서 2: 섭급 다음 자리를 0.05초(1만 6천 방문, df-pn 기본 1.2초)에 풀었으나 섭육십 다음 자리는 10초 안에 못 풂.
- 42자리 비교: `../experiments/2026-12-19_v6_late42/README_KO.md`. 가장 나은 것은 df-pn `--init 3 --eps 0.5`(10초 안 21/42, 2초 안 17/42; 기본 17/13). 순수 DFS 10/42. DFS 선행은 거의 차이 없음.
- 무작위 작은 사전 600국면(selfcheck·verify_v3·완전탐색 비교) 통과, 실제 증명서 2개 verify_v4 통과.

빌드: `g++ -O3 -march=x86-64-v3 -std=c++17 -o solver_v6 solver_v6.cpp -lz -pthread`
