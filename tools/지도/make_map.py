import json,sys,base64,os,collections,re
from pathlib import Path
W=Path(__file__).resolve().parent;P=Path(sys.argv[1]);J=lambda f:json.load(open(f,encoding='utf-8'));sys.path.insert(0,str(W.parent))
import organs
G=J(W/'groups.json');M=J(W/'meshes.json')
LN=[('01_뼈','뼈','#d8c39a'),('02_근육','근육','#b5493a'),('03_신경','신경','#f0c93c'),('04_뇌와척수','뇌와 척수','#dba79b'),('05_심장과혈관','심장과 혈관','#d8352b'),('06_내장기관','내장기관','#c77f5e'),('07_감각기관','감각기관','#e9e6e0'),('08_연골과인대','연골과 인대','#a9c4bf'),('09_치아','치아','#f2ead2')]
S6={'호흡기관':'lungs right_lung left_lung bronchial_tree trachea larynx','소화기관':'tongue esophagus stomach duodenum jejunum ileum large_intestine cecum appendix ascending_colon transverse_colon descending_colon rectum liver gallbladder bile_ducts pancreas submandibular_gland sublingual_gland parotid_gland uvula pharynx sigmoid_colon anal_canal','비뇨·생식기관':'kidney ureter urinary_bladder urinary_system prostate seminal_vesicle testis epididymis ductus_deferens male_urethra penis female_urethra','여성 생식기관(모식도)':'uterus uterine_tubes ovaries vagina female_reproductive_system'}
S8={'척주':'anterior_longitudinal_ligament posterior_longitudinal_ligament supraspinous_ligament nuchal_ligament intervertebral_disks ligamentum_flavum interspinous_ligament transverse_ligament_of_atlas','어깨와 팔꿉':'coracoacromial_ligament acromioclavicular_ligament coracoclavicular_ligament ulnar_collateral_ligament_of_elbow radial_collateral_ligament_of_elbow annular_ligament_of_radius glenohumeral_ligaments glenoid_labrum','후두와 인두':'thyroid_cartilage cricoid_cartilage arytenoid_cartilage epiglottis vocal_ligament conus_elasticus thyrohyoid_ligaments stylohyoid_ligament pterygomandibular_raphe pharyngeal_raphe','엉덩관절과 골반':'iliofemoral_ligament sacrotuberous_ligament sacrospinous_ligament inguinal_ligament iliotibial_tract acetabular_labrum pubofemoral_ligament ischiofemoral_ligament','무릎':'anterior_cruciate_ligament posterior_cruciate_ligament medial_collateral_ligament_of_knee lateral_collateral_ligament_of_knee patellar_ligament medial_meniscus lateral_meniscus','발목과 발':'anterior_talofibular_ligament posterior_talofibular_ligament calcaneofibular_ligament deltoid_ligament long_plantar_ligament calcaneal_tendon plantar_aponeurosis plantar_calcaneonavicular_ligament'}
used={i for g in G for i in g['items']};I=[]
nm=lambda a:[[x['ko'],x['en']] for x in a or []]
def pics(x): return list((x.get('images_2d_with_bones') or {}).values())[:1]+list((x.get('images_2d') or {}).values())
def src(x): return x.get('image_source') or x.get('source') or ''
for l,(d,_,_) in enumerate(LN):
    f=P/d/{'01_뼈':'bones.json','02_근육':'muscles.json','03_신경':'nerves.json'}.get(d,'structures.json')
    X=J(f)
    for x in X:
        if x['id'] not in used and x.get('image_type')!='none': continue
        n=x['name'];i=x['id'];r=x.get('region','');r=r.split('_',1)[-1]
        if d[:2]=='05': r='동맥' if 'arter' in i or i in('aorta','celiac_trunk','brachiocephalic_trunk','superficial_palmar_arch','deep_palmar_arch','pulmonary_trunk') else '정맥' if 'vein' in i or 'vena' in i else '림프계통' if i in('thoracic_duct','lymph_nodes') else '심장'
        if i in('coronary_arteries','cardiac_veins'): r='심장'
        if d[:2]=='06': r=next((k for k,v in S6.items() if i in v.split()),'샘과 림프기관')
        if d[:2] in('04','09'): r=''
        if d[:2]=='07': r='귀(모식도)' if i in('ear','auricle','external_acoustic_meatus','tympanic_membrane','auditory_ossicles','cochlea','vestibule_and_semicircular_canals','auditory_tube') else '눈'
        if d[:2]=='08': r=next((k for k,v in S8.items() if i in v.split()),'연골과 그 밖의 인대')
        q=dict(c=src(x) if len(src(x))<150 else src(x)[:147]+'…',g=pics(x),t=x.get('note',''))
        if d[:2]=='02': q.update(o=nm(x['origin']),i=nm(x['insertion']),a=nm(x['action']),n=[[y['id'],y['ko'],y.get('roots','')] for y in x['nerve']])
        elif d[:2]=='03': q.update(r=x['roots'],p=x.get('plexus_origin',''),m=[[y['id'],y['display'].split('_',1)[-1]] for y in x['innervates']],s=x.get('supplies',''))
        elif d[:2]=='01': q.update(e=x.get('description',''),j=x.get('articulations'),k=nm(x.get('landmarks')))
        else: q['f']=x.get('function','')
        I.append(dict(id=i,l=l,r=r,ko=n['ko'],old=n.get('ko_old',''),en=n['en'],sch='schematic' in str(x.get('image_type')),no=int(i not in used),d={k:v for k,v in q.items() if v}))
