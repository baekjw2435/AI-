# Certificates kept by r8_aud (skeptic), 2026-12-22

Format: NAME.cert.xz = boxes; NAME.q = the proved statements in words: `SYLLABLE W|L used words...`, W/L = the RECEIVER of the syllable wins/loses, the listed words are the only used ones. groups.grp / syllables.syl belong to every certificate (s6l has its own s6l.grp and S_dict.txt).
Dictionary dict.txt: 2,276 words, sha256 ac3c05d8d4b9ff7798c2b2113a2768e8d6b41c41e1fe037a166c42442cd24ef8
Check everything: `./verify.sh` (or `./verify.sh NAME`). vchk.cpp = r5_chk/vchk.cpp unmodified. P3n P1m b1 b2 need vchkw.cpp with worlds.txt (proof of the tables: WORLDS_PROOF.txt, not re-proved in this stage). Second checker: lazy.py + cert.py (`python3 lazy.py NAME 0 1 "" ""` in a directory with NAME.cert NAME.grp NAME.syl NAME.q).
"first words free" lists what is still unused among the 17 first words; E = {착 억 쟁 험 긍 혜 객 첩}, R = {흉 벨벳 플란넬 후란넬 절정쟁}.

## P1m
- proves: board {벚,사}, P1 (15 other first words + 면사포구름 늠름 늠균 used, B at 균): open first moves 균핵균 균륜 균현, 7 others lose; after 균핵균 open 균륜 균현. P1 itself is undecided.
- boxes 31392 ok 31392 fail 0 : closure 599 door 309 loop 57 move 20573 world W1 124 world W1c 1372 world W2 8248 world W2o 110; queries 1205 proved 1205 (W 1204 L 1) ALL PROVED; checker vchkw exit code 0
- second checker (cert.py/lazy.py): not run in this stage
- queries 1205 (W 1204, L 1); syllables 형75 락71 면64 학59 격51 삭49 탁42 운41
- sha256 unpacked .cert: 87189acb5983dfdf3b1795fb2ab0e1cb9c52ce1361fa33912a47028f3e9047a2
- sha256 .cert.xz: 88e9166c41aa1454ee1cec0a9e793ba5eaf5e3cec1de2bd64a63c37be2226885

## P3n
- proves: board {벚,사}, P3 (15 other first words + 면벚 벚꽃잎 잎덧거름 늠름 늠균 used, B at 균): 7 of 10 first moves of B lose (open 균핵균 균륜 균현); after 균핵균 7 of 9 replies of A lose (open 균륜 균현); after 균현 19 of 22 lose for B (open 현폄 현촉 현윤); 폄척, 폄격 lose for A; 4 of 8 at 칭 lose for B; after 칭안현 19 of 21 lose for A (open 현촉 현윤). P3 itself is undecided.
- boxes 69663 ok 69663 fail 0 : closure 1081 door 1104 loop 168 move 47895 world W3 226 world W3b 14162 world W3c 5027; queries 601 proved 601 (W 583 L 18) ALL PROVED; checker vchkw exit code 0
- second checker (cert.py/lazy.py): not run in this stage
- queries 601 (W 583, L 18); syllables 락43 면31 형30 학28 삭27 격21 탁19 읍19
- sha256 unpacked .cert: d947dc0ca1805f1c16fc66c4c1804cf3fa145288bdd8fdebe439738b97507354
- sha256 .cert.xz: 788c7936ea9aae64feffd3a48c21d53f7ff0e31c8530e29d85a5d4b0e0a913ec

## all17_k2
- proves: MAIN. Both 꾼둑 and 꾼둑꾼둑 used, nothing else used, all 17 first words free: 면 = L (A loses). Also six smaller sets of first words (listed).
- boxes 510404 ok 510404 fail 0 : closure 105335 door 114466 loop 10718 move 279885; queries 7 proved 7 (W 0 L 7) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes, 3 shards of lazy.py run by the main researcher (170135+170135+170134 boxes; logs me/big/shard)
- queries 7 (W 0, L 7); syllables 면7
- sha256 unpacked .cert: dd29122ba0936187de22400ee23a0c3717e72ffde3b4e6fd2c60d48550855336
- sha256 .cert.xz: 55218cf71719e2c213a6a4438138a59ce0751fede683e60be5b0647041f311cd
  - 면 L | first words free (13): all except 겅 대칭 벚 사 | other used words: 꾼둑 꾼둑꾼둑
  - 면 L | first words free (15): all except 벚 사 | other used words: 꾼둑 꾼둑꾼둑
  - 면 L | first words free (15): all except 겅 대칭 | other used words: 꾼둑 꾼둑꾼둑
  - 면 L | first words free (16): all except 대칭 | other used words: 꾼둑 꾼둑꾼둑
  - 면 L | first words free (16): all except 겅 | other used words: 꾼둑 꾼둑꾼둑
  - 면 L | first words free (16): all except 사 | other used words: 꾼둑 꾼둑꾼둑
  - 면 L | first words free (17): all 17 | other used words: 꾼둑 꾼둑꾼둑

## b1
- proves: P3 line ... 칭안현 현척: B at 척 = W and its sub-positions.
- boxes 43521 ok 43521 fail 0 : closure 516 door 736 loop 48 move 29224 world W3 912 world W3b 10886 world W3c 1199; queries 480 proved 480 (W 428 L 52) ALL PROVED; checker vchkw exit code 0
- second checker (cert.py/lazy.py): not run in this stage
- queries 480 (W 428, L 52); syllables 촉25 형23 덕23 락22 춘20 벽18 욱17 삭16
- sha256 unpacked .cert: fd0896de9caae03042c9aa059d617609adcf6932efb21bc833eb5643e294f300
- sha256 .cert.xz: 8de057b993fb170097184f33bf37c50b448f55d756f4f72ac4e8f96a5020973c

