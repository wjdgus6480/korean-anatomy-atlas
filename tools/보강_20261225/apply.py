# 교재 대조 결과를 프로젝트 JSON/CSV에 반영한다. backup3(고치기 전 자료)에서 시작하므로 여러 번 돌려도 결과가 같다.
import sys,json,re,csv,shutil,collections
from pathlib import Path
W=Path(__file__).resolve().parent.parent;P=Path(sys.argv[1]);B=W/'backup3';A=W/'aug'
exec((W/'build.py').read_text(encoding='utf-8').split("SRC=dict(")[0].replace('Path(__file__).parent','Path(W)'))
J=lambda p:json.load(open(p,encoding='utf-8'));lines=lambda f:[l for l in (A/f).read_text(encoding='utf-8').splitlines() if l.strip()]
LIC=dict(license='CC BY 4.0',attribution='BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International')
GRAY='Gray H. Anatomy of the Human Body, 20th ed. (Lewis WH). 1918. 저작권 만료, archive.org';OSX='OpenStax Anatomy and Physiology 2e, '
bare=lambda s:re.sub(r'\W+','_',s.lower()).strip('_')
def nm(en,ko,old): d=T(en,ko,old);d['ko_old']=old if old!=ko else '' if False else old;return d
# --- 그림 옮기기
NM=[o for o in J(W/'new_muscles.json') if o['kind']=='muscle'];NO=J(W/'new_organs.json');NN=J(W/'new_nerves.json');cp=0
def grab(srcs,rel):
    global cp
    for s in srcs:
        d=W/s/rel
        if d.exists():
            q=P/rel;q.mkdir(parents=True,exist_ok=True)
            for f in d.iterdir():
                if not (q/f.name).exists() or (q/f.name).stat().st_size!=f.stat().st_size: shutil.copy2(f,q/f.name);cp+=1
            return
    raise SystemExit(f'그림 없음 {rel}')
def look(k,sub,o):
    r2,r3=Path(k)/'2D'/sub/o['name'],Path(k)/'3D'/sub/o['name'];return r2,r3
def pics(k,sub,o,srcs):
    im,wb={},{};r2,r3=look(k,sub,o);grab(srcs,r2);grab(srcs,r3)
    for p in sorted((P/r2).glob('*.png')): v=re.search(r'_([a-z]+?)(_with-bones)?\.png$',p.name);(wb if v[2] else im)[v[1]]=p.relative_to(P).as_posix()
    g=[p.relative_to(P).as_posix() for p in (P/r3).glob('*.glb')];assert len(g)==1 and len(im)==len(o['views']),(o['id'],len(im),g);return im,wb,g[0]
# --- 신경 기호 추가
for k,v in dict(PHX=['Pharyngeal plexus','인두신경얼기','인두신경총'],IX=['Glossopharyngeal nerve','혀인두신경','설인신경'],V3N=['Mandibular nerve','아래턱신경','하악신경'],SLN=['Superior laryngeal nerve','위후두신경','상후두신경'],RLN=['Recurrent laryngeal nerve','되돌이후두신경','반회후두신경'],GF=['Genitofemoral nerve','음부넙다리신경','음부대퇴신경'],UL=['Ulnar nerve','자신경','척골신경']).items(): N.setdefault(k,v+['',''])
JT.update({k:v.split('|') for k,v in dict(pharynx='Pharyngeal|인두',softpal='Soft palate|물렁입천장',tube='Auditory tube|귀관',vocal='Vocal fold|성대주름',inlet='Laryngeal inlet|후두입구',uvula='Uvula|목젖',stapes='Stapes|등자뼈',eardrum='Tympanic membrane|고막',auricle='Auricle|귓바퀴',noseseptum='Nasal septum|코중격',testis='Testis|고환',palmskin='Palmar skin|손바닥 피부',anus='Anal|항문',urethra='Urethral|요도',perineum='Perineal|샅',crus='Crus of corpus cavernosum|해면체다리',kneecapsule='Knee joint capsule|무릎관절주머니').items()})
AC.update({k:v.split('|') for k,v in dict(constr='constriction|조임|수축',open='opening|열기|개방',relax='relaxation|늦춤|이완',adj='tension adjustment|긴장 조절|긴장 조절',short='shortening and elevation|짧아짐과 올림|단축과 거상',damp='damping of vibration|진동 줄임|진동 감쇠').items()})
def acts(s): return [T(f'{JT[j][0]} {AC[a][0]}',f'{JT[j][1]} {AC[a][1]}',AC[a][2]) for x in s.split(';') for j,q in [x.split(':')] for a in q.split(',')]
def ner(s,mid,disp,use):
    r=[]
    for x in s.split(';'):
        k,q=x.split(':');en,ko,ol=N[k][:3];i=bare(en);r.append(T(en,ko,ol,id=i,roots='해당 분절' if q=='segmental' else q));use[i].append(dict(id=mid,display=disp))
    return r
