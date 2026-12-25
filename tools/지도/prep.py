import json,sys,re,ctypes,os,collections,numpy as np
from pathlib import Path
W=Path(__file__).resolve().parent.parent;sys.path.insert(0,str(W));os.chdir(W)
import atlas as at
from scipy.spatial import cKDTree
J=lambda f:json.load(open(f,encoding='utf-8'))
C=J('catalog.json');CL=[o for o in J('catalogL.json') if o['kind']=='muscle'];C3=[o for o in J('catalog30.json') if o['kind']=='muscle'];O=J('organs.json');N=[o for o in J('nerves_cat.json') if o['id']!='nervous_system_overview']
nm={l.split('\t')[0]:l.rstrip().split('\t')[2] for l in open('../meta/isa_parts_list_e.txt',encoding='utf-8')}
lab=collections.defaultdict(set)
for l in open('../meta/isa_element_parts.txt',encoding='utf-8').read().splitlines()[1:]+open('../meta/partof_element_parts.txt',encoding='utf-8').read().splitlines()[1:]:
    a=l.split('\t');lab[a[2]].add(a[1])
byname=collections.defaultdict(set);cnt=collections.Counter()
for l in open('../meta/isa_element_parts.txt',encoding='utf-8').read().splitlines()[1:]: a=l.split('\t');byname[a[1]].add(a[2])
def side(n): return 'R' if re.search(r'\bright\b',n) and 'left' not in n else 'L' if re.search(r'\bleft\b',n) and 'right' not in n else 'M'
swap=lambda n:re.sub(r'\b(left|right)\b',lambda m:{'left':'right','right':'left'}[m[0]],n)
path=lambda p,r:p if '/' in p else f"../bp3d30/obj/{p}.obj" if p.startswith('FMA') else f'../isa_all/{p}.obj'
_v={}
def V(p):
    if p not in _v: _v[p]=np.array([l.split()[1:4] for l in open(p) if l.startswith('v ')],float)
    return _v[p]
hipz=V(path(next(o for o in C if o['id']=='femur')['parts'][0][0],0))[:,2].max()
def limb(p): c=(V(p).min(0)+V(p).max(0))/2;return abs(c[0])>150 or c[2]<hipz-20
files={}  # path -> dict(items,kind,side,mir,frag)
def add(p,it,kind,sd,mir,wt=0):
    e=files.setdefault((p,mir),dict(items=set(),kind=kind,side=sd,mir=mir,id=it));e['items'].add(it)
AX={'01_머리뼈','03_가슴'}
for o in C:
    if o['kind']=='bone':
        real=o['region'] in AX and o['left']
        for p in o['parts']: add(path(p[0],0),o['id'],'bone','R' if o['suffix'] else 'M',bool(o['suffix']) and not real)
        if real:
            for p in o['left']: add(path(p,0),o['id'],'bone','L',False)
ids=set()
for o in C+CL+C3:
    if o['kind']=='muscle':
        ids.add(o['id'])
        for p in o['parts']: add(path(p[0],0),o['id'],'muscle','R' if o['suffix'] else 'M',bool(o['suffix']))
P=Path(sys.argv[1]);miss=[m for m in J(P/'02_근육/muscles.json') if m['has_images'] and m['id'] not in ids and m.get('image_type')!='schematic'];print('카탈로그에 없는 근육',[(m['id'],m['side'],m.get('image_source'),m['fma_id_side']) for m in miss])
for m in miss:
    s=[l.split('\t')[2] for l in open('../meta/isa_element_parts.txt',encoding='utf-8').read().splitlines() if l.split('\t')[0] in m['fma_id_side']];assert len(s)==len(m['fma_id_side']),(m['id'],s)
    for x in s: add(path(x,0),m['id'],'muscle','R',True)
for o in N:
    r=o['suffix'].startswith('_right')
    for p in o['parts']: add(p[0],o['id'],p[1],'R' if r else 'M',r)
HEART30={'FMA7274'};MIR={'07_감각기관','09_치아','08_연골과인대','03_신경/01_뇌신경'};log=collections.Counter()
for o in O:
    for f,k,l in o['parts']:
        p=path(f,0)
        if o.get('drawn'): r='right' in o['suffix'];add(p,o['id'],k,'R' if r else 'M',r);continue
        if o['id']=='heart' and Path(p).stem not in HEART30: continue
        s=side(l)
        if o['id']=='tentorium_cerebelli': add(p,o['id'],k,'R',True);continue
        if o['id']=='optic_nerve': s='M'
        if '3.0'==o['release'] and s=='M' and o['id'] in('lungs','right_lung'): s='R'
        lm=o['region']=='05_심장과혈관' and s!='M' and limb(p) or o['region']=='05_심장과혈관' and limb(p)
        if lm:
            c=V(p).mean(0)[0]
            if c>0: log['limb left dropped']+=1;continue
            add(p,o['id'],k,'R',True);continue
        if o['region'] in MIR and s!='M' and o['id'] not in('costal_cartilages','nasal_cartilages','arytenoid_cartilage'):
            if s=='L': log['mirror region left dropped']+=1;continue
            add(p,o['id'],k,'R',True);continue
        add(p,o['id'],k,s,False)
        if o['suffix'] and s=='R' and o['release']=='4.0':  # 원본의 왼쪽 짝 찾기
            c=V(p);best=None
            for n in sorted(lab[f],key=len):
                if side(n)!='R': continue
                for g in byname.get(swap(n),()):
                    q=V(path(g,0));d=np.abs((q.min(0)+q.max(0)-c.min(0)-c.max(0))/2*[0,1,1]).sum()+np.abs(np.ptp(q,axis=0)-np.ptp(c,axis=0)).sum()
                    if best is None or d<best[0]: best=(d,g)
            if best and best[0]<90: add(path(best[1],0),o['id'],k,'L',False);log['left found']+=1
            else: print('왼쪽 짝 없음 → 거울상',o['id'],f,l,best);files[(p,False)]['mir2']=True
print(log)
for i in('coronary_arteries','cardiac_veins','mitral_valve','tricuspid_valve','aortic_valve','pulmonary_valve'):
    for e in files.values():
        if i in e['items']: e['items'].add('heart')
allp={}
for (p,m),e in list(files.items()):
    if e.pop('mir2',0): e['mir']=True
    k=(tuple(sorted(e['items'])),e['kind'],e['side'],e['mir']);allp.setdefault(k,[]).append(p)
dup=collections.Counter(p for p,_ in files);print('파일',len(files),'중복',[p for p,c in dup.items() if c>1][:9],'묶음',len(allp))
json.dump([dict(items=k[0],kind=k[1],side=k[2],mir=k[3],files=v) for k,v in allp.items()],open('map/groups.json','w'),ensure_ascii=False)
