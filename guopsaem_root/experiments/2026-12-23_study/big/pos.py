import sys; from hub6 import *; from facts2 import play,conv
G0='꾼둑 둑슨 슨몽 몽탄면'.split(); ONE=[w for w in FW if w!='면회객']
D0=ONE+G0+['험담꾼','긍휼','휼방지쟁']; LONG='쟁볕 볕뉘 뉘우춤 춤알못 못둑 둑지꽝 꽝꽝 꽝쇄 쇄쇄 쇄겅 겅겅 겅뚱 뚱뚱 뚱보균 균탁 탁객 객객'.split()
TG={'R1':(D0+['쟁봉틀','틀톱'],'톱'),'R2':(D0+['쟁봉틀','틀기름','늠름','늠균'],'균'),'Q1':(D0+LONG,'객'),'Q2':(D0+LONG+['균핵균'],'객'),'PR':([w for w in FW if w not in('면회객','면긍')]+G0+['험담꾼'],'면'),'QB':(D0,'쟁')}
R2=TG['R2'][0]; TG['X1']=(R2+['균탁','탁객','객객'],'객'); TG['X2']=(R2+['균핵균','균탁','탁객','객객'],'객')
TG['M']=(D0+'늠름 늠균 균탁 탁객 객객 둑지꽝 꽝꽝 꽝쇄'.split(),'객'); TG['N']=(D0+'늠름 늠균 균탁 탁객 객객 둑지꽝 꽝쇄'.split(),'객'); TG['O']=(D0+'늠름 늠균 균탁 탁객 객객'.split(),'객')
TG['P']=(D0+'균탁 탁객 객객 둑지꽝 꽝꽝 꽝쇄'.split(),'객'); TG['D']=(D0,'객')
TG['Q12']=(D0+LONG[:-3],'균')
Q1U=TG['Q1'][0]
TG['P락']=(Q1U+'객숟가락 낙타사슴 슴벅 벅구춤 춤가락'.split(),'락')
TG['P락0']=(Q1U+'춤가락'.split(),'락')
TG['BM']=(D0+'쟁볕 볕뉘 뉘우춤 춤알못'.split(),'못')
PL=TG['P락'][0]
for _w in '락톤 낙탁 낙서벽 낙지저냐'.split(): TG['P락'+_w]=(PL+[_w],_w[-1])
TG['P락톤팡']=(PL+'락톤 톤팡질팡'.split(),'팡'); TG['P락톤창']=(PL+'락톤 톤망진창'.split(),'창')
PF=PL+'락톤 톤팡질팡 팡팡 팡청현 현폄'.split()
for _w in '폄격 폄칭 폄척'.split(): TG['F'+_w]=(PF+[_w],_w[-1])
TG['ALL']=([],'면')
TG['6']=([w for w in FW if w not in [nm(c) for c in '긍억쟁험혜착']],'면')
def left5(X,ws): return [w for w in FW if w not in [nm(c) for c in X]]+ws.split()
TG['A늠균']=(left5('긍쟁험혜','억패듯 듯샛바름 늠름 늠균'),'균')
TG['A름']=(left5('긍쟁험혜','억패듯 듯샛바름 늠름'),'름')
TG['A험']=(left5('긍억쟁혜','험드럼'),'럼')
TG['A쟁볕']=(left5('긍억험혜','쟁볕'),'볕')
TG['A쟁틀']=(left5('긍억험혜','쟁봉틀'),'틀')
TG['A5']=(left5('긍억쟁험혜',''),'면')
G1='꾼둑 둑슨 슨몽 몽둥이춤'
TG['H락']=(left5('긍억쟁혜','험담꾼 '+G1+' 춤가락'),'락'); TG['E락']=(left5('긍쟁험혜','억지꾼 '+G1+' 춤가락'),'락'); TG['J락']=(left5('긍억험혜','쟁기꾼 '+G1+' 춤가락'),'락')
for _p in 'HEJ':
    for _w in '낙타사슴 락톤 낙면 낙탁 락면 낙지저냐'.split(): TG[_p+_w]=(TG[_p+'락'][0]+[_w],_w[-1])
TG['E푼']=(TG['E낙면'][0]+'면접시험 험드럼 럼푼'.split(),'푼'); TG['J푼']=(TG['J낙면'][0]+'면접시험 험드럼 럼푼'.split(),'푼')
TG['E험']=(TG['E낙면'][0]+'면접시험'.split(),'험'); TG['J험']=(TG['J낙면'][0]+'면접시험'.split(),'험')
TG['E톱']=(TG['E푼'][0]+'푼샬 샬랴핀 핀쌈 쌈발톱'.split(),'톱'); TG['J톱']=(TG['J푼'][0]+'푼샬 샬랴핀 핀쌈 쌈발톱'.split(),'톱')
KK={'험':'험담꾼','억':'억지꾼','쟁':'쟁기꾼','객':'객꾼','긍':'긍휼 휼방지쟁 쟁기꾼','혜':'혜휼 휼방지쟁 쟁기꾼'}
def dyn(t): # z/X/tail : first word z answered through the gate with 몽둥이춤, X left; tail = 락 (after 춤가락) 못 (after 춤알못) 춤 ; '/X/words' : plain
    z,X,tl=t.split('/',2); L0=[nm(c) for c in X] if X!='all' else [w for w in FW if w!=nm(z)]
    if X.startswith('E'): L0=[nm(c) for c in '착 억 쟁 험 긍 혜 객 첩'.split()]
    L0=[w for w in L0 if not z or w!=nm(z)]; b=[w for w in FW if w not in L0]
    if not z: ws=tl.replace('_',' ').split(); return (b+ws,ws[-1][-1] if ws else '면')
    b=b+(KK[z]+' '+G1).split(); ws=tl.split('_'); e={'춤':[], '락':['춤가락'],'못':['춤알못']}[ws[0]]+ws[1:]; return (b+e,e[-1][-1] if e else '춤')
class TGd(dict):
    def __missing__(s,k):
        if "+" in k: a=k.split("+"); v=(s[a[0]][0]+a[1:],a[-1][-1])
        else: v=dyn(k)
        s[k]=v; return v
TG=TGd(TG)
TG['K쟁']=TG['J푼+푼샬+샬랴핀+핀쌈+쌈빡+빡빡+빡겜+겜티즌+즌쟁']; TG['K쇄']=TG['K쟁+쟁볕+볕뉘+뉘우춤+춤알못+못둑+둑지꽝+꽝꽝+꽝쇄']; TG['K쇄2']=TG['K쟁+쟁볕+볕뉘+뉘우춤+춤알못+못둑+둑지꽝+꽝쇄']