osm=re.sub(r'\s+',' ',(A/'os_muscles.txt').read_text(encoding='utf-8')).lower()
# ================= 근육
M=J(B/'02_근육/muscles.json');mi={m['id']:m for m in M};use=collections.defaultdict(list);log=[]
def fix(i,f,v,why):
    old=json.dumps(mi[i][f],ensure_ascii=False);mi[i][f]=v;log.append(dict(id=i,name=mi[i]['name']['display'],field=f,why=why,before=old,after=json.dumps(v,ensure_ascii=False)));assert old!=log[-1]['after'],i
def addact(i,s,why): fix(i,'action',mi[i]['action']+acts(s),why)
at_=lambda en,ko:[T(en,ko,oldko(ko))]
def note_(i,t,why): fix(i,'note',(mi[i]['note']+(' / ' if mi[i]['note'] else '')+t),why)
exec((A/'fixes.py').read_text(encoding='utf-8'))
NOGRAY={'rotatores_cervicis','rotatores_lumborum','innermost_intercostal','ischiocavernosus','external_urethral_sphincter','deep_transverse_perineal_muscle','palmaris_brevis'}
GB=set('frontal_bone parietal_bone temporal_bone occipital_bone sphenoid_bone ethmoid vomer mandible maxilla zygomatic_bone nasal_bone lacrimal_bone palatine_bone inferior_nasal_concha sacrum manubrium_of_sternum body_of_sternum t9_vertebra ulna scaphoid lunate triquetral pisiform trapezium trapezoid capitate hamate hip_bone patella talus calcaneus navicular cuboid medial_cuneiform intermediate_cuneiform lateral_cuneiform'.split())|{f'meta{x}_{i}' for x in('carpal','tarsal') for i in range(1,6)}
OB=set('humerus radius ulna femur tibia fibula patella clavicle scapula talus'.split())
def newm(en,ko,old,reg,O_,Ok,I_,Ik,a,nv,ex):
    i=bare(en);nd=f'{en}_{ko}'+(f'({old})' if old!=ko else '');return dict(id=i,category='muscle',region=reg,name=dict(T(en,ko,old),display=nd),origin=at_(O_,Ok),insertion=at_(I_,Ik),action=acts(a),nerve=ner(nv,i,nd,use),note=NOTE.get(i,''),checked_against=[],expert_reviewed=False,**ex)
D={l.split('|')[0]:l.split('|')[1:] for l in lines('muscles.txt')};add=[]
for o in NM:
    im,wb,g=pics('02_근육',o['region'],o,['nf2','nf'])
    add.append(newm(o['en'],o['ko'],o['old'],o['region'],*D.pop(o['en']),dict(side='right' if o['suffix'] else 'midline',fma_id_side=[p[1] for p in o['parts']],images_2d=im,images_2d_with_bones=wb,model_3d=dict(glb=g,obj_original=[]),has_images=True,image_source='BodyParts3D 4.0 ('+', '.join(p[0] for p in o['parts'])+')',image_license=LIC['license'],image_attribution=LIC['attribution'])))