## b2
- proves: P3 line ... 칭안현 현벽: B at 벽 = W and its sub-positions.
- boxes 31174 ok 31174 fail 0 : closure 404 door 390 loop 39 move 21197 world W3 589 world W3b 7641 world W3c 914; queries 377 proved 377 (W 324 L 53) ALL PROVED; checker vchkw exit code 0
- second checker (cert.py/lazy.py): not run in this stage
- queries 377 (W 324, L 53); syllables 형23 촉22 덕20 면15 욱14 깃13 삭13 향12
- sha256 unpacked .cert: ab94806f8bd7e677613a15ad69caa7c9a65b83d793063520faf47fb8415c56ec
- sha256 .cert.xz: 98266e93e141e4c584aa9442e3308c97ea3ca44b9b9a070bb09ded42487241d5

## c56a
- proves: real board, nothing used: the five 5-word games with 착 {긍억쟁혜착} {긍억험혜착} {긍쟁험혜착} {긍억쟁험착} {억쟁험혜착} = L; all 15 four-word and all 20 three-word games of {긍 억 쟁 험 착 혜} = L; post-gate parts. (re-counted from the .q file)
- boxes 152427 ok 152427 fail 0 : closure 16600 door 13711 loop 2765 move 119351; queries 285 proved 285 (W 0 L 285) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): not run in this stage
- queries 285 (W 0, L 285); syllables 면285
- sha256 unpacked .cert: 7bb08d237a210f46bdae5abce56ae958906f26dfab596253efe4759a6a3737b8
- sha256 .cert.xz: 68886457a8d3f831a1680ed87a731fa7c5c98b637d4024814e46b2f7316d3168

## c5s
- proves: post-gate and reserve games: {억,쟁,험,혜} after 긍휼 휼방지쟁 쟁기꾼 꾼둑 둑슨 슨몽 몽탄면 = L; {긍,억,쟁,험} after 혜휼 + gate = L; the same two after 긍휼/혜휼 휼형 형성면 = L. These refute the first words 긍 and 혜 in {긍억쟁험혜}.
- boxes 385354 ok 385354 fail 0 : closure 35379 door 35068 loop 11256 move 303651; queries 221 proved 221 (W 20 L 201) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): not run in this stage
- queries 221 (W 20, L 201); syllables 면210 휼5 듯2 볕2 럼2
- sha256 unpacked .cert: edbc0b4679b29ce9676aa4744831b6cbe749a1f43f3f5620f46e008c8433c121
- sha256 .cert.xz: adcdb7f2ffbc45c5b78458dccdd4a2c2f5d0de4ccfc79066cc660f47fdfed255

## cpair
- proves: pairs of {겅 대칭 벚 사}: both 꾼둑 words used: all six pairs L; one of them used: {겅벚} {겅사} {대칭벚} {대칭사} L (re-counted); singles 겅 대칭 벚 사 = L also with nothing used.
- boxes 31654 ok 31654 fail 0 : closure 3434 door 6342 loop 394 move 21484; queries 184 proved 184 (W 114 L 70) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): not run in this stage
- queries 184 (W 114, L 70); syllables 면184
- sha256 unpacked .cert: f591ea6ad03f7d2809d276e58c1baed6ee11b498a89920fc20de0370a6e34c59
- sha256 .cert.xz: 6af5230d7bc1b84c8397ea2bdb47977dd943fad5b30da97ddaa8c80f5556d9bb

## ct3
- proves: real board: all 28 pairs of E = L and 33 triples of E = L (re-counted), some with gate words used.
- boxes 5431 ok 5431 fail 0 : closure 359 door 340 loop 187 move 4545; queries 200 proved 200 (W 0 L 200) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): not run in this stage
- queries 200 (W 0, L 200); syllables 면200
- sha256 unpacked .cert: 92485ad0adc2c9b42aabfe2469d05d65e1a9047e2a663af98971acec8fcbbf08
- sha256 .cert.xz: 76d97b78580207e49b6945bc6ae275a67f74de961b4cf641dde2fa868185f83b

## hy
- proves: both 꾼둑 used, all first words free: after 면흉 the replies 흉학 and 흉부외과학 lose for B as well (학 = W), plus 122 solved positions at 면 met on the way. Still open at 흉: 흉흉, 흉형, 흉곽 (one of them wins by the loop lemma).
- boxes 436948 ok 436948 fail 0 : closure 91891 door 91190 loop 7426 move 246441; queries 124 proved 124 (W 13 L 111) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): not run in this stage
- queries 124 (W 13, L 111); syllables 면122 학2
- sha256 unpacked .cert: 40df390da5ceff087a706f50f7e9e8455f742d8dafda15f401cdd646cc7c06fb
- sha256 .cert.xz: 2f8d3f342fd343b8c05b5c5f614c18e8792b7c06b4e344579eca715bd6fd5aae

## k1_15
- proves: ONLY 꾼둑 used (one twin left): 면 = L for E+R, E+R+one of {겅 대칭 벚 사}, and E+R+{겅,벚}, {겅,사}, {대칭,벚}.
- boxes 48784 ok 48784 fail 0 : closure 157 door 2071 loop 37 move 46519; queries 8 proved 8 (W 0 L 8) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (48784 boxes)
- queries 8 (W 0, L 8); syllables 면8
- sha256 unpacked .cert: 9fc3159cbe868929611de9f564b0276059e1049b8e3384443ac286ab0de697a1
- sha256 .cert.xz: ef95cccf43071a68ce63af6969bb306a738507c1ed48b2645b709d6990f2ab5a
  - 면 L | first words free (13): all except 겅 대칭 벚 사 | other used words: 꾼둑
  - 면 L | first words free (14): all except 대칭 벚 사 | other used words: 꾼둑
  - 면 L | first words free (14): all except 겅 벚 사 | other used words: 꾼둑
  - 면 L | first words free (14): all except 겅 대칭 사 | other used words: 꾼둑
  - 면 L | first words free (14): all except 겅 대칭 벚 | other used words: 꾼둑
  - 면 L | first words free (15): all except 대칭 사 | other used words: 꾼둑
  - 면 L | first words free (15): all except 대칭 벚 | other used words: 꾼둑
  - 면 L | first words free (15): all except 겅 사 | other used words: 꾼둑

