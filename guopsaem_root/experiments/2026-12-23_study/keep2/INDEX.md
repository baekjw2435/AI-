# Certificates kept by the skeptic (r6_chk), 2026-12-22
Format: NAME.cert.xz (boxes), NAME.q (queries in words: syllable, W/L of the RECEIVER, used words), groups.grp / syllables.syl common to all. dict.txt sha256 ac3c05d8...
Check: `xz -dk NAME.cert.xz; ./vchk dict.txt groups.grp syllables.syl NAME.cert < NAME.q` must end with ALL PROVED.
vchk = r5_chk/vchk.cpp (unmodified). vchkE = vchk + rule E (blocked loop). vchkw = vchk + world tables (`WORLDS=worlds.txt ./vchkw ...`), proof in WORLDS_PROOF.txt; valid for LEGAL positions only.
Notation: P1(z) = 꾼둑 둑슨 슨몽 몽탄면 + the word(s) of z to 꾼. board a/b = 늠-words / 틀-words kept.

## c56a
- proves: the five 5-word games with 착: {긍억쟁혜착} {긍억험혜착} {긍쟁험혜착} {긍억쟁험착} {억쟁험혜착} = L (no other word used), the 40 smaller games listed below = L, and the post-gate / 착즙-used games they need
- boxes 152427, queries 285 (W 0, L 285), checked with vchk + cert.py
- sha256 of the unpacked .cert: 7bb08d237a210f46bdae5abce56ae958906f26dfab596253efe4759a6a3737b8
- all queries: see .q; games at 면 without other used words: 긍착=L 억착=L 쟁착=L 험착=L 착혜=L 긍억착=L 긍쟁착=L 긍험착=L 긍착혜=L 억쟁착=L 억험착=L 억착혜=L 쟁험착=L 쟁착혜=L 험착혜=L 긍억쟁=L 긍억쟁착=L 긍억험=L 긍억험착=L 긍억혜=L 긍억착혜=L 긍쟁험=L 긍쟁험착=L 긍쟁혜=L 긍쟁착혜=L 긍험혜=L 긍험착혜=L 억쟁험=L 억쟁험착=L 억쟁혜=L 억쟁착혜=L 억험혜=L 억험착혜=L 쟁험혜=L 쟁험착혜=L 긍억쟁혜=L 긍억쟁착혜=L 긍억험혜=L 긍억험착혜=L 억쟁험혜=L 긍쟁험혜=L 긍쟁험착혜=L 긍억쟁험=L 긍억쟁험착=L 억쟁험착혜=L

## c5s
- proves: after the gate used by 긍 (긍휼 휼방지쟁 쟁기꾼 꾼둑 둑슨 슨몽 몽탄면) {억,쟁,험,혜}=L; after 혜휼+gate {긍,억,쟁,험}=L; the same two games with 긍휼/혜휼 휼형 형성면 used =L; partial post-gate four-word positions at 휼 =L (쟁 gate: 긍휼, 혜휼; 험 gate: 긍휼, 혜휼). Hence in {긍억쟁험혜} the first words 긍 and 혜 lose.
- boxes 385354, queries 221 (W 20, L 201), checked with vchk + cert.py
- sha256 of the unpacked .cert: edbc0b4679b29ce9676aa4744831b6cbe749a1f43f3f5620f46e008c8433c121
- all queries: see .q; games at 면 without other used words: 긍=L 억=L 쟁=L 험=L 혜=L 긍억=L 긍쟁=L 긍험=L 긍혜=L 억쟁=L 억험=L 억혜=L 쟁험=L 쟁혜=L 험혜=L 긍억쟁=L 긍억험=L 긍억혜=L 긍쟁험=L 긍쟁혜=L 긍험혜=L 억쟁험=L 억쟁혜=L 억험혜=L 쟁험혜=L

## cpair
- proves: 꾼둑+꾼둑꾼둑 used: all six pairs of {겅,대칭,벚,사}=L; one of them used: {겅벚} {겅사} {대칭벚} {대칭사}=L
- boxes 31654, queries 184 (W 114, L 70), checked with vchk + cert.py
- sha256 of the unpacked .cert: f591ea6ad03f7d2809d276e58c1baed6ee11b498a89920fc20de0370a6e34c59
- all queries: see .q; games at 면 without other used words: 겅=L 벚=L 사=L 대칭=L

