# 뼈를 원래 위치대로 조립한 그림과 GLB. 사용: python -X utf8 -I assembly.py <OBJ 폴더> <출력 루트> <동시 실행 수>
import sys,json,importlib.util
from pathlib import Path
from multiprocessing import Pool
import numpy as np
s=importlib.util.spec_from_file_location('atlas',Path(__file__).with_name('atlas.py'));A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
CART=['FJ3333','FJ3335','FJ3337','FJ3339','FJ3341','FJ3343','FJ3345','FJ3239','FJ3242','FJ3245','FJ3248','FJ3251','FJ3254','FJ3255']
SETS=[('Skeleton_전신뼈대(전신골격)',None,1,['anterior','posterior','lateral']),('Skull_머리뼈(두개골)',['01_머리뼈'],1,['anterior','posterior','lateral','superior','inferior']),('Vertebral column_척주(척추)',['02_척추'],1,['anterior','posterior','lateral']),('Thoracic cage_가슴우리(흉곽)',['03_가슴','T'],1,['anterior','posterior','lateral']),
('Upper limb_팔(상지)',['04_팔','05_손'],0,['anterior','posterior','lateral']),('Hand_손(수부)',['05_손'],0,['anterior','posterior']),('Pelvis_골반(골반)',['P'],1,['anterior','posterior','superior']),('Lower limb_다리(하지)',['06_다리','07_발','hip'],0,['anterior','posterior','lateral']),('Foot_발(족부)',['07_발'],0,['superior','inferior','medial','lateral'])]
def job(a):
    ob,root,(name,rg,both,views),w=a;C=[o for o in json.load(open(Path(__file__).with_name('catalog.json'),encoding='utf-8')) if o['kind']=='bone'];P=[]
    for o in C:
        ok=rg is None or o['region'] in rg or ('T' in rg and o['id'][0]=='t' and o['id'][1].isdigit()) or ('P' in rg and o['id'] in('hip_bone','sacrum')) 
        if name.startswith('Skull') and o['id']=='hyoid_bone': ok=False
        if ok: P+=[(p[0],p[1],p[2]) for p in o['parts']]+([(l,'','left '+o['en']) for l in o['left']] if both else [])
    if rg is None or 'T' in rg: P+=[(c,'','costal cartilage') for c in CART]
    d2=Path(root)/'01_뼈/2D/00_조립'/name;d3=Path(root)/'01_뼈/3D/00_조립'/name;sfx='' if both else '_right';R=[A.rb.load(Path(ob)/f'{p[0]}.obj') for p in P]
    if w=='glb':
        d3.mkdir(parents=True,exist_ok=True);g=d3/f'{name}{sfx}.glb'
        if not g.exists(): A._imp('render_muscles').glb([(v,f,p) for (v,f),p in zip(R,P)],g,name,{"name":"bone","pbrMetallicRoughness":{"baseColorFactor":[.76,.63,.42,1],"metallicFactor":0,"roughnessFactor":.65}})
    else:
        d2.mkdir(parents=True,exist_ok=True);q=d2/f'{name}{sfx}_{w}.png'
        if not q.exists():
            R=[A.refine(v,f,12000) for v,f in R];off=np.cumsum([0]+[len(v) for v,_ in R]);A.render(np.vstack([v for v,_ in R]),np.vstack([f+off[i] for i,(_,f) in enumerate(R)]),w,q)
    return name,w,len(P)
if __name__=='__main__':
    ob,root,n=sys.argv[1:];J=[(ob,root,s,w) for s in SETS for w in s[3]+['glb']]
    with Pool(int(n)) as p:
        for r in p.imap_unordered(job,J): print(*r,flush=True)