## k2_16
- proves: subset of all17_k2 made earlier (13-16 first words, both 꾼둑 words used), all 면 = L. Kept as a smaller certificate; not needed for the main claim.
- boxes 209792 ok 209792 fail 0 : closure 42368 door 48764 loop 4326 move 114334; queries 6 proved 6 (W 0 L 6) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): not run in this stage
- queries 6 (W 0, L 6); syllables 면6
- sha256 unpacked .cert: 49fd394b8cf8aa1620b1dbb55a2b919e2c98a0527d2b269e912e07b0a775c7d1
- sha256 .cert.xz: d86f0c0ff9f2153cbd6854aab8c4b7610c6a43765b3208b27a8ff803db1605d7
  - 면 L | first words free (13): all except 겅 대칭 벚 사 | other used words: 꾼둑 꾼둑꾼둑
  - 면 L | first words free (15): all except 벚 사 | other used words: 꾼둑 꾼둑꾼둑
  - 면 L | first words free (15): all except 겅 대칭 | other used words: 꾼둑 꾼둑꾼둑
  - 면 L | first words free (16): all except 대칭 | other used words: 꾼둑 꾼둑꾼둑
  - 면 L | first words free (16): all except 겅 | other used words: 꾼둑 꾼둑꾼둑
  - 면 L | first words free (16): all except 사 | other used words: 꾼둑 꾼둑꾼둑

## kA
- proves: REAL board (nothing pre-used; the r7_ker report wrongly says "one 꾼둑 used"), first words {겅,벚}: 547 refuted moves (all W for the next receiver, 10 of them with a 꾼둑 word played). The pair is NOT decided by this file. (With one 꾼둑 word used the pair is L: see cpair.)
- boxes 5232 ok 5232 fail 0 : closure 411 door 532 loop 45 move 4244; queries 547 proved 547 (W 547 L 0) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (5232 boxes)
- queries 547 (W 547, L 0); syllables 형55 면54 학43 삭32 회32 운29 규23 행20
- sha256 unpacked .cert: 43c6875b7f5a25e10d61bf0da0160aa027b411fb8a2af31c50872417fbdb3683
- sha256 .cert.xz: bf65da33f4cbc107fb3b4d312029b784cd5064285119215867b816b98eabf553

## kB
- proves: REAL board, {대칭,벚}: 293 refuted moves; pair not decided.
- boxes 2136 ok 2136 fail 0 : closure 81 door 193 loop 29 move 1833; queries 293 proved 293 (W 293 L 0) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (2136 boxes)
- queries 293 (W 293, L 0); syllables 면27 학23 형22 회16 삭15 운15 규13 홍11
- sha256 unpacked .cert: 81915376c3c6f0d3eb77798411d43f711f084c4c51c44a4309dbc2f2f0c5c876
- sha256 .cert.xz: 6a519db992a5e2f316e960b5f60813e1e59ce18649c0cd069ff02f7e710356e2

## kC
- proves: REAL board, {대칭,사}: 228 refuted moves; pair not decided.
- boxes 1376 ok 1376 fail 0 : closure 68 door 114 loop 21 move 1173; queries 228 proved 228 (W 228 L 0) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (1376 boxes)
- queries 228 (W 228, L 0); syllables 형20 쩍18 학17 균16 핵14 청13 빛13 면13
- sha256 unpacked .cert: 410eff0a5c34480325d7aaae3402db5da42b6ef14419a41adf7268481684eb81
- sha256 .cert.xz: e0fa55cfd500b40b081b5f643459c95e7b7da66558eb5355313764399694067a

## kD
- proves: REAL board, {겅,사}: 431 refuted moves; pair not decided.
- boxes 6228 ok 6228 fail 0 : closure 520 door 651 loop 50 move 5007; queries 431 proved 431 (W 431 L 0) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (6228 boxes)
- queries 431 (W 431, L 0); syllables 학37 형35 면35 삭26 회22 핵19 운18 쩍16
- sha256 unpacked .cert: 2bcce543b0ab3b0ec3b2949786d4da0b47a510d1c8c709a208e4f06ed3173c8e
- sha256 .cert.xz: 09ef1992f9042cb157cf338cf004f70f7b1abb4c4b8592d3c915c9a7e9970d22

## l3a
- proves: Q12 = W with {객체형 형형 벅구춤}, {효자면 효모균 빨빨} ... used.
- boxes 73384 ok 73384 fail 0 : closure 15168 door 11056 loop 268 move 46892; queries 45 proved 45 (W 45 L 0) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): not run in this stage
- queries 45 (W 45, L 0); syllables 균45
- sha256 unpacked .cert: 01e24fd96d1d3dc860d7b62327c095442e3b352d70b32c226af7915e2abb1879
- sha256 .cert.xz: cdb458412492ac44ef1157dd1b1cc3913a9e0824fd71f5206e2252b60bf35687

