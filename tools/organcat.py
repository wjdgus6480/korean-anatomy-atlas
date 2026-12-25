import re,json,sys
S=sys.argv[1];N={};K={};I={}
for f in('isa','partof'):
    for l in open(f'{S}/meta/{f}_element_parts.txt',encoding='utf-8'):
        p=l.rstrip('\n').split('\t')
        if len(p)>2 and p[2].startswith('FJ'): N.setdefault(p[1],set()).add(p[2]);(I.setdefault(p[1],set()).add(p[2]) if f=='isa' else 0);K.setdefault(p[2],set()).add(p[1])
C=json.load(open('catalog.json',encoding='utf-8'));used={p[0] for o in C for p in o['parts']}|{x for o in C for x in o.get('left',[])}
V=dict(a='anterior',p='posterior',l='lateral',m='medial',s='superior',i='inferior',r='medial');O=[]
import os
P30={l.rstrip('\n').split('\t')[1]:l.split('\t')[0] for l in open(S+'/meta/parts30.txt',encoding='utf-8') if l.count('\t')==1}
for l in open('organs.tsv',encoding='utf-8'):
    if l.startswith('#'): continue
    F=l.rstrip('\n').split('|');reg,en,ko,old=F[:4];col,vs=F[-2:];q='|'.join(F[4:-2]);P={};ex=[];q0=q
    for c in q.split(';'):
        c,_,k=c.partition('@')
        if '&' in c: f=c.split('&')[1];P[f]=k or col;continue
        if c[0]=='#': P.pop(c[1:],None);continue
        if c[0]=='%':
            f='../bp3d30/obj/'+P30[c[1:]]+'.obj';P[f]=k or col;K[f]={c[1:]};N.setdefault(c[1:],{f});continue
        if c[0]=='-': ex.append(c[1:]);continue
        eq=c[0]=='=';c=c.lstrip('=')
        H=[n for n in N if re.search(c[1:],n)] if c[0]=='~' else [c] if c in N else []
        if not H: print('NONE',en,'|',c,'| 후보:',[n for n in N if c.split()[-1] in n and 'left' not in n][:6])
        for h in H:
            for f in(I if eq and h in I else N)[h]: P[f]=k or P.get(f,col)
    P={f:k for f,k in P.items() if not any(re.search(e,min(K[f],key=lambda n:(len(N[n]),len(n)))) for e in ex)}
    b=[f for f in P if f in used]
    if b: print('BONE/MUSCLE in',en,len(b))
    right=bool(re.match(r'[%=~^]*(right|\(superior|optic part of right|interosseous membrane of .*right|flexor retinaculum of right|~?\^?femoral)',q0)) and not re.search('left',re.sub('-left','',q0)) and en!='Lungs' and 'kidney' not in q0.split('@')[0][:6]
    sf='_right' if right and en not in('Right ventricle','Bile ducts') else ''
    O.append(dict(release='3.0' if any('/' in f for f in P) else '4.0',kind='organ',region=reg,en=en,ko=ko,old=old,name=f'{en}_{ko}'+(f'({old})' if old!=ko else ''),id=re.sub(r'\W+','_',en.lower()),suffix=sf,views=list(dict.fromkeys(V[x] for x in vs)),parts=[[f,k,min(K[f],key=lambda n:(len(N[n]),len(n)))] for f,k in sorted(P.items())]))
    print(en,len(P),end='; ')
for o in O:
    if o['parts'] and (o['parts'][0][1] in('artery','vein') and not re.search('Pulm|Carotid|Coron|Cardiac|Cerebral|cerebral|Basilar|Hepatic|Celiac|mesenteric',o['en']) or re.search('disk|membrane|retinac|plantar|Costal|Inguinal',o['en'])): o['ctx']=20 if o['region'][:2]=='05' else 4
for o in O:
    if o['id']=='heart': o.pop('ctx',None)
json.dump(O,open('organs.json','w',encoding='utf-8'),ensure_ascii=False,indent=1);print('\n',len(O))