ix={o['id']:k for k,o in enumerate(I)};assert used<=set(ix),(used-set(ix))
o05=['심장','동맥','정맥'];o06=['호흡기관','소화기관','비뇨·생식기관','샘과 림프기관']
fc=collections.Counter()
for m in M: 
    for i in G[m['g']]['items']: fc[i]+=m['f']
box=[1e9]*3+[-1e9]*3;gg=[]
for g in G: gg.append(dict(i=[ix[i] for i in g['items']],p=ix[min(g['items'],key=lambda i:fc[i])],k=g['kind'],s=g['side'],x=int(g['mir']),z=0,m=[]))
for m in M:
    g=gg[m['g']];b=m['b'];g['z']=max(g['z'],round(max(b[3]-b[0],b[4]-b[1],b[5]-b[2]),1))
    for k in range(3): box[k]=min(box[k],b[k]);box[k+3]=max(box[k+3],b[k+3])
w=max(-box[0],box[3]);box[0],box[3]=-w,w
K={k:[v[0],v[1]] for k,v in organs.C.items()};K['bone']=[[.72,.60,.42],[.50,.37,.22]];K['muscle']=[[.507,.124,.089],[.30,.05,.04]];K['nerve']=[[.95,.70,.16],[.70,.46,.08]]
z=(W/'data.z').read_bytes();t=(W/'page.html').read_text(encoding='utf-8')
def out(local):
    J2=[dict(o,d={k:v for k,v in o['d'].items() if local or k!='g'}) for o in I]
    meta=json.dumps(dict(L=[dict(n=n,c=c) for _,n,c in LN],I=J2,G=gg,M=M,K=K,box=box,size=len(z)),ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    return t.replace('/*META*/null',meta).replace('/*PICS*/false','true' if local else 'false').replace('/*DATA*/','<script type="text/plain" id="data">'+base64.b64encode(z).decode()+'</script>' if local else '')
(W/'해부학지도.html').write_text(out(True),encoding='utf-8');(W/'web').mkdir(exist_ok=True);(W/'web/index.html').write_text(out(False),encoding='utf-8');(W/'web/body.bin').write_bytes(z)
print('구조',len(I),collections.Counter(LN[o['l']][1] for o in I),'파일',round((W/'해부학지도.html').stat().st_size/1e6,1),'MB web',round((W/'web/index.html').stat().st_size/1e6,2));print([o['id'] for k,o in enumerate(I) if not o['no'] and not any(g['p']==k for g in gg)])