## l3b
- proves: Q12 = W with {급급 급사면} used (12 queries).
- boxes 326 ok 326 fail 0 : closure 60 door 7 loop 45 move 214; queries 12 proved 12 (W 12 L 0) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): not run in this stage
- queries 12 (W 12, L 0); syllables 균12
- sha256 unpacked .cert: e16530269b2bf2686e6a606c85be1016a1b5fe0a31dbd42d9116b6fe981a5701
- sha256 .cert.xz: 27b6809e8ecd98247479635c9f09ee60f9c27072622d64f68247db0265d086f1
  - 균 W | first words free (1): 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 귤현 낙척 낙낙 척사회 뭉게구름 응원객 십행 빨락빨락 괘락 멩창 폐륜 춘운 회똑 청멩 학우회 홍촉 얄찍스름 괘면 곤또 척형 향촉 쟝즙 청운면 틴틴 횡횡 몽땅숟가락 밑다짐 섭죽 삽면 겸창 밑깃 접첩 뭉퉁뭉퉁 뚬붕 회르스홀름 휴행 척뚝 회죽벽 벙벙 학학 탱탱 횡향 흉중성죽 창문형 척수회 휴지핵 몽괘 캠릿 향도꾼 효행 십자형 혹형 운곡면 홍어회 홍창회 회춘 휴스턴 행상꾼 향남읍 착행 행인죽 형태학 뿔그스름 접창 몽윤 흉험 현운 응험 읍읍불락 확락 회획 홰홰 탁동갱 잎삭 빠스락 혜휼 회색팥 청곽 꽁지덮깃 짐살라빔 겐즈럼 붕어즙 덕대갱 급찐급빠 규소기름 억혹 삭디싹 덕빛 횡성군청 휴회 얄기죽 십사하이드록시디하이드로몰핀 빨그름 긍낙 틈새형 곤핍 급급 척척 척령지회 뭉청뭉청 십자맞춤 겸억 끽끽 둔내면 깃꼴잎 곤곤 굽은균 견훤 청물벼룩 쌔근발딱 떵떵 멩끌락멩끌락 벡보름 객체형 청토회 궤궤 십이월파문학 맹반격 괘불탱 갱규꾼 짚홰 돗돔 운암면 즉즉 혜현 곤틀릿 응윤 핵응용학 궤틀 앙청 컵죽 맹춘 혁쟁 뿔쌔 낙홍 쟁기이빨 늦은가락 겸폐 핵소름 떵더꿍 춘수모운 형틀 젖가슴 렌즈구름 짐방꾼 썽끗뻥끗 앙바틈 툼벙툼벙 견사혹 뜰팍 횡득 싹뻬 곽산뻬 또릿또릿 휴면 뭉뚝 넷뷰 행락객 삽입형 곤포쌈 십육각형 삽혈지맹 학예회 꼿꼿 십팔각형 끔벅끔벅 삭벽 휴천면 쌔기손구락 횡면 운객 갱신형 맹도견 괘덕 청첩 탐득 못짐 돔얌꿍 낙서벽 쇄행 회벽 늠급 겜맹 낙지초회 청산인회 둔벙 균류학 덕치면 격몽 앙견 죽학 삽향 삭름 맹험 얄쭉얄쭉 접몽 붕사땜 횡장창 짐썽 행락 청웅 현척 댕댕 첩섭 쾌락 뽈똑 빨래꾼 회회 격검꾼 웅변대회 웰치균 곤괘 학력급 빠짱 향창 앙성면 홍둔 낙지죽 행회 규격 죽곡면 컵가죽해면 쇄족철삭 벡락 겜덕 앗쭝 현윤 향남면 급첩 응능원칙 벡면 렌틸 쩍하면 향폐 벽락 맹포격 혹뿔 핀급 짐즉 빠릊빠릊 규칙면 홍예벽 맹종죽 뉘엿뉘엿 퉁견 청형 즉시급 탐탐 겐겐 탁급 뿔쩍뿔쩍 곤지름 빠락빠락 접가락 십각뿔 확청 늬치럼 확삭 웅포면 응사꾼 괘포형 객현 락면 격멸 벽면 형성면 험덕 척수삭 굉규 덕현 청쇄 십삼행 넷째손가락 급사면 운알못 벽사가면 빙붕 창틈 현촉 껑껑 청소면 뭉투룩 빙탁 학슬뻬 긴객 땜벽 현금급 긴급 굽벅굽벅 흡입제형 팍팍 몽탁몽탁 접륜 빙면 횡천면 쭝쭝 형식시험 훤혁 응착 젖빛 섭벽 청회 겸낭청 현수말뚝 창녕읍 십자가형 룸바춤 밑틀 삭스핀 껑쭝 캉딩 벽쟝 똘캉 슴벅 앙앙불락 폐풍창 쇄소건즐 홍현 척행 쾌격 빡빡 십억 톱니형 짐꾼 맛기름 빙정핵 홍운 꽤지름 십사각형 윤멸 또드락 엿가락 뻑뻑 찟뚝찟뚝 즐찾 착점격 행향 굿춤 웅젤 향포초혜 홍천읍 운형 규구지맹 홍첩 밑자락 낙성굿 억탁 꼽추춤 쾌면 빠시락 핵이득 곽머리굿 험벅 회칙 행위자격 핵소겐 짐밀이꾼 큼풀룽 접작뻬 견쇄 긴영창 맛객 빙륜 홍대촉 창밖 즉견 학사회 짐뀌 몽똑 뽕낭잣 낙민학 앙벽 럽다운 귤중지락 꽈욱꽈욱 억만나락 청순가련형 빨딱빨딱 향기향 흉맹 쌔벡 딴꾼 창틀 쌔끼손가락 또깨비오짐 흡창 핵물리학 꿍꽝꿍꽝 흉괘 창괄 둔팍 빠그락빠그락 형이하학 밖벽 춘래불사춘 청정미엿 운율학 홍문제학 꼽새돔 샬랴핀
  - 균 W | first words free (1): 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 행회 흉험 혜휼 쌔끼손가락 청쇄 낙서벽 싹뻬 벽면 톱니형 뿔그스름 빙면 퉁견 럽다운 십행 겸창 십자형 둔벙 청정미엿 규구지맹 앙성면 창문형 폐풍창 청물벼룩 잎삭 늠급 또깨비오짐 험벅 혹뿔 응착 핵이득 얄찍스름 창틀 썽끗뻥끗 홍문제학 샬랴핀 삭디싹 춘운 형태학 접창 뉘엿뉘엿 웅변대회 억만나락 앙바틈 긴객 급사면 뜰팍 몽윤 규소기름 운곡면 척뚝 횡횡 십억 빠시락 탐득 짐뀌 벙벙 벡면 탁동갱 앙견 뭉청뭉청 학력급 렌틸 창틈 핵소름 낙낙 멩끌락멩끌락 삭벽 접가락 벡락 탁급 휴회 밑다짐 빨락빨락 뭉퉁뭉퉁 척척 겐즈럼 겜덕 청운면 운암면 벡보름 접작뻬 현운 척수회 즉즉 겸억 꽁지덮깃 틈새형 곤또 빡빡 긴영창 현촉 낙민학 청형 규칙면 짐썽 삽혈지맹 회벽 겜맹 급첩 빠짱 죽학 덕대갱 형식시험 못짐 견사혹 궤틀 곽산뻬 흉맹 홰홰 덕빛 삽향 웰치균 낙지죽 억탁 뽕낭잣 학예회 낙성굿 핵소겐 긴급 착행 맹종죽 첩섭 휴행 십각뿔 젖빛 곤핍 홍둔 괘덕 삭름 큼풀룽 짚홰 행인죽 향남면 몽땅숟가락 앙앙불락 밑틀 껑쭝 회춘 접륜 현금급 낙지초회 쇄소건즐 회르스홀름 응능원칙 격멸 빠스락 행향 객체형 핵응용학 흉중성죽 밖벽 맹반격 억혹 척형 십사하이드록시디하이드로몰핀 꼿꼿 쌔근발딱 균류학 얄쭉얄쭉 운알못 행상꾼 접첩 젖가슴 괘불탱 벽락 갱규꾼 향촉 견쇄 휴지핵 웅포면 회색팥 십삼행 청웅 견훤 괘포형 캠릿 형성면 형이하학 곤포쌈 운객 뭉뚝 흡창 혁쟁 학학 휴면 횡천면 창괄 읍읍불락 룸바춤 행락객 윤멸 현윤 굽벅굽벅 십자가형 벽사가면 괘면 덕치면 귤현 또드락 꼽추춤 짐방꾼 창밖 짐살라빔 횡득 빙륜 학사회 확청 급찐급빠 둔팍 확락 컵죽 꿍꽝꿍꽝 딴꾼 돔얌꿍 탱탱 학우회 쾌격 확삭 늦은가락 맹포격 갱신형 청순가련형 겸낭청 뚬붕 귤중지락 겐겐 낙척 쇄행 회죽벽 깃꼴잎 빠릊빠릊 횡성군청 흡입제형 락면 핵물리학 즉시급 쇄족철삭 홍천읍 뭉게구름 회획 슴벅 뿔쩍뿔쩍 척령지회 훤혁 섭벽 흉괘 끽끽 땜벽 행락 혹형 행위자격 횡장창 캉딩 몽탁몽탁 떵떵 꼽새돔 괘락 향도꾼 얄기죽 뻑뻑 짐즉 굉규 핀급 십육각형 응원객 빙정핵 접몽 운형 빨래꾼 급급 척행 넷째손가락 궤궤 앙벽 횡향 굿춤 즉견 횡면 청소면 청산인회 홍예벽 엿가락 맛객 곤괘 꽈욱꽈욱 홍대촉 앙청 회회 춘수모운 탐탐 섭죽 객현 현척 빨그름 빨딱빨딱 붕사땜 창녕읍 홍촉 몽똑 앗쭝
  - 균 W | first words free (1): 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 행회 흉험 혜휼 쌔끼손가락 청쇄 낙서벽 싹뻬 벽면 톱니형 뿔그스름 빙면 퉁견 럽다운 십행 겸창 십자형 둔벙 청정미엿 규구지맹 앙성면 창문형 폐풍창 청물벼룩 잎삭 늠급 또깨비오짐 험벅 혹뿔 응착 핵이득 얄찍스름 창틀 썽끗뻥끗 홍문제학 샬랴핀 삭디싹 춘운 형태학 접창 뉘엿뉘엿 웅변대회 억만나락 앙바틈 긴객 급사면 뜰팍 몽윤 규소기름 운곡면 척뚝 횡횡 십억 빠시락 탐득 짐뀌 벙벙 벡면 탁동갱 앙견 뭉청뭉청 학력급 렌틸 창틈 핵소름 낙낙 멩끌락멩끌락 삭벽 접가락 벡락 탁급 휴회 밑다짐 빨락빨락 뭉퉁뭉퉁 척척 겐즈럼 겜덕 청운면 운암면 벡보름 접작뻬 현운 척수회 즉즉 겸억 꽁지덮깃 틈새형 곤또 빡빡 긴영창 현촉 낙민학 청형 규칙면 짐썽 삽혈지맹 회벽 겜맹 급첩 빠짱 짐방꾼 창밖 짐살라빔 횡득 빙륜 학사회 확청 급찐급빠 둔팍 확락 컵죽 꿍꽝꿍꽝 딴꾼 돔얌꿍 탱탱 학우회 쾌격 확삭 늦은가락 맹포격 갱신형 청순가련형 겸낭청 뚬붕 귤중지락 겐겐 낙척 쇄행 회죽벽 깃꼴잎 빠릊빠릊 횡성군청 흡입제형 락면 핵물리학 즉시급 쇄족철삭 홍천읍 뭉게구름 회획 슴벅 뿔쩍뿔쩍 척령지회 훤혁 섭벽 흉괘 끽끽 땜벽 행락 혹형 행위자격 횡장창 캉딩 몽탁몽탁 떵떵 꼽새돔 괘락 향도꾼 얄기죽 뻑뻑 짐즉 굉규 핀급 십육각형 응원객 빙정핵 접몽 운형 빨래꾼 급급 척행 넷째손가락 궤궤 앙벽 횡향 굿춤 즉견 횡면 청소면 청산인회 홍예벽 엿가락 맛객 곤괘 꽈욱꽈욱 홍대촉 앙청 회회 춘수모운 탐탐 섭죽 객현 현척 빨그름 빨딱빨딱 붕사땜 창녕읍 홍촉 몽똑 앗쭝
  - 균 W | first words free (1): 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 향도꾼 창녕읍 창밖 척령지회 앙바틈 빨그름 끽끽 틈새형 쇄족철삭 퉁견 홍천읍 낙서벽 청물벼룩 회회 락면 빠시락 규구지맹 핀급 척수회 깃꼴잎 행회 횡장창 벡보름 짐살라빔 현척 횡면 낙민학 빙륜 낙낙 궤궤 창틈 확삭 멩끌락멩끌락 샬랴핀 규칙면 핵이득 겜맹 겐즈럼 낙척 맛객 몽윤 훤혁 현촉 넷째손가락 십행 억만나락 십자형 삽혈지맹 홍문제학 긴영창 급사면 벙벙 형태학 확락 뜰팍 회죽벽 청형 겸창 뭉청뭉청 뻑뻑 홍촉 급급 현운 얄찍스름 렌틸 핵소름 즉견 앙벽 운형 혹형 운곡면 창문형 앙성면 굉규 횡득 빠짱 갱신형 접몽 혜휼 땜벽 곤괘 행위자격 괘락 딴꾼 뚬붕 짐썽 쇄행 꽈욱꽈욱 굿춤 또깨비오짐 쌔끼손가락 흉험 앙청 접창 벡락 홍대촉 꿍꽝꿍꽝 곤또 둔벙 돔얌꿍
  - 균 W | first words free (1): 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 곤괘 십자형 맛객 급사면 확삭 횡장창 형태학 틈새형 핵소름 회죽벽 억만나락 빠짱 행위자격 돔얌꿍 청형 홍천읍 혜휼 급급 뻑뻑 꽈욱꽈욱 겸창 끽끽 땜벽 홍촉 빙륜 척령지회 창틈 굿춤 횡득 둔벙 현촉 빨그름 벡락 핵이득 얄찍스름 낙척 창문형 앙바틈 창녕읍 퉁견 뚬붕 횡면 규칙면 즉견 굉규 척수회 멩끌락멩끌락 접몽 창밖 렌틸
  - 균 W | first words free (1): 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 빠짱 돔얌꿍 틈새형 혜휼 겸창 홍촉 굉규 곤괘 회죽벽 규칙면 퉁견 접몽 렌틸 횡장창 빙륜 확삭 창녕읍 홍천읍 굿춤 척령지회 청형 억만나락 둔벙 앙바틈 급급 얄찍스름 창틈 횡면 뻑뻑 창문형 벡락 행위자격 낙척 끽끽 횡득 땜벽 꽈욱꽈욱 급사면
  - 균 W | first words free (1): 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 렌틸 횡장창 빙륜 확삭 창녕읍 홍천읍 굿춤 척령지회 청형 억만나락 둔벙 앙바틈 급급 얄찍스름 창틈 횡면 뻑뻑 창문형 벡락 행위자격 낙척 끽끽 횡득 땜벽 꽈욱꽈욱 급사면
  - 균 W | first words free (1): 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 급급 얄찍스름 창틈 횡면 뻑뻑 창문형 벡락 행위자격 낙척 끽끽 횡득 땜벽 꽈욱꽈욱 급사면
  - 균 W | first words free (1): 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 급급 끽끽 급사면 횡득 얄찍스름 창문형 행위자격 창틈
  - 균 W | first words free (1): 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 급급 끽끽 급사면 횡득 얄찍스름 창문형
  - 균 W | first words free (1): 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 급사면 끽끽 급급
  - 균 W | first words free (1): 객 | other used words: 꾼둑 둑슨 슨몽 몽탄면 험담꾼 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 급사면 급급

