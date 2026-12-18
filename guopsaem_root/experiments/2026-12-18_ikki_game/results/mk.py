import json,sys
from pathlib import Path
G=Path('/home/user/AI-/.work/research/guopsaem_root')
sys.path.insert(0,str(G/'verifier_v3'))
from verify_v3 import ModelV3
dic,n,syl,used,out=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4].split(),sys.argv[5]
M=ModelV3(Path(dic).read_bytes(),n)
pos={'initial_syllable':syl,'history':[],'initial_used_words':used}
cur,cnt,u=M.position(pos)
GW={}
for w in M.words: GW.setdefault(M.word_group(w),[]).append(w)
L=[dict(name='at_'+syl,**pos)]
seen=set()
for w in M.words:
    g=M.word_group(w)
    if w in u or g in seen: continue
    try: M.position({'initial_syllable':syl,'history':[w],'initial_used_words':used})
    except Exception as e: continue
    seen.add(g)
    L.append(dict(name='after_'+w,initial_syllable=syl,history=[w],initial_used_words=used,
                  group_words=sorted(x for x in GW[g] if x not in u)))
Path(out).write_text(json.dumps(L,ensure_ascii=False,indent=1),encoding='utf-8')
print(len(L)-1,'moves:',' '.join('/'.join(p['group_words']) for p in L[1:]))