assert not D
for l in lines('mtext.txt'):
    r,en,ko,old,*z=l.split('|');add.append(newm(en,ko,old,r,*z,dict(side='right',images_2d={},images_2d_with_bones={},model_3d=None,has_images=False,image_type='none',image_note='원본 모델에 없어 글로만 정리함')))
regs={m['region'] for m in M};assert all(m['region'] in regs for m in add);M+=add;M.sort(key=lambda m:m['region'])
for m in M:
    if m['id'] not in NOGRAY: m['checked_against'].append(GRAY)
    e=re.sub(r' \((hand|foot)\)','',m['name']['en'].lower());e=e.replace('scalenus','scalenus')
    if e in osm: m['checked_against'].append(OSX+'11장')
# ================= 신경
V=J(B/'03_신경/nerves.json');vi={n['id']:n for n in V}
for l in lines('nsens.txt'): i,s=l.split('|');vi[i]['supplies']=s
R={};
for l in lines('nerves.txt'): x=l.split('|');R[x[0]]=x[1:]
for o in NN+[o for o in NO if o['kind']=='nerve']:
    sch=o['release']=='schematic';sub=o['region'].split('/')[1];im,wb,g=pics('03_신경',sub,o,['nn'] if sch else ['nfo']);pl,rt,sp=R.pop(o['id'])[:3]
    V.append(dict(id=o['id'],category='nerve',name=dict(T(o['en'],o['ko'],o['old']),display=o['name']),fma_id=None,plexus_origin=pl,roots=rt,innervates=[],supplies=sp,note='',checked_against=[],expert_reviewed=False,region=sub,images_2d=im,images_2d_with_bones=wb,model_3d=dict(glb=g),image_type='schematic' if sch else 'source_model',image_note='원본 모델에 없는 신경이라 뼈·근육·동맥 위치를 기준으로 그린 모식 경로임. 굵기와 가지의 위치는 실제와 다를 수 있으며, 뼈와 함께 있는 그림에서는 더 굵게 그림' if sch else '',image_source='BodyParts3D 4.0 뼈 위에 직접 그린 모식 경로' if sch else 'BodyParts3D 4.0 ('+', '.join(p[0] for p in o['parts'])+')',image_license=LIC['license'],image_attribution=LIC['attribution']))
for i,(pl,rt,sp,en,ko,old,rg) in R.items(): V.append(dict(id=i,category='nerve',name=T(en,ko,old),fma_id=None,plexus_origin=pl,roots=rt,innervates=[],supplies=sp,note='',checked_against=[],expert_reviewed=False,region=rg,images_2d={},images_2d_with_bones={},model_3d=None,image_type='none',image_note='글로만 정리함. 어미 신경의 그림을 함께 볼 것'))
vi={n['id']:n for n in V};assert len(vi)==len(V)
for i,p in dict(vagus_nerve='뇌신경 제10번 (숨뇌, 목정맥구멍)',vestibulocochlear_nerve='뇌신경 제8번 (다리뇌와 숨뇌 경계)',optic_nerve='뇌신경 제2번',ophthalmic_nerve='삼차신경 첫째가지 (위눈확틈새)',sciatic_nerve='엉치신경얼기',saphenous_nerve='넙다리신경의 가지',lateral_femoral_cutaneous_nerve='허리신경얼기',common_fibular_nerve='궁둥신경의 가지',brachial_plexus='목신경과 첫째가슴신경 앞가지',lumbar_plexus='허리신경 앞가지',sacral_plexus='허리엉치신경줄기와 엉치신경 앞가지').items():
    if not vi[i]['plexus_origin']: vi[i]['plexus_origin']=p