## l4b
- proves: Q12 = W on further burnt boards, e.g. {궤팡 밖벽}.
- boxes 34715 ok 34715 fail 0 : closure 5919 door 6726 loop 283 move 21787; queries 56 proved 56 (W 56 L 0) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (34715 boxes)
- queries 56 (W 56, L 0); syllables 균56
- sha256 unpacked .cert: 568f90b9fce7dcff6291ac21299f08d538e9c60548a03962c61980967a000f11
- sha256 .cert.xz: a4473abed3149fa6c56dc2a021e5cb43a6bc5c32999cfb5f548bf994f4b5c795

## l4e
- proves: Q12 = W with {톤팡질팡 톤망진창}, {춤가락 늠균}, {현행계획 톤팡질팡} ... used (burn ladder).
- boxes 33469 ok 33469 fail 0 : closure 5902 door 5929 loop 153 move 21485; queries 34 proved 34 (W 34 L 0) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (33469 boxes)
- queries 34 (W 34, L 0); syllables 균34
- sha256 unpacked .cert: 41a9276179eae6eee122d8893ea870f2977848ce4d44276fbdae014ca37123e3
- sha256 .cert.xz: 73226329cf04a0be4de2fe7c1c69fa37834bf8552c388b6a80b110feb5212d17

## lR1
- proves: R1 (B at 톱 after 쟁봉틀 틀톱) = W with 샬랴핀, or 럼푼, or {굽은균 굽이흐름} used.
- boxes 1057 ok 1057 fail 0 : closure 18 door 67 loop 180 move 792; queries 47 proved 47 (W 47 L 0) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (1057 boxes)
- queries 47 (W 47, L 0); syllables 톱47
- sha256 unpacked .cert: 717ad7f1fa65051ea917f3f4ff3ec1130a3cecc9066f2d983d94a8176bce9be7
- sha256 .cert.xz: b0600f5e23e40f69d0a5659ca1424f52bf5c3aec9ea4c6ef1497be2cd5b4353b