## ct3
- proves: 200 small games at 면 (1-3 first words, with gate words used), all L
- boxes 5431, queries 200 (W 0, L 200), checked with vchk
- sha256 of the unpacked .cert: 92485ad0adc2c9b42aabfe2469d05d65e1a9047e2a663af98971acec8fcbbf08
- all queries: see .q; games at 면 without other used words: 긍=L 억=L 첩=L 쟁=L 험=L 착=L 혜=L 객=L 긍억=L 긍첩=L 긍쟁=L 긍험=L 긍착=L 긍혜=L 긍객=L 억첩=L 억쟁=L 억험=L 억착=L 억혜=L 억객=L 첩쟁=L 첩험=L 첩착=L 첩혜=L 첩객=L 쟁험=L 쟁착=L 쟁혜=L 쟁객=L 험착=L 험혜=L 험객=L 착혜=L 착객=L 혜객=L 긍억쟁=L 긍억험=L 긍억착=L 긍억혜=L 긍첩착=L 긍첩혜=L 긍쟁험=L 긍쟁착=L 긍쟁혜=L 긍험착=L 긍험혜=L 긍착혜=L 긍착객=L 긍혜객=L 억첩착=L 억쟁험=L 억쟁착=L 억쟁혜=L 억험착=L 억험혜=L 억착혜=L 억착객=L 첩쟁착=L 첩험착=L 첩착혜=L 첩착객=L 쟁험착=L 쟁험혜=L 쟁착혜=L 쟁착객=L 험착혜=L 험착객=L 착혜객=L

## c_P2P4
- proves: board {벚,사}: P2 (면사포구름 늠름 늠급, B at 급)=W and P4 (면벚 벚꽃잎 잎덧거름 늠름 늠급, B at 급)=W, every step of the line 급수꾼 꾼둑 둑슨 슨몽 몽고주름 늠균
- boxes 14261, queries 14 (W 8, L 6), checked with vchkw + certw.py (worlds)
- sha256 of the unpacked .cert: c70d6b355f5c80f7586cbcf5d35d853f462fc89c9719ffab2c32e50a1ba2a4c5
  - 균 W | first words left: 벚 | other used words: 늠름 늠급 급수꾼 꾼둑 둑슨 슨몽 몽고주름 늠균
  - 름 L | first words left: 벚 | other used words: 늠름 늠급 급수꾼 꾼둑 둑슨 슨몽 몽고주름
  - 몽 W | first words left: 벚 | other used words: 늠름 늠급 급수꾼 꾼둑 둑슨 슨몽
  - 슨 L | first words left: 벚 | other used words: 늠름 늠급 급수꾼 꾼둑 둑슨
  - 둑 W | first words left: 벚 | other used words: 늠름 늠급 급수꾼 꾼둑
  - 꾼 L | first words left: 벚 | other used words: 늠름 늠급 급수꾼
  - 급 W | first words left: 벚 | other used words: 늠름 늠급
  - 균 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠급 급수꾼 꾼둑 둑슨 슨몽 몽고주름 늠균
  - 름 L | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠급 급수꾼 꾼둑 둑슨 슨몽 몽고주름
  - 몽 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠급 급수꾼 꾼둑 둑슨 슨몽
  - 슨 L | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠급 급수꾼 꾼둑 둑슨
  - 둑 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠급 급수꾼 꾼둑
  - 꾼 L | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠급 급수꾼
  - 급 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠급

## c_P3part
- proves: board {벚,사}, P3 = 면벚 벚꽃잎 잎덧거름 늠름 늠균: after 균핵균 every A reply except 균현 = W for B; after 균현 현폄: 폄격, 폄척 = W for B; after 폄칭 칭안현: all replies except 현벽 현윤 현척 현촉; after 현윤 윤멸: all except 멸균 멸칭
- boxes 58117, queries 32 (W 32, L 0), checked with vchkw + certw.py (worlds)
- sha256 of the unpacked .cert: dba41f86885699db172cf088845c919bd3e859e3f781fe9689e279c0fae0f8b1
  - 륜 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균륜
  - 척 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄척
  - 락 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균락
  - 학 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균류학
  - 륜 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균륜
  - 청 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균역청
  - 빛 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균질빛
  - 탁 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균탁
  - 핵 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균핵
  - 형 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균형형
  - 격 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄격
  - 척 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄척
  - 격 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현격
  - 면 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현경면
  - 곤 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현곤
  - 급 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현금급
  - 형 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현모양처형
  - 몽 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현몽
  - 빙 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현빙
  - 삭 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현삭
  - 핵 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현상핵
  - 뚝 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현수말뚝
  - 락 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현수무비락
  - 운 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현운
  - 학 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현지상학
  - 읍 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현풍읍
  - 획 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현행계획
  - 험 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현험
  - 휴 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현휴
  - 뉘 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현윤 윤멸 멸뉘
  - 몽 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현윤 윤멸 멸몽
  - 냐 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현윤 윤멸 멸치저냐

