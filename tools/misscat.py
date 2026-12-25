# 원본에 없어 직접 그린 구조의 목록을 organs.json에 덧붙임: python misscat.py <missing.py 출력 폴더>  (organcat.py 다음에 실행)
import json,re,sys
from pathlib import Path
D=Path(sys.argv[1]);V=dict(a='anterior',p='posterior',l='lateral',m='medial',s='superior',i='inferior')
BN=[o for o in json.load(open('catalog.json',encoding='utf-8')) if o['kind']=='bone'];VT=[o['id'] for o in BN if 'vertebra' in o['id'] or o['id'] in('atlas','axis')]
FT=['tibia','fibula','talus','calcaneus','navicular','cuboid','medial_cuneiform'];SH=['scapula','clavicle','humerus'];EL=['humerus','radius','ulna'];KN=['femur','tibia','fibula','patella'];PV=['hip_bone','sacrum','femur'];SK=['temporal_bone','sphenoid_bone','occipital_bone','parietal_bone','frontal_bone','zygomatic_bone','maxilla','mandible']
B=dict(KN=KN,K2=['femur','tibia','fibula'],TB=['tibia','fibula'],FT=FT,SH=SH,EL=EL,PV=PV,SP=VT+['sacrum'],CS=VT[:7]+['occipital_bone'],SK=SK,NK=VT[:7]+['mandible','hyoid_bone','clavicle'],PL=['hip_bone','sacrum'],LP=VT[18:]+['sacrum','hip_bone'],MN=['mandible'],MX=['maxilla'])
T='''06_내장기관|Thyroid gland|갑상샘|갑상선|lung|aps|NK|M|thyroid_gland|갑상샘호르몬과 칼시토닌을 내어 물질대사와 혈액 칼슘을 조절
06_내장기관|Parotid gland|귀밑샘|이하선|gland|lam|SK|R|parotid_gland|침을 만드는 가장 큰 침샘. 귀밑샘관으로 입안에 침을 보냄
06_내장기관|Uterus|자궁|자궁|gut|als|PL|M|uterus|수정란이 자리 잡아 자라는 곳
06_내장기관|Uterine tubes|자궁관|난관|gut|as|PL|M|uterine_tubes|난자를 자궁으로 옮기며 수정이 일어나는 곳
06_내장기관|Ovaries|난소|난소|white|as|PL|M|ovaries|난자와 여성호르몬을 만듦
06_내장기관|Vagina|질|질|tongue|al|PL|M|vagina|자궁과 몸 밖을 잇는 근육성 관
06_내장기관|Female reproductive system|여성 생식기관|여성 생식기계|gut|asl|PL|M|uterus:gut,uterine_tubes:gut,ovaries:white,vagina:tongue|난소, 자궁관, 자궁, 질을 함께 나타낸 전체
07_감각기관|Ear|귀|귀|cartilage|asl||R|auricle:skin,external_acoustic_meatus:skin,tympanic_membrane:cartilage,auditory_ossicles:tooth,cochlea:eye,semicircular_canals:eye,auditory_tube:tongue|소리를 듣고 몸의 평형을 느낌. 바깥귀, 가운데귀, 속귀로 나뉨
07_감각기관|Auricle|귓바퀴|이개|skin|lap|SK|R|auricle|소리를 모아 바깥귀길로 보냄
07_감각기관|External acoustic meatus|바깥귀길|외이도|skin|asl||R|external_acoustic_meatus|소리를 고막까지 전달
07_감각기관|Tympanic membrane|고막|고막|cartilage|la||R|tympanic_membrane|소리에 떨려 귓속뼈로 진동을 전달
07_감각기관|Auditory ossicles|귓속뼈|이소골|tooth|asl||R|auditory_ossicles|망치뼈, 모루뼈, 등자뼈가 고막의 진동을 속귀로 전달
07_감각기관|Cochlea|달팽이|와우|eye|lam||R|cochlea|소리 진동을 신경 신호로 바꿈
07_감각기관|Vestibule and semicircular canals|안뜰과 반고리뼈관|전정과 골반규관|eye|las||R|semicircular_canals|머리의 기울기와 회전을 느껴 평형을 유지
07_감각기관|Auditory tube|귀관|이관|tongue|asl||R|auditory_tube|가운데귀와 코인두를 이어 고막 안팎의 압력을 맞춤
08_연골과인대|Anterior cruciate ligament|앞십자인대|전방십자인대|ligament|al|K2|R|anterior_cruciate_ligament|정강뼈가 앞으로 밀리는 것과 지나친 안쪽돌림을 막음
08_연골과인대|Posterior cruciate ligament|뒤십자인대|후방십자인대|ligament|pl|K2|R|posterior_cruciate_ligament|정강뼈가 뒤로 밀리는 것을 막음
08_연골과인대|Medial collateral ligament of knee|무릎 안쪽곁인대|슬관절 내측측부인대|ligament|ma|KN|R|medial_collateral_ligament|무릎이 안쪽으로 꺾이는 것(가쪽 벌어짐 힘)을 막음
08_연골과인대|Lateral collateral ligament of knee|무릎 가쪽곁인대|슬관절 외측측부인대|ligament|la|KN|R|lateral_collateral_ligament|무릎이 가쪽으로 꺾이는 것(안쪽 벌어짐 힘)을 막음
08_연골과인대|Patellar ligament|무릎인대|슬개인대|ligament|al|KN|R|patellar_ligament|넙다리네갈래근의 힘을 정강뼈거친면에 전달
08_연골과인대|Medial meniscus|안쪽반달|내측반월판|cartilage|sam|TB|R|medial_meniscus|정강뼈 안쪽관절융기 위에서 충격을 나누고 관절을 안정시킴. C자 모양
08_연골과인대|Lateral meniscus|가쪽반달|외측반월판|cartilage|sal|TB|R|lateral_meniscus|정강뼈 가쪽관절융기 위에서 충격을 나누고 관절을 안정시킴. O자에 가까운 모양
08_연골과인대|Anterior talofibular ligament|앞목말종아리인대|전거비인대|ligament|la|FT|R|anterior_talofibular_ligament|목말뼈가 앞으로 밀리는 것과 안쪽번짐을 막음. 발목을 삘 때 가장 잘 다침
08_연골과인대|Posterior talofibular ligament|뒤목말종아리인대|후거비인대|ligament|pl|FT|R|posterior_talofibular_ligament|목말뼈가 뒤로 밀리는 것을 막음
08_연골과인대|Calcaneofibular ligament|발꿈치종아리인대|종비인대|ligament|lp|FT|R|calcaneofibular_ligament|발목의 안쪽번짐을 막음
08_연골과인대|Deltoid ligament|세모인대|삼각인대|ligament|ma|FT|R|deltoid_ligament|발목 안쪽을 받치고 가쪽번짐을 막음
08_연골과인대|Coracoacromial ligament|부리봉우리인대|오훼견봉인대|ligament|as|SH|R|coracoacromial_ligament|위팔뼈머리 위를 덮는 지붕을 이룸
08_연골과인대|Acromioclavicular ligament|봉우리빗장인대|견봉쇄골인대|ligament|sa|SH|R|acromioclavicular_ligament|봉우리빗장관절의 앞뒤 흔들림을 막음
08_연골과인대|Coracoclavicular ligament|부리빗장인대|오훼쇄골인대|ligament|ap|SH|R|coracoclavicular_ligament|빗장뼈가 위로 들리는 것을 막음. 마름모인대와 원뿔인대로 이루어짐
08_연골과인대|Ulnar collateral ligament of elbow|팔꿉 안쪽곁인대|주관절 내측측부인대|ligament|ma|EL|R|ulnar_collateral_ligament|팔꿉이 벌어지는 힘(밖굽이 힘)을 버팀
08_연골과인대|Radial collateral ligament of elbow|팔꿉 가쪽곁인대|주관절 외측측부인대|ligament|la|EL|R|radial_collateral_ligament|팔꿉이 모이는 힘(안굽이 힘)을 버팀
08_연골과인대|Annular ligament of radius|노뼈머리띠인대|요골윤상인대|ligament|als|EL|R|annular_ligament_of_radius|노뼈머리를 감싸 엎침과 뒤침 때 제자리에 잡아 둠
08_연골과인대|Iliofemoral ligament|엉덩넙다리인대|장골대퇴인대|ligament|al|PV|R|iliofemoral_ligament|엉덩관절의 지나친 폄을 막음
08_연골과인대|Sacrotuberous ligament|엉치결절인대|천골결절인대|ligament|pm|PV|R|sacrotuberous_ligament|엉치뼈 아래쪽이 뒤로 들리는 것을 막고 작은궁둥구멍을 이룸
08_연골과인대|Sacrospinous ligament|엉치가시인대|천골극인대|ligament|pm|PV|R|sacrospinous_ligament|큰궁둥구멍과 작은궁둥구멍을 나눔
08_연골과인대|Anterior longitudinal ligament|앞세로인대|전종인대|ligament|al|SP|M|anterior_longitudinal_ligament|척주의 지나친 폄을 막음
08_연골과인대|Posterior longitudinal ligament|뒤세로인대|후종인대|ligament|pl|SP|M|posterior_longitudinal_ligament|척주의 지나친 굽힘과 척추사이원반이 뒤로 밀리는 것을 막음
08_연골과인대|Supraspinous ligament|가시끝인대|극상인대|ligament|pl|SP|M|supraspinous_ligament|가시돌기 끝을 이어 척주의 지나친 굽힘을 막음
08_연골과인대|Nuchal ligament|목덜미인대|항인대|ligament|lp|CS|M|nuchal_ligament|머리를 뒤에서 받치고 목 근육이 붙는 자리가 됨
09_치아|Upper third molar|위턱 셋째큰어금니|상악 제3대구치|tooth|lmi||R|upper_third_molar|
09_치아|Lower third molar|아래턱 셋째큰어금니|하악 제3대구치|tooth|lms||R|lower_third_molar|'''
SUB={'parotid_gland':['Right parotid gland','Right parotid duct'],'auditory_ossicles':['Right malleus','Right incus','Right stapes'],'semicircular_canals':['Right vestibule','Right anterior semicircular canal','Right posterior semicircular canal','Right lateral semicircular canal','Right canal to cochlea'],'uterine_tubes':['Uterine tube, right side','Uterine tube, left side'],'ovaries':['Ovary, right side','Ovary, left side']}
O=[o for o in json.load(open('organs.json',encoding='utf-8')) if not o.get('drawn')];desc={}
for l in T.splitlines():
    rg,en,ko,old,col,vs,b,sd,src,fn=l.split('|');P=[]
    for x in src.split(','):
        k,_,c=x.partition(':');fs=sorted(D.glob(k+'__*.obj'));assert fs,k
        for i,f in enumerate(fs): n=SUB[k][i] if k in SUB else ('Right ' if sd=='R' else '')+k.replace('_',' ');P.append([f.as_posix(),c or col,n+' (schematic)'])
    i=re.sub(r'\W+','_',en.lower());o=dict(drawn=True,release='schematic',kind='organ',region=rg,en=en,ko=ko,old=old,name=f'{en}_{ko}'+(f'({old})' if old!=ko else ''),id=i,suffix='_right_schematic' if sd=='R' else '_schematic',views=[V[x] for x in vs],parts=P)
    if b and i!='posterior_longitudinal_ligament': o.update(ctx=1,bones=B[b])  # 뒤세로인대는 뼈에 가려 보이지 않음
    if b in('KN','K2','TB','FT','EL','SH','PV'): o['crop']={'KN':45,'K2':45,'TB':30,'FT':38,'EL':38,'SH':45,'PV':60}[b]
    O.append(o);desc[i]=fn
O.append(dict(drawn=True,release='schematic',kind='muscle',region='02_근육/06_골반과엉덩이',en='Psoas minor',ko='작은허리근',old='소요근',name='Psoas minor_작은허리근(소요근)',id='psoas_minor',suffix='_right_schematic',views=['anterior','lateral'],ctx=1,bones=B['LP'],parts=[[(D/'psoas_minor__00.obj').as_posix(),'muscle','Right psoas minor (schematic)']]))
assert len({o['id'] for o in O})==len(O);json.dump(O,open('organs.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
X=[l for l in open('desc.txt',encoding='utf-8').read().splitlines() if l.split('|')[0] not in desc];open('desc.txt','w',encoding='utf-8').write('\n'.join(X+[f'{k}|{v}' for k,v in desc.items() if v])+'\n');print('전체',len(O),'직접 그린 것',sum(bool(o.get('drawn')) for o in O))