vi['dorsal_scapular_nerve']['roots']='C4–C5';vi['dorsal_scapular_nerve']['note']='C5만 적는 교재도 있음'
for i,L_ in use.items(): vi[i]['innervates']+=L_
for i in GN: vi[i]['checked_against'].append(GRAY)
for i in ('trigeminal_nerve','facial_nerve','glossopharyngeal_nerve','vagus_nerve','accessory_nerve','hypoglossal_nerve','oculomotor_nerve','trochlear_nerve','abducens_nerve','olfactory_nerve','optic_nerve','vestibulocochlear_nerve','phrenic_nerve'): vi[i]['checked_against'].append(OSX+'13.4절')
# ================= 뼈
X=J(B/'01_뼈/bones.json');bt={l.split('|')[0]:l.split('|')[1:] for l in lines('bones.txt')}
MC='Base of metacarpal/손허리뼈바닥/중수골저;Head of metacarpal/손허리뼈머리/중수골두';MT='Base of metatarsal/발허리뼈바닥/중족골저;Head of metatarsal/발허리뼈머리/중족골두'
FG=dict(thumb='엄지손가락',index_finger='집게손가락',middle_finger='가운뎃손가락',ring_finger='반지손가락',little_finger='새끼손가락',big_toe='엄지발가락',second_toe='둘째발가락',third_toe='셋째발가락',fourth_toe='넷째발가락',little_toe='새끼발가락');OR=['첫째','둘째','셋째','넷째','다섯째','여섯째','일곱째','여덟째','아홉째','열째','열한째','열두째'];CN=dict(c='목뼈',t='등뼈',l='허리뼈')
VS=['c1','c2']+[f'c{i}' for i in range(3,8)]+[f't{i}' for i in range(1,13)]+[f'l{i}' for i in range(1,6)]
def vn(k): return '고리뼈' if k=='c1' else '중쇠뼈' if k=='c2' else OR[int(k[1:])-1]+CN[k[0]]
for b in X:
    i=b['id'];m=re.fullmatch(r'([ctl])(\d+)_vertebra',i);r=re.fullmatch(r'rib_(\d+)',i);p=re.fullmatch(r'(proximal|middle|distal)_phalanx_of_(\w+)',i);extra=''
    if i in bt: ds,jo,lm=bt[i]
    elif m:
        k,n=m[1],int(m[2]);ds,jo,lm=bt['@'+k.upper()];q=VS.index(k+str(n));up,dn=vn(VS[q-1]),(vn(VS[q+1]) if q+1<len(VS) else '엉치뼈');jo=f'{up}, {dn}'
        if k=='t':
            rb=[n] if n in(1,9,10,11,12) else [n,n+1]
            if n==1: rb=[1,2]
            jo+=', '+'·'.join(OR[x-1] for x in rb)+'갈비뼈'
            if n>=11: lm=';'.join(x for x in lm.split(';') if 'Transverse costal' not in x);ds='온전한 갈비오목 하나씩이 있고 가로돌기에는 갈비오목이 없는 등뼈'
    elif r:
        n=int(r[1]);ds,jo,lm=bt['@R' if n<11 else '@F'];jo=(f'{OR[n-2]}·{OR[n-1]}등뼈' if n<10 else f'{OR[n-1]}등뼈')+(f', {OR[n-1]}갈비연골' if n<11 else '')
        ds={1:'',}.get(n) or (ds if n>=11 else ('복장뼈에 자기 갈비연골로 이어지는 참갈비뼈' if n<=7 else '위쪽 갈비연골을 거쳐 복장뼈에 이어지는 거짓갈비뼈'))
    else:
        a,f=p[1],FG[p[2]];two=p[2] in('thumb','big_toe');toe='toe' in p[2];w={'proximal':'첫마디뼈','middle':'중간마디뼈','distal':'끝마디뼈'};n=list(FG).index(p[2])%5;ds={'proximal':f'{f}의 가장 몸쪽 마디뼈','middle':f'{f}의 가운데 마디뼈','distal':f'{f} 끝의 마디뼈로 손발톱을 받침'}[a].replace('손발톱','발톱' if toe else '손톱')
        nx={'proximal':[f'{OR[n]}{"발" if toe else "손"}허리뼈',f'{f} '+w['distal' if two else 'middle']],'middle':[f'{f} '+w['proximal'],f'{f} '+w['distal']],'distal':[f'{f} '+w['proximal' if two else 'middle']]}[a];jo=', '.join(nx)
        lm='Base of phalanx/마디뼈바닥/지골저;Head of phalanx/마디뼈머리/지골두' if a!='distal' else 'Base of phalanx/마디뼈바닥/지골저;Tuberosity of distal phalanx/끝마디뼈거친면/말절골조면'
    lm=lm.replace('@MC',MC).replace('@MT',MT);have={re.sub(r' of \w+$','',l['en'].lower()) for l in b['landmarks']}|{l['en'].lower() for l in b['landmarks']}
    for t in lm.split(';'):
        en,ko,old=t.split('/')
        if en.lower() not in have: b['landmarks'].append(T(en,ko,old))
    b['description']=ds;b['articulations']=[x.strip() for x in re.split(r', ',jo)];b['checked_against']=([GRAY+' (관절하는 뼈)'] if i in GB else [])+([OSX+'8장 (관절하는 뼈)'] if i in OB else [])
    k=list(b);b2={q:b[q] for q in k[:4]};b2.update(description=ds,articulations=b['articulations'],landmarks=b['landmarks']);b2.update({q:b[q] for q in k if q not in b2});b.clear();b.update(b2)