## c_mc
- proves: NEW (skeptic run): P3 + 균핵균 균현 현폄 폄칭 칭안현 현윤 윤멸 멸칭, B at 칭 = W
- boxes 11205, queries 1 (W 1, L 0), checked with vchkw + certw.py (worlds)
- sha256 of the unpacked .cert: f9a598a7fdd75819a357d356fd0290b6b8e73a67a034168926b598151c988f7f
  - 칭 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현윤 윤멸 멸칭

## c_q_hyeoncheok
- proves: NEW (skeptic run): P3 + 균핵균 균현 현폄 폄칭 칭안현 현척, B at 척 = W
- boxes 18904, queries 1 (W 1, L 0), checked with vchkw + certw.py (worlds)
- sha256 of the unpacked .cert: 5a99b43919b1c3bea79ee5a8711d221ee82f66aa3d3bd2f67e1be7991e0e03c9
  - 척 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현척

## w1
- proves: 톱톱 used: Q1(험)=W, Q2(험)=W, {객긍} {객혜} {객쟁} @P1(험)=L
- boxes 10616, queries 174 (W 89, L 85), checked with vchkE + cert.py with rule E
- sha256 of the unpacked .cert: af5d5f2031770f1425ab4c853667911ecda1e51d2b9704048053f8879238eef8
- all queries: see .q; games at 면 without other used words: none

## w2
- proves: 톱톱 used: {객,긍,쟁}=L and parts of the other 객-triples
- boxes 11693, queries 64 (W 31, L 33), checked with vchkE + cert.py with rule E
- sha256 of the unpacked .cert: 8d390b92dedc9a6927bfd77e631daca9ea06aaa235d81063d63c2127c11efa38
- all queries: see .q; games at 면 without other used words: none

## w3
- proves: 톱톱 used: {객,쟁,혜}=L
- boxes 4562, queries 24 (W 11, L 13), checked with vchkE + cert.py with rule E
- sha256 of the unpacked .cert: 9bf7a425f65fbc6573ab589b052dceb6807bebe085ee396790fa2aa833d80430
  - 면 L | first words left: 쟁,혜 | other used words: 둑슨 슨몽 몽탄면 꾼둑 객꾼 톱톱
  - 몽 W | first words left: 쟁,혜 | other used words: 톱톱 객꾼 꾼둑 둑슨 슨몽
  - 슨 L | first words left: 쟁,혜 | other used words: 톱톱 객꾼 꾼둑 둑슨
  - 둑 W | first words left: 쟁,혜 | other used words: 톱톱 객꾼 꾼둑
  - 꾼 L | first words left: 쟁,혜 | other used words: 톱톱 객꾼
  - 객 W | first words left: 쟁,혜 | other used words: 톱톱
  - 면 L | first words left: 혜,객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 쟁기꾼 톱톱
  - 몽 W | first words left: 혜,객 | other used words: 톱톱 쟁기꾼 꾼둑 둑슨 슨몽
  - 슨 L | first words left: 혜,객 | other used words: 톱톱 쟁기꾼 꾼둑 둑슨
  - 둑 W | first words left: 혜,객 | other used words: 톱톱 쟁기꾼 꾼둑
  - 꾼 L | first words left: 혜,객 | other used words: 톱톱 쟁기꾼
  - 쟁 W | first words left: 혜,객 | other used words: 톱톱
  - 면 L | first words left: 쟁,객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 혜휼 휼방지쟁 쟁기꾼 톱톱
  - 몽 W | first words left: 쟁,객 | other used words: 톱톱 혜휼 휼방지쟁 쟁기꾼 꾼둑 둑슨 슨몽
  - 슨 L | first words left: 쟁,객 | other used words: 톱톱 혜휼 휼방지쟁 쟁기꾼 꾼둑 둑슨
  - 둑 W | first words left: 쟁,객 | other used words: 톱톱 혜휼 휼방지쟁 쟁기꾼 꾼둑
  - 꾼 L | first words left: 쟁,객 | other used words: 톱톱 혜휼 휼방지쟁 쟁기꾼
  - 쟁 W | first words left: 쟁,객 | other used words: 톱톱 혜휼 휼방지쟁
  - 휼 L | first words left: 쟁,객 | other used words: 톱톱 혜휼
  - 면 L | first words left: 쟁,객 | other used words: 혜휼 휼형 형성면 톱톱
  - 형 W | first words left: 쟁,객 | other used words: 톱톱 혜휼 휼형
  - 휼 L | first words left: 쟁,객 | other used words: 톱톱 혜휼
  - 혜 W | first words left: 쟁,객 | other used words: 톱톱
  - 면 L | first words left: 쟁,혜,객 | other used words: 톱톱

