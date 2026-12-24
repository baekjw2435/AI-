cd /tmp/claude-0/s/277957607726/scratchpad/indep/me; . lp/env.sh; export BLOCK=멩꽝,푼체꽝,춤가락 CAND=lp/h3.cand; printf "$(cat lp/h2.cand),꿍꿍" > lp/h3.cand
python3 -c "
s=open('lp/rshk2.txt').read().strip().split(','); assert '꿍꿍' in s; open('lp/rshk3.txt','w').write(','.join(x for x in s if x!='꿍꿍'))"
python3 lp/rebase.py n_3 n_3k lp/rshk3.txt 꿍꿍 > lp/rb3.log 2>&1
BASEF=lp/rshk3.txt BL=멩꽝,푼체꽝,춤가락 CANDF=lp/h3.cand bash lp/go_h.sh hk4 2 n_3k 1200 n_4 꿍꿍 ""