## lbm
- proves: B at 못 (after 춤알못) on burnt boards = W.
- boxes 10605 ok 10605 fail 0 : closure 1085 door 2395 loop 92 move 7033; queries 35 proved 35 (W 35 L 0) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (10605 boxes)
- queries 35 (W 35, L 0); syllables 못35
- sha256 unpacked .cert: 2cb469de111bd3e685c8076bfeab8e93e87a93c94b6857fb99e85abca2dca9c8
- sha256 .cert.xz: c2809bf3aabe9ccc50ff60966cefcbfa70c1aaba8d585a5ae5e5319711be7209

## lp1
- proves: P락 (B at 락 after ... 객숟가락 낙타사슴 슴벅 벅구춤 춤가락) = W with 형틀, or {빙얄 끔찍 팡청현}, or {획창 획득 팡청현} used.
- boxes 1306 ok 1306 fail 0 : closure 114 door 392 loop 12 move 788; queries 56 proved 56 (W 56 L 0) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (1306 boxes)
- queries 56 (W 56, L 0); syllables 락56
- sha256 unpacked .cert: bdd8af8695d72fd8f689e3f7396e889b61feb38766e609c694665b72fd1ffd59
- sha256 .cert.xz: eb3b74e1f297b5b3101c0310833ee25edf4936816e5e5249e972fbbb185cdfd1