# ================= 그 밖의 구조
S_={r:J(B/r/'structures.json') for r in('04_뇌와척수','05_심장과혈관','06_내장기관','07_감각기관','08_연골과인대','09_치아')};si={x['id']:x for v in S_.values() for x in v}
F={l.split('|')[0]:l.split('|')[1:] for l in lines('structs.txt')}
for o in NO:
    if o['kind']=='nerve': continue
    im,wb,g=pics(o['region'],'',o,['nfo2','nfo']) if 1 else 0;f=F.pop(o['id'])
    S_[o['region']].append(dict(id=o['id'],category='structure',region=o['region'],name=dict(T(o['en'],o['ko'],o['old']),display=o['name']),side='right' if o['suffix'] else 'whole',function=f[0],images_2d=im,images_2d_with_bones=wb,model_3d=dict(glb=g),image_type='source_model',note=f[1] if len(f)>1 else '',source='BodyParts3D 4.0 ('+', '.join(p[0] for p in o['parts'])+')',**LIC,checked_against=[],expert_reviewed=False))
for i,(fn,nt,en,ko,old,rg) in F.items(): S_[rg].append(dict(id=i,category='structure',region=rg,name=T(en,ko,old),side='whole',function=fn,images_2d={},images_2d_with_bones={},model_3d=None,image_type='none',note=nt or '원본 모델에 없어 글로만 정리함',source='',license='',attribution='',checked_against=[],expert_reviewed=False))
for i,(new,why) in SFIX.items(): log.append(dict(id=i,name=si[i]['name']['display'],field='function',why=why,before=si[i]['function'],after=new));si[i]['function']=new
for r,v in S_.items():
    for x in v:
        for a,ids in SREF.items():
            if x['id'] in ids: x['checked_against'].append(a)
# ================= 검사와 저장
allid=[x['id'] for L_ in (M,V,X,*S_.values()) for x in L_];d_=[k for k,c in collections.Counter(allid).items() if c>1];print('겹친 id',d_)
for m in M:
    for n in m['nerve']: assert n['id'] in vi and m['id'] in {x['id'] for x in vi[n['id']]['innervates']},(m['id'],n['id'])
for n in V:
    for x in n['innervates']: assert x['id'] in {m['id'] for m in M}