## wt
- proves: {객긍}@P1(험)=L on 름/톱; with 톱톱 used Q1=Q2=W and pair L on 름/톱, 급균쩍/톱, 급균쩍름/톱, 름/험기톱락
- boxes 3426, queries 36 (W 25, L 11), checked with vchkE + cert.py with rule E
- sha256 of the unpacked .cert: b1280abbfbc1e63239dd0e14079a1f4af37c3bdd4557859adbad813e6f23bdea
  - 면 L | first words left: 긍,객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 늠급 늠균 늠쩍 틀시험 틀기름 틀가락
  - 객 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 틀시험 틀기름 틀가락 톱톱
  - 객 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 틀시험 틀기름 틀가락 톱톱 균핵균
  - 면 L | first words left: 긍,객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 늠급 늠균 늠쩍 틀시험 틀기름 틀가락 톱톱
  - 꾼 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 틀시험 틀기름 틀가락 톱톱 객꾼
  - 몽 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 틀시험 틀기름 틀가락 톱톱 객몽
  - 형 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 틀시험 틀기름 틀가락 톱톱 객체형
  - 회 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 틀시험 틀기름 틀가락 톱톱 객회
  - 객 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠름 틀시험 틀기름 틀가락 톱톱
  - 객 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠름 틀시험 틀기름 틀가락 톱톱 균핵균
  - 면 L | first words left: 긍,객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 늠름 틀시험 틀기름 틀가락 톱톱
  - 꾼 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠름 틀시험 틀기름 틀가락 톱톱 객꾼
  - 몽 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠름 틀시험 틀기름 틀가락 톱톱 객몽
  - 형 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠름 틀시험 틀기름 틀가락 톱톱 객체형
  - 회 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠름 틀시험 틀기름 틀가락 톱톱 객회
  - 객 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 틀시험 틀기름 틀가락 톱톱
  - 객 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 틀시험 틀기름 틀가락 톱톱 균핵균
  - 면 L | first words left: 긍,객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 틀시험 틀기름 틀가락 톱톱
  - 꾼 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 틀시험 틀기름 틀가락 톱톱 객꾼
  - 몽 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 틀시험 틀기름 틀가락 톱톱 객몽
  - 형 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 틀시험 틀기름 틀가락 톱톱 객체형
  - 회 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 틀시험 틀기름 틀가락 톱톱 객회
  - 면 L | first words left: 긍,객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 늠급 늠균 늠쩍 틀시험 틀기름 틀톱 톱톱
  - 객 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 톱톱
  - 객 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 톱톱 균핵균
  - 면 L | first words left: 긍,객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 늠급 늠균 늠쩍 톱톱
  - 꾼 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 톱톱 객꾼
  - 몽 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 톱톱 객몽
  - 형 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 톱톱 객체형
  - 회 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 톱톱 객회
  - 객 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 톱톱
  - 객 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 톱톱 균핵균
  - 꾼 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 톱톱 객꾼
  - 몽 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 톱톱 객몽
  - 형 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 톱톱 객체형
  - 회 W | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 톱톱 객회

