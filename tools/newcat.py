# 원본 모델에 있으나 빠져 있던 구조의 목록(new_muscles.json, new_organs.json)을 만든다
import json,re,collections
from pathlib import Path
J=lambda f:json.load(open(f,encoding='utf-8'));V=dict(a='anterior',p='posterior',l='lateral',m='medial',s='superior',i='inferior')
el=collections.defaultdict(set);cid={}
for f in('isa_element_parts.txt','partof_element_parts.txt'):
    for l in Path('../meta',f).read_text(encoding='utf-8').splitlines()[1:]:
        c,n,e=l.split('\t')[:3];el[e].add(n);cid[n]=c
cnt=collections.Counter(n for v in el.values() for n in v)
lab=lambda e:min(el[e],key=lambda n:(cnt[n],len(n)))
O=J('organs.json');oid={o['id']:o for o in O}
MU='''01_머리와목|Superior pharyngeal constrictor|위인두수축근|상인두수축근|FJ2759|pla
01_머리와목|Middle pharyngeal constrictor|중간인두수축근|중인두수축근|FJ2742|pla
01_머리와목|Inferior pharyngeal constrictor|아래인두수축근|하인두수축근|FJ2752|pla
01_머리와목|Stylopharyngeus|붓인두근|경돌인두근|FJ2758|pla
01_머리와목|Salpingopharyngeus|귀관인두근|이관인두근|FJ2757|pla
01_머리와목|Palatopharyngeus|입천장인두근|구개인두근|FJ2755|pla
01_머리와목|Levator veli palatini|입천장올림근|구개거근|FJ2753|pla
01_머리와목|Tensor veli palatini|입천장긴장근|구개장근|FJ2760|pla
01_머리와목|Cricothyroid|반지방패근|윤상갑상근|FJ2799 FJ2801|alp
01_머리와목|Posterior cricoarytenoid|뒤반지모뿔근|후윤상피열근|FJ2800|pla
01_머리와목|Lateral cricoarytenoid|가쪽반지모뿔근|외측윤상피열근|FJ2796|lpa
01_머리와목|Transverse arytenoid|가로모뿔근|횡피열근|FJ2809|pls-
01_머리와목|Oblique arytenoid|빗모뿔근|사피열근|FJ2798|pla
01_머리와목|Aryepiglotticus|모뿔후두덮개근|피열후두개근|FJ2791|lpa
01_머리와목|Thyroarytenoid|방패모뿔근|갑상피열근|FJ2802 FJ2803|lpa
01_머리와목|Vocalis|성대근|성대근|FJ2806|lsa
02_몸통|Rotatores cervicis|목돌림근|경회선근|FJ1524|pla
02_몸통|Rotatores thoracis|등돌림근|흉회선근|FJ1525|pla
02_몸통|Rotatores lumborum|허리돌림근|요회선근|FJ1522|pla
02_몸통|Interspinales cervicis|목가시사이근|경극간근|FJ1552|pla
02_몸통|Interspinales thoracis|등가시사이근|흉극간근|FJ1551|pla
02_몸통|Interspinales lumborum|허리가시사이근|요극간근|FJ1550|pla
02_몸통|Anterior cervical intertransversarii|앞목가로돌기사이근|전경횡돌간근|FJ1549|apl
02_몸통|Posterior cervical intertransversarii|뒤목가로돌기사이근|후경횡돌간근|FJ1553|pla
02_몸통|Medial lumbar intertransversarii|안쪽허리가로돌기사이근|내측요횡돌간근|FJ1548|pla
02_몸통|Lateral lumbar intertransversarii|가쪽허리가로돌기사이근|외측요횡돌간근|FJ1547|pla
02_몸통|Levatores costarum|갈비올림근|늑골거근|FJ1462 FJ1463|pla
02_몸통|Innermost intercostal|맨속갈비사이근|최내늑간근|FJ1454|lap'''
M=[]
for l in MU.split('\n'):
    r,en,ko,old,fj,vs=l.split('|');mid=vs[-1]=='-';vs=vs.strip('-')
    M.append(dict(kind='muscle',region=r,en=en,ko=ko,old=old,best=V[vs[0]],views=[V[c] for c in vs],parts=[[f,cid[lab(f)],lab(f)] for f in fj.split()],left=[],name=f'{en}_{ko}'+(f'({old})' if old!=ko else ''),id=re.sub(r'\W+','_',en.lower()),suffix='' if mid else '_right'))
    print(en,[(p[0],p[2]) for p in M[-1]['parts']])
car=[]
for i in('thyroid_cartilage','cricoid_cartilage','arytenoid_cartilage'):
    ps=[p for p in oid[i]['parts']];R=[p for p in ps if 'left' not in p[2]];L=[p[0] for p in ps if 'left' in p[2]]
    if i=='arytenoid_cartilage' and not L: L=[e for e in el if lab(e)=='left arytenoid cartilage']
    car.append(dict(kind='bone',region='연골',id=i,parts=[[p[0],'',p[2]] for p in R],left=L));print(i,R,L)