UNI={'엄지 첫마디뼈':'엄지손가락 첫마디뼈','엄지 끝마디뼈':'엄지손가락 끝마디뼈','목뿔뼈 몸통':'목뿔뼈몸통','혀 가쪽':'혀 옆면','갈비뼈의 위모서리':'갈비뼈 위모서리'}
def uni(d):
    s=json.dumps(d,ensure_ascii=False)
    for k,v in UNI.items(): s=s.replace(k,v)
    return json.loads(s)
X,M,V=uni(X),uni(M),uni(V)
def save(p,d): (P/p).write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf-8')
save('01_뼈/bones.json',X);save('02_근육/muscles.json',M);save('03_신경/nerves.json',V)
for r,v in S_.items(): save(r+'/structures.json',v)
def cs(p,h,rows):
    with open(P/p,'w',encoding='utf-8-sig',newline='') as f: c=csv.writer(f);c.writerow(h);c.writerows(rows)
d=lambda L_:' / '.join(x['display'] for x in L_);src=lambda x:' / '.join(x.get('checked_against',[]))
kind=lambda x:{'schematic':'모식도','source_model':'원본 모델','none':'그림 없음'}.get(x.get('image_type'),'있음' if x.get('images_2d') else '없음')
cs('01_뼈/bones.csv',['부위','뼈','설명','관절하는 뼈','표지점 (Landmarks)','2D 방향','3D','대조한 자료','전문가 검수'],[[b['region'],b['name']['display'],b['description'],', '.join(b['articulations']),d(b['landmarks']),', '.join(b['images_2d']),'있음' if b['model_3d']['glb'] else '',src(b),'미완료'] for b in X])
cs('02_근육/muscles.csv',['부위','근육','기시 (Origin)','정지 (Insertion)','정지 세부','움직임 (Action)','신경 (Nerve)','신경뿌리','비고','그림·3D','대조한 자료','전문가 검수'],[[m['region'],m['name']['display'],d(m['origin']),d(m['insertion']),' / '.join(x.get('detail','') for x in m['insertion'] if x.get('detail')),d(m['action']),d(m['nerve']),' / '.join(x['roots'] for x in m['nerve']),m['note'],kind(m) if m.get('image_type') else '있음',src(m),'미완료'] for m in M])
cs('03_신경/nerves.csv',['신경','신경얼기 위치','신경뿌리','지배 근육','감각과 그 밖의 지배 영역','그림','비고','대조한 자료','전문가 검수'],[[n['name']['display'],n['plexus_origin'],n['roots'],d(n['innervates']),n.get('supplies',''),{'schematic':'모식 경로'}.get(n.get('image_type'),kind(n)),n['note'],src(n),'미완료'] for n in V])
for r,v in S_.items(): cs(r+'/structures.csv',['구조','하는 일','2D 방향','뼈와 함께','3D','그림 종류','비고','원본','대조한 자료','전문가 검수'],[[t['name']['display'],t['function'],', '.join(t['images_2d']),'있음' if t['images_2d_with_bones'] else '','있음' if t['model_3d'] else '없음',kind(t),t['note'],t['source'],src(t),'미완료'] for t in v])
rows=list(csv.reader(open(B/'terms.csv',encoding='utf-8-sig')));h,rows=rows[0],rows[1:];seen={r[0] for r in rows}
for x in X+M+V+[t for v in S_.values() for t in v]+[l for b in X for l in b['landmarks']]:
    n=x.get('name',x)
    if n['en'] in seen: continue
    seen.add(n['en']);rows.append([n['en'],n['ko'],n['ko_old'],n['display'],'학회 용어집 확인 필요'])
cs('00_용어/terms.csv',h,rows);json.dump(log,open(A/'changes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('복사',cp,'뼈',len(X),'표지점',sum(len(b['landmarks']) for b in X),'근육',len(M),'새',len(add),'신경',len(V),'구조',{r:len(v) for r,v in S_.items()},'용어',len(rows),'고친 곳',len(log))