## chf
- proves: in every triple {첩,a,b} the first move 면역첩 loses (B at 첩 = W)
- boxes 2299, queries 28 (W 28, L 0), checked with vchkE + cert.py with rule E
- sha256 of the unpacked .cert: 9372468e0bb052b9f30d4a1a397ec1c08977f16f4abefdd058be7a10ade442f1
  - 첩 W | first words left: 긍 | other used words: -
  - 첩 W | first words left: 억 | other used words: -
  - 첩 W | first words left: 쟁 | other used words: -
  - 첩 W | first words left: 험 | other used words: -
  - 첩 W | first words left: 혜 | other used words: -
  - 첩 W | first words left: 객 | other used words: -
  - 첩 W | first words left: 착 | other used words: -
  - 첩 W | first words left: 긍,억 | other used words: -
  - 첩 W | first words left: 긍,쟁 | other used words: -
  - 첩 W | first words left: 긍,험 | other used words: -
  - 첩 W | first words left: 긍,혜 | other used words: -
  - 첩 W | first words left: 긍,객 | other used words: -
  - 첩 W | first words left: 긍,착 | other used words: -
  - 첩 W | first words left: 억,쟁 | other used words: -
  - 첩 W | first words left: 억,험 | other used words: -
  - 첩 W | first words left: 억,혜 | other used words: -
  - 첩 W | first words left: 억,객 | other used words: -
  - 첩 W | first words left: 억,착 | other used words: -
  - 첩 W | first words left: 쟁,험 | other used words: -
  - 첩 W | first words left: 쟁,혜 | other used words: -
  - 첩 W | first words left: 쟁,객 | other used words: -
  - 첩 W | first words left: 쟁,착 | other used words: -
  - 첩 W | first words left: 험,혜 | other used words: -
  - 첩 W | first words left: 험,객 | other used words: -
  - 첩 W | first words left: 험,착 | other used words: -
  - 첩 W | first words left: 혜,객 | other used words: -
  - 첩 W | first words left: 착,혜 | other used words: -
  - 첩 W | first words left: 착,객 | other used words: -

## xl2_22682
- proves: refutations of the side moves of A in {첩,y}@P1(z)
- boxes 2077, queries 3394 (W 3394, L 0), checked with vchkE + cert.py with rule E
- sha256 of the unpacked .cert: d9ed7cd6849425e0f67d3f0b8ae871183b234e1777068e0776a78642afadc9ea
- all queries: see .q; games at 면 without other used words: none

## tr_24508
- proves: 18 open triples containing 억 or 첩 with 꽝꽝 used =L; 13-14 of them with 균탁 or 탁객 used
- boxes 8174, queries 877 (W 424, L 453), checked with vchkE + cert.py with rule E
- sha256 of the unpacked .cert: ed09b55e6082cda1a29be27f29e195e43fe865476adccf6f61368c59d75fed87
- all queries: see .q; games at 면 without other used words: none

## tr_26137
- proves: 객긍험 객혜험 객쟁험 객긍쟁 객쟁혜 with 꽝꽝, 늠름 or 뚱보균 used =L
- boxes 6387, queries 345 (W 159, L 186), checked with vchkE + cert.py with rule E
- sha256 of the unpacked .cert: 597e9dcde22d4b3c49ad5ff5a1170175b6901c8269b5d2740108ebb4ac03132b
- all queries: see .q; games at 면 without other used words: none

## tr_23958
- proves: 객긍험 객혜험 with 볕뉘 춤알못 겅뚱 첩첩 탁객 꾼둑꾼둑 or 꽝꽝 used =L
- boxes 3018, queries 336 (W 154, L 182), checked with vchkE + cert.py with rule E
- sha256 of the unpacked .cert: d92db96313ba817672cfe75ffcdf175a7dd57b61e602d5013962be55b8b5771d
- all queries: see .q; games at 면 without other used words: none

## tr_24473
- proves: 객긍험 with 뜻밖 used =L
- boxes 355, queries 53 (W 25, L 28), checked with vchkE + cert.py with rule E
- sha256 of the unpacked .cert: ad1d8c5b898e953ae9e7973c6ecc9c53ff97659bcbad7830c0f8bc14cdd1f1b6
- all queries: see .q; games at 면 without other used words: none

