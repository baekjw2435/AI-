import sys,collections; sys.path[:0]=['.','cross','tri']; from clo import closure; from rf import du
W=open('dict.txt').read().split(); M={w for w in W if w[-1]=='몽'}; FW=[w for w in W if w[0]=='면' and w not in M]
keep=sys.argv[1].split(','); st=[w for w in W if w not in M|{'꾼둑','둑슨'} and (w[0]!='면' or w[1:] in keep)]
val,A,R,G=closure(st,'면',99,{'꾼':'W','둑':'L'},ban='쩍')
SR=collections.defaultdict(list)
for w in A:
    for s in R:
        if s not in val and (w[0]==s or w[0]==du(s)): SR[s].append(w)
print('단어',len(A),'글자',len(SR)); inn=collections.Counter(w[-1] for w in A)
for s in sorted(SR,key=lambda s:-len(SR[s])): print(s,'들어옴',inn[s],'나감',len(SR[s]),' '.join(w+('*' if val.get(w[-1])=='L' else '') for w in SR[s]))
print('상수 승',''.join(s for s in val if val[s]=='W')); print('상수 패',''.join(s for s in val if val[s]=='L')); print('선택권',G)
