import sys,collections; sys.path[:0]=['.','cross','tri']; from clo import closure; from pc import shrink; from rf import du
W=open('dict.txt').read().split(); M={w for w in W if w[-1]=='몽'}; FW=[w for w in W if w[0]=='면' and w not in M]
for keep in ([],['회객'],['역첩'],['긍'],['대칭']):
    st=[w for w in W if w not in M|{'꾼둑','둑슨'} and (w[0]!='면' or w[1:] in keep)]
    for nm in ('진짜','선택권'):
        base={'꾼':'W','둑':'L'}
        if nm=='선택권': base,A0,R0,G=closure(st,'현',99,base,ban='쩍')
        val=dict(base); val.pop('현',None)
        if not keep: val['면']='L'
        A,v,np,R=shrink(st,'현',val,False); big=collections.Counter(); print('남은 첫 단어',keep,nm,'| 현에서: 단어',len(A),'글자',len(R),v.get('현'), ''.join(sorted(R)) if len(R)<70 else '')
        if not keep:
            r=[]
            for y in '객첩휼억쟁험칭궤덕형름척읍급벽탁균섭멸맹':
                vv=dict(val); vv.pop(y,None)
                A2,v2,_,R2=shrink(st,y,vv,False); r.append(f'{y}:{v2.get(y) or len(R2)}')
            print('   면=패일 때 각 글자:',' '.join(r))
