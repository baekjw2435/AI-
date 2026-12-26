# xf.sh 새이름 옛증명(.ck .st .ck.rest) 글자 "2단계 뒤에 쓴 단어" 초 "빌릴 상자" : 옛 증명을 다른 자리(쓴 단어가 다른 판)로 옮긴다. 이미 죽은 단어 하나를 첫 단계로 삼아 따라가기를 시킨다
cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; w=${X1:-뉘우춤}; python3 - $1 $2 $w <<'P'
import sys
L='lp/'; n,b,w=sys.argv[1:]; st=[l.split()[1:] for l in open(L+b+'.st')]; G=[g.split('/')[0] for i in open(L+b+'.ck.rest').read().split() for g in st[int(i)-1]]; assert w in G,G; open(L+n+'.stf','w').write(w+'\n'+' '.join(x for x in G if x!=w)+'\n')
P
STF=lp/$1.stf CZ=./lp/coreZ48c bash lp/rp.sh $1 $2 $3 "$4" $5 "$6" 0 "" "LT0 $5;${X2:-CKS 0}"