## lad1_험_32487
- proves: Q1(험)=L on 9 boards without 늠름, up to 급균쩍/험기
- boxes 4694, queries 9 (W 0, L 9), checked with vchk + cert.py
- sha256 of the unpacked .cert: 7ac15fd24355c0ecb5a1f497072db9ab94a8c997ab56bea6308d2b3ffd752164
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 늠름 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠균 늠쩍 늠름 틀시험 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠름 틀시험 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠쩍 늠름 틀시험 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠균 늠름 틀시험 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠쩍 늠름 틀시험 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠름 틀시험 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠름 틀시험 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠름 틀톱 틀가락

## l4_1험_8096
- proves: Q1(험)=L on the same boards and on 름/톱 with 쌈발톱 used
- boxes 2502, queries 10 (W 0, L 10), checked with vchkE + cert.py with rule E
- sha256 of the unpacked .cert: 60a640983ae2e47808a3f83846fba121a5952e51229a54d7991569cadd9d8f7b
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 늠름 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠균 늠쩍 늠름 틀시험 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠름 틀시험 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠쩍 늠름 틀시험 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠균 늠름 틀시험 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠쩍 늠름 틀시험 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠름 틀시험 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠름 틀시험 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠름 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 둑슨 슨몽 몽탄면 꾼둑 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 틀시험 틀기름 틀가락 쌈발톱

## k23
- proves: independent re-solution: all 25 triples with 객 or 첩 from {긍 억 첩 쟁 험 혜 객} (the 23 open ones and 긍혜객, 긍혜첩) with 꽝꽝 used =L
- boxes 4505, queries 53 (W 0, L 53), checked with vchk (no rule E, core solver)
- sha256 of the unpacked .cert: 000344dbdc6f622a4faec7c3e64e4b1ebcbda52fafbe241a22fc16a1c5988d61
- all queries: see .q; games at 면 without other used words: none

## k13
- proves: 14 triples with 균탁 used =L and with 탁객 used =L (첩억객 with 탁객 is new)
- boxes 7803, queries 84 (W 0, L 84), checked with vchk (no rule E, core solver)
- sha256 of the unpacked .cert: a2a67a4b76efec2778a0e77e16b35bda0c6a876e18609bc309a3af5330ecc0b6
- all queries: see .q; games at 면 without other used words: none

## k5
- proves: 객긍험 객혜험 객쟁험 객긍쟁 객쟁혜 with 늠름 used and with 뚱보균 used =L
- boxes 10115, queries 74 (W 0, L 74), checked with vchk (no rule E, core solver)
- sha256 of the unpacked .cert: 5b2529602b14e4bc2fb0563f5a7b491fb7b73583e379e93bcb0f81654fc2df9e
- all queries: see .q; games at 면 without other used words: none

## ktt
- proves: 톱톱 used: Q1(험)=Q2(험)=W, {객긍} {객혜} {객쟁} @P1(험)=L, {객긍쟁} {객쟁혜}=L
- boxes 12393, queries 50 (W 3, L 47), checked with vchk (no rule E, core solver)
- sha256 of the unpacked .cert: f2b423bc557ada94dc79e87f54bcd781f40b632583e239ab0377d4a65b12be61
- all queries: see .q; games at 면 without other used words: none

## misc
- proves: {긍험}@P1(객) {객험}@P1(각 z) {객험}+긍휼 휼형 형성면 =L; 첩첩 refutes 면역첩 (21 triples); standard replies after the gate for all 20 three-word games; one-word switches of {객긍}@P1(험) (19 words) and {첩억}@P1(험) (10 words) =L; 객객 / 첩첩 switches =W
- boxes 77762, queries 149 (W 4, L 145), checked with vchk (no rule E, core solver)
- sha256 of the unpacked .cert: 95724f859880d523a1f806ff33171e3243f7c8b98177a1f078eb6e9275c594fb
- all queries: see .q; games at 면 without other used words: none

## rt
- proves: route 면긍 긍휼 휼방지쟁 쟁봉틀 in {객긍}@P1(험), full board: 틀가락 틀시험 lose; after 틀기름 늠름: 늠급 늠쩍 lose; 휼형 형성면 = L for A
- boxes 54, queries 7 (W 6, L 1), checked with vchk (no rule E, core solver)
- sha256 of the unpacked .cert: ef0d78bd36c461015093562490601de6c76b23b984dac42d566bfc90a492c0cf
  - 면 L | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼형 형성면
  - 락 W | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁봉틀 틀가락
  - 험 W | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁봉틀 틀시험
  - 급 W | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁봉틀 틀기름 늠름 늠급
  - 쩍 W | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁봉틀 틀기름 늠름 늠쩍
  - 형 W | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁봉틀 틀톱 톱니형
  - 운 W | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁봉틀 틀톱 톱다운

