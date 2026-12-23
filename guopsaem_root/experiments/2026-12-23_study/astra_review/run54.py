"""아스트라 증명서를 우리 저장소의 verify_v4(같은 지문)로 다시 확인. 아스트라의 스크립트는 실행하지 않는다."""
import csv,json,subprocess,hashlib,sys,glob,os
from concurrent.futures import ThreadPoolExecutor
B='/tmp/claude-0/s/277957607726/scratchpad/astra/'; R=glob.glob(B+'z1/04/04-4*')[0]
sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
D='/home/user/AI-/.work/research/guopsaem_root/theory/2026-12-22/루트단어_2276.txt'
P={os.path.basename(p):p for i in (1,2,3) for p in glob.glob(f'{B}z{i}/04/04-4*/proofs/*.gz')}
rows=list(csv.DictReader(open(R+'/04-7_cases.tsv',encoding='utf-8-sig'),delimiter='\t'))
def go(t):
    full=t['dictionary']=='04-2_words.txt'; d=D if full else R+'/'+t['dictionary']; n=len(open(d).read().split()); c=f"{R}/cases/{t['case']}/"; pf=P[os.path.basename(t['proof'])]
    pos=json.load(open(c+'position.json')); 
    r=subprocess.run(['./v4','--expected-word-count',str(n),'--dictionary',d,'--position',c+'position.json','--input',c+'input.txt','--proof',pf],capture_output=True,text=True)
    if r.returncode: return t['case'],'실패',r.stdout[-200:]+r.stderr[-200:]
    z=json.loads(r.stdout); ok=z['verified'] is True and z['state_storage']=='deflate-exact' and z['result_for_player_to_move']==t['next'] and z['history']==t['history'].split() and z['initial_syllable']==t['start'] and z['initial_used_words']==[] and z['unreached_nodes']==0 and z['certificate_nodes']==int(t['nodes']) and z['dictionary_sha256']==sha(d) and z['position_sha256']==sha(c+'position.json') and z['input_sha256']==sha(c+'input.txt') and z['proof_sha256']==sha(pf) and n==(2276 if full else n)
    return t['case'],'OK' if ok else '불일치',n,t['next'],z['certificate_nodes']
rows.sort(key=lambda t:int(t['nodes']))
with ThreadPoolExecutor(2) as ex:
    for r in ex.map(go,rows): print(*r,flush=True)
print('끝',len(rows))
