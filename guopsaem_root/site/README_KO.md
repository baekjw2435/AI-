# 구없샘 엔진 사이트 (2026-12-18)

지금(6판부터)은 2,948단어 목록(`words_2948.txt` = 2026-12-20 새 사전 기준 본 목록 2,276단어 + 돌림단어 672개, sha256 `e83a1454…`)을 씁니다. 처음에는 2,280단어 목록(`../words_2280.txt`, sha256 `07722e5c24a50fab…`)으로 시작 음절과 수순을 골라 각 수의 승패를 브라우저 안에서 계산하는 페이지입니다. claude.ai 아티팩트로 올려 두었습니다(비공개).

## 무엇을 하나
1. 음절 표(`syllables_255.txt`, 원본 목록의 줄 255개). 숫자는 그 음절을 받았을 때 낼 수 있는 단어 수.
2. 음절을 고르면 낼 수 있는 수(같은 단어 묶음은 한 칸)마다 계산기를 돌립니다. 시간은 수마다 0.5~60초, 동시 계산 1~8개.
   - 이기는 수가 맨 위, 미정은 pn·dn 순서(두는 쪽 기준 pn 작은 순, 같으면 dn 큰 순), 지는 수가 맨 아래.
   - 지는 수에는 상대가 이기는 응수(계산기의 best_group)를 보여 줍니다.
   - 단어를 누르면 그 수를 두고 다음 국면으로 갑니다. 수순 칸을 누르면 그 지점으로 돌아갑니다.
3. 제거할 단어: 이미 쓴 단어(initial_used_words)로 계산합니다. 목록에 없는 단어는 무시하고 알려 줍니다.
4. **확정**은 계산기가 만든 v4 증명서를 verify_v4가 `tools/solve_common.py`의 verify()와 같은 조건(종료 코드 0, verified true, 결과 일치, deflate-exact, 사전·국면·입력·증명서 sha256 일치)으로 통과시킨 경우만입니다.

## 2026-12-18 2판
- **확정 기록**(`book.json`): 저장소에서 verify_v4 수락 조건을 모두 통과한 2,280 목록 결과 8개(면→면플란넬, 면겅 수순 뒤 형 자리와 그 수 6개). 계산기 입력(numeric_input)의 sha256이 같은 국면에서만 '확정·기록'으로 바로 표시.
- **빠른 첫 계산**: 모든 수를 먼저 0.1초씩 풀어 결과를 한꺼번에 띄우고, 미정인 수만 고른 시간으로 다시 풂. '확정'의 기준은 그대로(증명서 검증 통과).
- 고친 것: 수를 빠르게 연달아 누르면 교체 중인 워커에 일이 넘어가 그 칸이 '계산 중'에서 멈추던 문제. `tests/pw_book.js`(형 수순: 첫 결과 0.37초, 끝 2.6초), `pw_test.js`(쇄 국면) 통과.

## 2026-12-18 4판: 2판으로 되돌림
- 사용자 요청으로 3판(전체 N초)을 빼고 2판(수마다 N초, 0.1초 첫 계산, 확정 기록)으로 되돌림. 3판 index.html은 git 기록에 있음.

## 2026-12-18 3판: 전체 시간
- 계산 시간에 '전체 N초'(기본 전체 2초)를 추가: 미정인 수 n칸, 계산기 w개일 때 수마다 N/⌈n/w⌉ − 0.08초(최소 0.02초). `tests/pw_total.js`: 면 15칸 2.08초, 락 28칸 1.90초, 형 10칸 2.01초 만에 모든 칸 표시.
- '수마다 N초'는 2판과 같음(0.1초 첫 계산 뒤 미정만 N초).

## 구성
- `model.js`: `verifier_v3/verify_v3.py`의 ModelV3를 옮긴 것. `tests/test_model.js`로 무작위 300국면(gen_cases.py)에서 현재 꼭짓점, 계산기 입력 바이트, 정적 판정, 정규형이 파이썬과 모두 같음을 확인.
- `solver.js/.wasm`, `verifier.js/.wasm`: `solver_v5/solver_v5.cpp`, `verifier_v4/verify_v4.cpp`를 소스 수정 없이 Emscripten 7.0.5로 컴파일. `tests/test_wasm.js`: 노드 수 제한 실행에서 네이티브와 mid_calls·pn·dn·best_group·저장표 항목이 모두 같음, 쇄 국면 11칸의 증명서를 WebAssembly 검증기와 네이티브 verify_v4가 모두 통과.
- `engine.js`: 웹 워커. 국면마다 새 인스턴스로 계산기 → 증명서 → 검증기.
- `tests/pw_test.js`, `pw_mobile.js`: Chromium으로 쇄 국면(게임 2026-12-18의 쇄빙 직전) 결과가 네이티브 계산과 같은지, 휴대폰 폭에서 가로 넘침이 없는지 확인.

