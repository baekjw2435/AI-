import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'/tmp/claude-0/s/277957607726/scratchpad/wf/b'); import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from real import *
base='둑슨 슨몽 둑지꽝 몽글락 몽꾼 몽둥이춤 춤가락 춤꾼 꾼둑 꽝꽝 꽝쇄'.split()
for add in (['락홍','홍현','현몽'],['락막락','락홍','홍몽']):
    for ex in ([],['몽중설몽'],['몽당숟가락'],['몽당숟가락','몽땅숟가락']): print('둑 =',"LW"[val('둑',base+add+ex)],add,ex)
for a,z in [('락','현몽'),('락','홍몽'),('락','춘몽'),('락','멸몽'),('면','홍몽'),('면','현몽')]:
  for par in (1,0):
    p=path(a,z[0],par,{z}); 
    if p is None: continue
    d={'락':['몽글락'],'면':['몽탄면']}[a]; ws=['둑슨','슨몽','몽중설몽']+d+p+[z]
    print('둑 =',"LW"[val('둑',ws)],'홀짝',par,ws, '| 몽중설몽 빼면',"LW"[val('둑',[w for w in ws if w!='몽중설몽'])], '| 온 꼴 더하면',"LW"[val('둑',list(set(base+ws)))] if len(set(base+ws))<=20 else '')