json.dump([x for x in J('catalog.json') if x['kind']=='bone']+car+M,open('new_muscles.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
OR='''03_신경/01_뇌신경|Frontal nerve|이마신경|전두신경|FJ1341 FJ1376 FJ1377|nerve|sla|R
03_신경/01_뇌신경|Supraorbital nerve|눈확위신경|안와상신경|FJ1376|nerve|sla|R
03_신경/01_뇌신경|Supratrochlear nerve|도르래위신경|활차상신경|FJ1377|nerve|sla|R
03_신경/01_뇌신경|Lacrimal nerve|눈물샘신경|누선신경|FJ1351|nerve|sla|R
03_신경/01_뇌신경|Nasociliary nerve|코섬모체신경|비모양체신경|FJ1361 FJ1347 FJ1333 FJ1366 FJ1369|nerve|sla|R
03_신경/01_뇌신경|Ciliary ganglion and short ciliary nerves|섬모체신경절과 짧은섬모체신경|모양체신경절과 단모양체신경|FJ1339 FJ1370|nerve|lsa|R
04_뇌와척수|Anterior commissure|앞맞교차|전교련|FJ1734|white|als|
04_뇌와척수|Mammillary bodies|유두체|유두체|FJ1768 FJ1815|brain|ail|
04_뇌와척수|Geniculate bodies|무릎체|슬상체|FJ1766 FJ1813 FJ1816 FJ1816M|brain|pls|
04_뇌와척수|Superior and inferior colliculi|위·아래둔덕|상·하구|FJ1779 FJ1826 FJ1762 FJ1810|brain|pls|
04_뇌와척수|Choroid plexus of lateral ventricles|가쪽뇌실 맥락얼기|측뇌실 맥락총|FJ1755 FJ1803|gland|lsa|
04_뇌와척수|Tentorium cerebelli|소뇌천막|소뇌천막|FJ1843|ligament|slp|
05_심장과혈관|Common carotid artery|온목동맥|총경동맥|FJ3483 FJ3564|artery|al|
05_심장과혈관|Brachiocephalic trunk|팔머리동맥|완두동맥|FJ3417|artery|al|
05_심장과혈관|Vertebral artery|척추동맥|추골동맥|FJ1725|artery|alp|R
05_심장과혈관|Thyrocervical trunk|갑상목동맥|갑상경동맥|FJ2307|artery|al|R
05_심장과혈관|Costocervical trunk|갈비목동맥|늑경동맥|FJ2276|artery|al|R
05_심장과혈관|Internal thoracic artery|속가슴동맥|내흉동맥|FJ1937 FJ1972|artery|al|?
05_심장과혈관|Superficial palmar arch|얕은손바닥동맥활|천장동맥궁|FJ2300|artery|ai|R
05_심장과혈관|Deep palmar arch|깊은손바닥동맥활|심장동맥궁|FJ2279|artery|ai|R
05_심장과혈관|External iliac artery|바깥엉덩동맥|외장골동맥|FJ3466 FJ3567|artery|al|
05_심장과혈관|Internal iliac artery|속엉덩동맥|내장골동맥|FJ3569|artery|al|R
05_심장과혈관|Plantar arch|발바닥동맥활|족저동맥궁|FJ2169|artery|is|R
05_심장과혈관|Internal jugular vein|속목정맥|내경정맥|FJ3585|vein|al|R
05_심장과혈관|Brachiocephalic veins|팔머리정맥|완두정맥|FJ3583 @left brachiocephalic vein|vein|al|
05_심장과혈관|Superior mesenteric vein|위창자간막정맥|상장간막정맥|FJ3647|vein|al|
05_심장과혈관|Inferior mesenteric vein|아래창자간막정맥|하장간막정맥|FJ3443|vein|al|
05_심장과혈관|Splenic vein|지라정맥|비정맥|FJ3641|vein|as|
06_내장기관|Uvula|목젖|구개수|FJ2762|tongue|apl|
06_내장기관|Testis|고환|정소|FJ3142|gland|al|R
06_내장기관|Epididymis|부고환|부정소|FJ3141|gland|pl|R
06_내장기관|Ductus deferens|정관|수정관|FJ3140|gut|alp|R
06_내장기관|Male urethra|남성 요도|남성 요도|FJ3148|gut|la|
08_연골과인대|Iliotibial tract|엉덩정강띠|장경인대|FJ1423|ligament|lap|R
08_연골과인대|Calcaneal tendon|발꿈치힘줄|종골건|FJ1405|tendon|pl|R
08_연골과인대|Linea alba|백색선|백선|FJ1448|ligament|al|
08_연골과인대|Vocal ligament|성대인대|성대인대|FJ2805|ligament|sl|R
08_연골과인대|Conus elasticus|탄력원뿔|탄성원추|FJ2794|ligament|las|R
08_연골과인대|Thyrohyoid ligaments|방패목뿔인대|갑상설골인대|FJ2790 FJ2779 FJ2797|ligament|alp|
08_연골과인대|Stylohyoid ligament|붓목뿔인대|경돌설골인대|FJ2764|ligament|la|R
08_연골과인대|Pterygomandibular raphe|날개아래턱솔기|익돌하악봉선|FJ2756|ligament|la|R
08_연골과인대|Pharyngeal raphe|인두솔기|인두봉선|FJ2749|ligament|pl|'''
N=[]
for l in OR.split('\n'):
    r,en,ko,old,q,k,vs,sd=l.split('|');fs=[]
    if '@' in q:
        q,n=q.split('@');fs=[e for e in el if n in el[e]]
    fs=q.split()+fs;ps=[[f,k,lab(f)] for f in fs]
    if any('left' in p[2] for p in ps) and any('right' in p[2] for p in ps): sd=''
    o=dict(release='4.0',kind='nerve' if k=='nerve' else 'organ',region=r,en=en,ko=ko,old=old,name=f'{en}_{ko}'+(f'({old})' if old!=ko else ''),id=re.sub(r'\W+','_',en.lower()),suffix='_right' if sd=='R' else '',views=[V[c] for c in vs],parts=ps)
    assert o['id'] not in oid
    if k in('artery','vein','ligament','tendon'): o['ctx']=20
    N.append(o);print(o['id'],[(p[0],p[2]) for p in ps])
json.dump(N,open('new_organs.json','w',encoding='utf-8'),ensure_ascii=False,indent=1);print(len(M),len(N))