## g험
- proves: Q1(험)=L on 89 and Q2(험)=L on 90 of the 256 sub-boards (늠-words / 틀-words kept)
- boxes 45547, queries 179 (W 0, L 179), checked with vchk (no rule E, core solver)
- sha256 of the unpacked .cert: cb7e1ea643d00c341f1f081759cf7a3715e05283ca633a8d5f7791bb6640bd17
- all queries: see .q; games at 면 without other used words: none

## h험
- proves: Q1(험)=Q2(험)=L on the boards / , /험 , /험기톱락 , 급균쩍름/ , 급균쩍름/험 , 름/
- boxes 4310, queries 12 (W 0, L 12), checked with vchk (no rule E, core solver)
- sha256 of the unpacked .cert: 9f921253b38ed5f84e1d649fd53ecf1356e395d1cba4667ce54f55f050a3edae
  - 객 L | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 늠름 틀시험 틀기름 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 균핵균 늠급 늠균 늠쩍 늠름 틀시험 틀기름 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 늠름 틀기름 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 균핵균 늠급 늠균 늠쩍 늠름 틀기름 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 늠름
  - 객 L | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 균핵균 늠급 늠균 늠쩍 늠름
  - 객 L | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 틀시험 틀기름 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 균핵균 틀시험 틀기름 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 틀기름 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 균핵균 틀기름 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 늠급 늠균 늠쩍 틀시험 틀기름 틀톱 틀가락
  - 객 L | first words left: 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객 균핵균 늠급 늠균 늠쩍 틀시험 틀기름 틀톱 틀가락

## z객
- proves: {첩,억}@P1(객) and @P1(험): every side move of A on the line 면억 억탁 탁객 객객 객첩 첩첩 loses; four replies at the end E1 open
- boxes 1568, queries 39 (W 39, L 0), checked with vchk (no rule E, core solver)
- sha256 of the unpacked .cert: 94a63673a6e6ba011b0c6f5c9fe29dc9069833b2235e9a0b227114915e5bdde8
  - 첩 W | first words left: 억 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼
  - 갱 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁갱
  - 급 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁급
  - 덕 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁덕
  - 규 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁발규
  - 락 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁자볼락
  - 형 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁자형
  - 회 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁족회
  - 꾼 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁주꾼
  - 효 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁효
  - 격 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁객 객객 객격
  - 몽 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁객 객객 객몽
  - 락 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁객 객객 객숟가락
  - 죽 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁객 객객 객죽
  - 창 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁객 객객 객창
  - 형 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁객 객객 객체형
  - 춘 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁객 객객 객춘
  - 현 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁객 객객 객현
  - 회 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 객꾼 억탁 탁객 객객 객회
  - 첩 W | first words left: 억 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼
  - 갱 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁갱
  - 급 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁급
  - 덕 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁덕
  - 규 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁발규
  - 락 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁자볼락
  - 형 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁자형
  - 회 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁족회
  - 꾼 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁주꾼
  - 효 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁효
  - 격 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁객 객객 객격
  - 꾼 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁객 객객 객꾼
  - 몽 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁객 객객 객몽
  - 락 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁객 객객 객숟가락
  - 죽 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁객 객객 객죽
  - 창 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁객 객객 객창
  - 형 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁객 객객 객체형
  - 춘 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁객 객객 객춘
  - 현 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁객 객객 객현
  - 회 W | first words left: 첩 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 억탁 탁객 객객 객회

## c_q_hyeonbyeok
- proves: NEW (skeptic run): P3 + 균핵균 균현 현폄 폄칭 칭안현 현벽 (twins 현상벽 현수벽), B at 벽 = W
- boxes 12926, queries 1 (W 1, L 0), checked with vchkw + certw.py (worlds)
- sha256 of the unpacked .cert: e15fbe8a40b7917d81105ebaa0e96d342ec85d445b098fa7a151859ae1e53a0f
  - 벽 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠균 균핵균 균현 현폄 폄칭 칭안현 현벽

