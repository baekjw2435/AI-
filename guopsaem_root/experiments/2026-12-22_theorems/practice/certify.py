import sys, json, subprocess, gzip, shutil
G='/tmp/claude-0/s/277957607726/scratchpad/growth'; sys.path.insert(0,G); import grow as g
R='/home/user/AI-/.work/research/guopsaem_root'
for k in (16,20,24):
    W=g.sub(k); open(f'words_k{k}.txt','w').write('\n'.join(W)+'\n'); K=g.order[:k]
    print('k',k,'words',len(W),'syllables',K); by={}
    for w in W: by.setdefault(w[0],[]).append(w)
    if k==20:
        for s in sorted(by): print('  ',s,':',', '.join(by[s]))
    M=g.ModelV3(('\n'.join(W)+'\n').encode(),len(W)); out=[]
    for s in K:
        pos={'initial_syllable':s,'history':[]}
        try: v,c,_=M.position(pos)
        except Exception as e: out.append((s,'단어없음')); continue
        d=f'k20/{k}_{s}'; json.dump(pos,open(d+'.pos.json','w'),ensure_ascii=False); open(d+'.in.txt','wb').write(M.numeric_input(v,c))
        r=subprocess.run(['/home/user/AI-/.work/fast/solver_v6',d+'.in.txt','--seconds','20','--tt-mb','256','--threads','1','--init','3','--eps','0.5','--proof',d+'.v4.gz','--proof-format','v4'],capture_output=True,text=True)
        j=[json.loads(l) for l in r.stdout.splitlines() if l.startswith('{"result')]
        q=subprocess.run([sys.executable,R+'/verifier_v4/verify_v4.py','--dictionary',f'words_k{k}.txt','--expected-word-count',str(len(W)),'--position',d+'.pos.json','--proof',d+'.v4.gz','--input',d+'.in.txt'],capture_output=True,text=True)
        try: a=json.loads(q.stdout[q.stdout.index('{'):]); ok=q.returncode==0 and a.get('verified') is True; res=a.get('result_for_player_to_move'); n=a.get('reached_nodes') or a.get('nodes')
        except Exception: ok=False; res=None; n=(r.stdout[-200:],r.stderr[-200:],q.stdout[-200:],q.stderr[-300:])
        out.append((s,res,ok,n, j[-1]['result'] if j else None))
    print(out)
