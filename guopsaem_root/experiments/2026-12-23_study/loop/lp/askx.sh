# askx.sh 이름 글자 "길(쉼표)" 초 "묶음들" [막은 것 파일들] : dc_24 판에서 (dc_24의 쓴 단어 − 되살린 단어) + 길 뒤 자리 풀기. env NW KX MINUS(되살린 단어 파일들)
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; U=$(python3 -c "
import sys; q=open('lp/dc_24.q').read().split()[2:]; r=set()
for f in '${MINUS:-lp/dc_rak.txt}'.split(): r|=set(open(f).read().strip().split(','))
p='$3'.split(','); print(','.join(dict.fromkeys([w for w in q if w not in r]+[w for w in p if w])))")
bash lp/askd.sh $1 $2 "$U" $4 "$5"