## one8
- proves: NEW: with 꾼둑 used from the start (꾼둑꾼둑 free) all 255 nonempty subsets of {긍 억 쟁 험 혜 착 객 첩} are L; also with both used
- boxes 297, queries 510 (W 0, L 510), checked with vchk (no rule E, core solver)
- sha256 of the unpacked .cert: 4db806e4154c308f05b33a1f2627951c24eb2d550df13a19e702cf1e140c5f06
- all queries: see .q; games at 면 without other used words: none

## one12
- proves: NEW: with 꾼둑 used from the start, first words from {긍 억 쟁 험 혜 착 객 첩 겅 대칭 벚 사}: 12/12 singles, 64/66 pairs and 200/220 triples are L; the open ones are exactly those containing {겅,대칭} or {벚,사} (the four triples inside {겅 대칭 벚 사} included)
- boxes 137336, queries 563 (W 0, L 563), checked with vchk (no rule E, core solver)
- sha256 of the unpacked .cert: cdc9bb064fe906d3c2809866eb5d69b5f8d7f3c97a3d597e1e24d65219b2a2ba
- all queries: see .q; games at 면 without other used words: none

## one8K
- proves: NEW: with the single word 꽝꽝 used from the start (nothing else) all 255 nonempty subsets of {긍 억 쟁 험 혜 착 객 첩} are L, including the six-word game, {긍억쟁험혜} and all eight; same with 꽝꽝+꾼둑꾼둑 used
- boxes 118199, queries 510 (W 0, L 510), checked with vchk (no rule E, core solver)
- sha256 of the unpacked .cert: 91450498537bb105f69f56bd3acfe56f5927a80d8a6ba064611b4d40f0b24cf8
- all queries: see .q; games at 면 without other used words: none

## swi
- proves: NEW: why 꽝꽝 matters: after the gate was used once by z (z in 긍 억 쟁 험 혜 객) and with 꽝꽝 used, for every subset X of the other seven words: 꾼 = L, and after 꾼둑꾼둑 둑지꽝 꽝쇄 the receiver of 쇄 = W. So any reply ..꾼 wins at once
- boxes 56286, queries 1536 (W 768, L 768), checked with vchk (no rule E, core solver)
- sha256 of the unpacked .cert: 9901dee2d3dcf2744a0afeed9d2a2268d9178d0cbd5db33b9ed1ceaef0153694
- all queries: see .q; games at 면 without other used words: none

## one12K
- proves: NEW: with 꽝꽝 used from the start, 12 first words {긍 억 쟁 험 혜 착 객 첩 겅 대칭 벚 사}: 12/12 singles, 60/66 pairs, 166/220 triples are L (rest open at short limits; the open pairs are the six pairs of {겅 대칭 벚 사})
- boxes 60895, queries 492 (W 0, L 492), checked with vchk (no rule E, core solver)
- sha256 of the unpacked .cert: fca50efa9ed055d19c2c6131157f8b22556174586116c6308ad87079ecc3ccc6
- all queries: see .q; games at 면 without other used words: none

## red2
- proves: board {벚,사}: every side branch before P1-P4 is decided, so {벚,사} is L if and only if P1=P2=P3=P4=W
- boxes 92, queries 14 (W 14, L 0), checked with vchk (no rule E, core solver)
- sha256 of the unpacked .cert: a3f3ff4f2515688d6c2605088b1029bb36c5cf0e3d8fd66edc47d629fbce9fae
  - 밑 W | first words left: 사 | other used words: 벚꽃잎 잎밑
  - 삭 W | first words left: 사 | other used words: 벚꽃잎 잎삭
  - 락 W | first words left: 사 | other used words: 벚꽃잎 잎숟가락
  - 욱 W | first words left: 사 | other used words: 벚꽃잎 잎자욱
  - 늬 W | first words left: 사 | other used words: 벚꽃잎 잎점무늬
  - 혀 W | first words left: 사 | other used words: 벚꽃잎 잎혀
  - 균 W | first words left: 벚 | other used words: 늠균
  - 급 W | first words left: 벚 | other used words: 늠급
  - 쩍 W | first words left: 벚 | other used words: 늠쩍
  - 쩍 W | first words left: 벚 | other used words: 늠름 늠쩍
  - 균 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠균
  - 급 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠급
  - 쩍 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠쩍
  - 쩍 W | first words left: 사 | other used words: 벚꽃잎 잎덧거름 늠름 늠쩍