## lqb
- proves: B at 쟁 on burnt boards = W.
- boxes 383 ok 383 fail 0 : closure 26 door 22 loop 52 move 283; queries 43 proved 43 (W 43 L 0) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (383 boxes)
- queries 43 (W 43, L 0); syllables 쟁43
- sha256 unpacked .cert: 8a754623a42dbc4ef6092464e208c679b175a923d805b512fabff010ff5cf5d4
- sha256 .cert.xz: 18341ac8cebfaaff3039d199d2cc224ee8b10bef3db35311eec9bcf8d62e85b9

## ly2
- proves: with 현폄 겅궤 쟝즙 푀퓌 used: Q1 = W, Q2 = W, Q12 = W.
- boxes 32552 ok 32552 fail 0 : closure 5362 door 3961 loop 63 move 23166; queries 37 proved 37 (W 32 L 5) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (32552 boxes)
- queries 37 (W 32, L 5); syllables 객37
- sha256 unpacked .cert: 1bbba6fecd652fdf5de12da7b4a42c19dc42e3cafa6762cd8381d2431acbd302
- sha256 .cert.xz: fe7633d1f3b558942c87313390204f885c2541d651275f6a0f0822d9e2ef9147

## q4
- proves: real board, gate unused: after first word z and a NON-gate reply m (긍휼, 억패듯, 억샛잎, 쟁볕, 쟁봉틀, 험드럼, 착즙, 착샷, 혜휼) with 0, 1, 2 other letters of {긍 억 쟁 험 착 혜} left (1+5+10 sets each): L for the receiver (A). Some 3-letter sets too.
- boxes 106862 ok 106862 fail 0 : closure 12100 door 7120 loop 3248 move 84394; queries 246 proved 246 (W 0 L 246) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (106862 boxes)
- queries 246 (W 0, L 246); syllables 면54 휼42 럼26 듯23 잎23 볕22 틀22 즙18
- sha256 unpacked .cert: 938fe1c0caa93053dc6c46c957feaef82658d072cbf38bd81d4c6155aa497d59
- sha256 .cert.xz: 23d18513c9d7db7dfddf3cfc868cae62f01e78970bc30ab9ee835273187dd8ca

## q5
- proves: as q4 with 3 letters left: 긍휼 10/10, 험드럼 10/10, 억패듯 and 억샛잎 7/10, 쟁볕 and 쟁봉틀 6/10, 혜휼 긍억쟁 긍억험 긍쟁험 억쟁험, 착즙 긍억쟁 긍억험 = L; 면 = L after 긍휼 휼형 형성면 with {억쟁험혜} and after 혜휼 휼형 형성면 with {긍억쟁험}.
- boxes 308315 ok 308315 fail 0 : closure 27940 door 33825 loop 9361 move 237189; queries 195 proved 195 (W 8 L 187) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (308315 boxes)
- queries 195 (W 8, L 187); syllables 면127 휼30 럼15 듯12 볕11
- sha256 unpacked .cert: 345ceb2a9370962cdc0abfe05372e90f9dccb465916c2614269ce1093616cb0b
- sha256 .cert.xz: 10f2bf6a476a6be71d65a58156b3ba4429adb701b4868c53016e7aab6dcea808

## q6
- proves: real board, after 면억 억패듯 듯샛바름 늠름 with {긍 쟁 험 혜} left: A's replies 늠급 (급 = W) and 늠쩍 (쩍 = W) lose. 늠균 is NOT decided.
- boxes 60484 ok 60484 fail 0 : closure 6387 door 8375 loop 1705 move 44017; queries 39 proved 39 (W 4 L 35) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (60484 boxes)
- queries 39 (W 4, L 35); syllables 면37 급1 쩍1
- sha256 unpacked .cert: c7807ed93d5f3ef0341ee369a4468da978ac922d00d1e5830e4463a6a148dfef
- sha256 .cert.xz: b81630d57282716c0083180c44c40c867071ad5c0942a9208898cd42f6a7afd6

