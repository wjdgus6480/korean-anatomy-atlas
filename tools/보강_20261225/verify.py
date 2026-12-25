import json,re,sys
from pathlib import Path
P=Path(sys.argv[1]);J=lambda p:json.load(open(P/p,encoding='utf-8'))
g=re.sub(r'\s+',' ',open('book/grayp.txt',encoding='utf-8',errors='ignore').read()).lower();o=re.sub(r'\s+',' ',open('aug/os_muscles.txt',encoding='utf-8').read()).lower()
bad=[]
def files(x):
    for k in('images_2d','images_2d_with_bones'):
        for f in x.get(k,{}).values():
            if not (P/f).exists(): bad.append(f)
    m=(x.get('model_3d') or {}).get('glb')
    if m and not (P/m).exists(): bad.append(m)
A=[]
for f in['01_뼈/bones.json','02_근육/muscles.json','03_신경/nerves.json']+[f'{r}/structures.json' for r in('04_뇌와척수','05_심장과혈관','06_내장기관','07_감각기관','08_연골과인대','09_치아')]: A+=J(f)
for x in A: files(x)
print('없는 파일',bad)
B=J('01_뼈/bones.json');miss={}
for b in B:
    for l in b['landmarks']:
        e=re.sub(r'\(.*?\)','',l['en'].lower()).split(' of ')[0].strip()
        if e not in g: miss.setdefault(l['en'],[]).append(b['id'])
print('Gray에 같은 이름 없음',len(miss));[print('  ',k,v[:3]) for k,v in miss.items()]
for m in J('02_근육/muscles.json'):
    e=re.sub(r' \((hand|foot)\)','',m['name']['en'].lower())
    if any('Gray' in c for c in m['checked_against']) and e not in g: print('Gray 이름 확인',m['name']['en'])
print('OpenStax 근육',sum(any('OpenStax' in c for c in m['checked_against']) for m in J('02_근육/muscles.json')),'/',len(J('02_근육/muscles.json')))
for n in J('03_신경/nerves.json'):
    if not(n['roots'] and n['plexus_origin'] and (n.get('supplies') or n['innervates'])): print('빈칸',n['id'],n['roots'],n['plexus_origin'],bool(n.get('supplies')),len(n['innervates']))
# 고친 근육의 교재 문장
for k in ['flexor hallucis longus','tibialis anterior','adductor hallucis','popliteus','extensor digitorum longus','plantar interossei','dorsal interossei','flexor digitorum profundus','semispinalis capitis']:
    for m in list(re.finditer(k,o))[:2]: print('OS>',o[max(0,m.start()-160):m.end()+260]);