## 다시 만들기
```
git clone https://github.com/emscripten-core/emsdk && emsdk/emsdk install latest && emsdk/emsdk activate latest   # 7.0.5
git clone --depth 1 --branch v1.3.1 https://github.com/madler/zlib    # emcc -O3 -c 로 zlib .c 14개를 컴파일해 libz.a
F="-O3 -std=c++17 -fwasm-exceptions -Izlib -include cstdlib -sMODULARIZE=1 -sENVIRONMENT=web,worker,node -sINVOKE_RUN=0 -sEXIT_RUNTIME=1 -sEXPORTED_RUNTIME_METHODS=FS,callMain -sALLOW_MEMORY_GROWTH=1 -sINITIAL_MEMORY=33554432 -sMAXIMUM_MEMORY=2gb -sSTACK_SIZE=16777216"
em++ $F -sEXPORT_NAME=createSolver -o solver.js ../solver_v5/solver_v5.cpp libz.a
em++ $F -sEXPORT_NAME=createVerifier -o verifier.js ../verifier_v4/verify_v4.cpp libz.a
```

## 2026-12-20 6판: 새 사전 기준 2,948단어
- 사전을 `words_2948.txt`로 바꿈(`../experiments/2026-12-19_dict_465170/words_2948.txt`와 같은 파일, 사용자 목록 `../source/list_2026-12-20_*` 기준). 꼭짓점 276, 묶음 2,205.
- 음절 표 `syllables_280.txt`: 본 목록 254음절(융·늉·륭 빠짐, 룽·큼 들어옴) + 돌림단어가 시작하는 음절 26개(5판과 같은 26개).
- `tests/test_model.js`: 2,948단어 무작위 300국면에서 파이썬 ModelV3와 불일치 0. `tests/pw_game.js`(이끼 대국 수순) 끝까지 통과, 화면 오류 없음.

## 2026-12-19 5판: 돌림단어 662개 추가 (2,942단어)
- 사전을 `words_2942.txt`로 바꿈(`../experiments/2026-12-19_testset_v1/words_2942.txt`와 같은 파일). 꼭짓점 251→275, 묶음 1,739→2,210.
- 음절 표: 원래 255개에 돌림단어가 시작하는 음절 26개(녀 년 늠 둬 란 랑 략 량 려 력 련 렬 렴 령 례 론 롤 룡 륙 률 릉 린 립 잇 캄 훼)를 더해 281개(`syllables_281.txt`).
- 확정 기록(`book.json`): 예전 8개는 2,280단어 계산기 입력 기준이라 2,942단어에서는 맞지 않음. 비움.
- 브라우저 저장값(계산 시간, 제거할 단어 등)의 이름표 `guop2280.`는 그대로 둠(사용자 설정 유지).
- 시험
  - `tests/test_model.js`: 2,942단어 무작위 300국면(`tests/gen_cases.py`)에서 현재 꼭짓점, 계산기 입력, 정적 판정, 정규형이 파이썬 ModelV3와 모두 같음(불일치 0).
  - `tests/pw_game.js`: 2026-12-18 이끼 대국 수순(면대칭 … 벽개면)을 형광면·벽개면 포함 끝까지 따라감. 수마다 2초, 계산기 3개.
    - 형 자리(형광면 두기 전): 25칸 중 패 확정 9, 14초
    - 섭(섭섭 두기 전): 10칸 중 패 7, 5초
    - 벽(벽개면 두기 전): 14칸 중 패 11, 6초
    - 벽개면 뒤 면: 30칸 중 패 23(미정: 면려 면면 면형 면역량 면벽 면앙 면겸), 17초
    - 화면 오류 없음
  - 로컬 시험 서버는 `tests/serve.py`(한글이 깨지지 않게 charset=utf-8을 붙임).