## r17
- proves: both 꾼둑 used, all first words free: after 면벨벳 the reply 벳짚 wins for B (짚 = L); after 면흉 the replies 흉격 흉겸 흉괘 흉급 흉덕 흉맹 흉몽 흉벽 흉부외과학회 흉억 흉중성죽 흉칙 흉험 흉호흡 흉회 lose, after 면벨벳 벳탁 loses.
- boxes 268885 ok 268885 fail 0 : closure 56833 door 57530 loop 4912 move 149610; queries 17 proved 17 (W 16 L 1) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): not run in this stage
- queries 17 (W 16, L 1); syllables 회2 격1 급1 덕1 맹1 몽1 벽1 억1
- sha256 unpacked .cert: bbca849cc5b3b7cecc7887e676703fa1aa2d6af599360742c94917f337a5b018
- sha256 .cert.xz: db16c021a469282a569d43e7c48036d7b4d6788bb468b02e22bedd9821a4218f
  - 격 W | first words free (16): all except 흉 | other used words: 꾼둑 꾼둑꾼둑 흉격
  - 급 W | first words free (16): all except 흉 | other used words: 꾼둑 꾼둑꾼둑 흉급
  - 덕 W | first words free (16): all except 흉 | other used words: 꾼둑 꾼둑꾼둑 흉덕
  - 맹 W | first words free (16): all except 흉 | other used words: 꾼둑 꾼둑꾼둑 흉맹
  - 몽 W | first words free (16): all except 흉 | other used words: 꾼둑 꾼둑꾼둑 흉몽
  - 벽 W | first words free (16): all except 흉 | other used words: 꾼둑 꾼둑꾼둑 흉벽
  - 회 W | first words free (16): all except 흉 | other used words: 꾼둑 꾼둑꾼둑 흉부외과학회
  - 억 W | first words free (16): all except 흉 | other used words: 꾼둑 꾼둑꾼둑 흉억
  - 죽 W | first words free (16): all except 흉 | other used words: 꾼둑 꾼둑꾼둑 흉중성죽
  - 칙 W | first words free (16): all except 흉 | other used words: 꾼둑 꾼둑꾼둑 흉칙
  - 험 W | first words free (16): all except 흉 | other used words: 꾼둑 꾼둑꾼둑 흉험
  - 흡 W | first words free (16): all except 흉 | other used words: 꾼둑 꾼둑꾼둑 흉호흡
  - 회 W | first words free (16): all except 흉 | other used words: 꾼둑 꾼둑꾼둑 흉회
  - 짚 L | first words free (16): all except 벨벳 | other used words: 꾼둑 꾼둑꾼둑 벳짚
  - 탁 W | first words free (16): all except 벨벳 | other used words: 꾼둑 꾼둑꾼둑 벳탁
  - 겸 W | first words free (16): all except 흉 | other used words: 꾼둑 꾼둑꾼둑 흉겸
  - 괘 W | first words free (16): all except 흉 | other used words: 꾼둑 꾼둑꾼둑 흉괘

## red
- proves: real board: every A alternative on the line 면접시험 험담꾼 꾼둑 둑슨 슨몽 몽탄면 / 면긍 긍휼 휼방지쟁 쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 loses (24), side games L. So Q12 (B at 균) = W implies {객,긍}@P1(험) = L and {객,긍,험} = L. (hand steps re-enumerated: redchk.py)
- boxes 3465 ok 3465 fail 0 : closure 439 door 635 loop 46 move 2345; queries 27 proved 27 (W 24 L 3) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (3465 boxes)
- queries 27 (W 24, L 3); syllables 락3 면3 운2 삭2 깃2 객1 형1 꾼1
- sha256 unpacked .cert: f4c2ba1404744acc2873ae46282dae42aab19b4129ac15c2bac07f132a5c6dff
- sha256 .cert.xz: f56dfce9f84cc7fbdc9c3fb7038b59aa4f24da3f3ba5583f918a62f15fa9be91

## s6l
- proves: S-DICTIONARY (S_dict.txt, s6l.grp; 꾼둑 and 꽝둑 stand for 꾼=W, 둑=L, 꽝=W): after the gate used at z in {억 쟁 험 긍 혜}, every subset (size 1-5) of the other letters of {긍 억 쟁 험 착 혜}: 면 = L (155 queries, all present). For the real board only conditional (Theorem B).
- boxes 340101 ok 340101 fail 0 : closure 68913 door 44529 loop 4609 move 222050; queries 270 proved 270 (W 8 L 262) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): not run in this stage
- queries 270 (W 8, L 262); syllables 면270
- sha256 unpacked .cert: a933932abf1cfdd85530f749c1d25df8969315e140acda85bf81a58a62227a43
- sha256 .cert.xz: d4d32fb8d14b7e89a513652a57e62f27fa69af08b3607e246a5b5ece36dff39f

## stgA
- proves: one extra word used, 춤가락 or 벅구춤 or 형틀 (Q1=L) or 첩첩: Q12 = W, B at 못 = W, B at 쟁 = W, {객,긍}@P1(험) = L, {객,긍,험} = L.
- boxes 39805 ok 39805 fail 0 : closure 6456 door 7593 loop 182 move 25574; queries 41 proved 41 (W 12 L 29) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (39805 boxes)
- queries 41 (W 12, L 29); syllables 면26 균4 못4 쟁4 객3
- sha256 unpacked .cert: c1445df1bfb250ae44014613ac597ed0ba02bf28749d516cd5455d8898c3d00b
- sha256 .cert.xz: a994f5fd4ada4befb530da8d3a27f0015f2f830e75c237fc4db9727d408e3848

## w2
- proves: boards with 춤가락 / 벅구춤 / ... used: B's winning replies at 객 (객격 격탁, 객숟가락 락톤/낙탁/낙타사슴, 객죽 죽죽, 객창 창궐, 객첩 첩첩, 객체형 형틀, 객춘 춘혀, 객현 현폄).
- boxes 91841 ok 91841 fail 0 : closure 16047 door 15954 loop 151 move 59689; queries 1183 proved 1183 (W 1020 L 163) ALL PROVED; checker vchk exit code 0
- second checker (cert.py/lazy.py): yes (91841 boxes)
- queries 1183 (W 1020, L 163); syllables 형58 락52 면46 춘36 운34 학34 꾼30 몽28
- sha256 unpacked .cert: 34a3182e5df1b7da52fc925621d9a7b55ed7f59d42c6895d32d928d1d550dd04
- sha256 .cert.xz: 744fe7f587655c3b271eeca30f84f5e480097123af1e5b408eef83211ff3c32a

## core422.txt / core422.q (no certificate)
- the box that contains the main position (box 26768979 of all17_k2) uses only these 422 words (7 first words: 겅 긍 대칭 벚 사 첩 혜). So 면 = L holds for every board on which both 꾼둑 words are used and these 422 words are unused; the other 1,852 words may be used or not.
- the independent solver r5_ref/ref (own code, no certificate) answers L for the 422-word board in 1.3 s: `./ref dict.txt 60 23 < core422.q` (line 1; lines 2-6 = random boards between, 2-20 % of the other words free; the last one was ? after 60 s).
