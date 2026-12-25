# 신경 목록(nerves_cat.json) 만들기: python nervecat.py <신경 OBJ 폴더> <왼쪽 거울상 OBJ 폴더>
import sys,json
from pathlib import Path
import organs as og
ND,LD=Path(sys.argv[1]),Path(sys.argv[2]);CT=json.load(open('catalog.json',encoding='utf-8'))
reg=lambda r:[o['id'] for o in CT if o['region']==r and o['kind']=='bone']
HAND,FOOT,SK=reg('05_손'),reg('07_발'),reg('01_머리뼈')
V=og.at.VERT;SH=V[2:8]+['scapula','clavicle','humerus','rib_01','rib_02'];RB=[f'rib_{i:02d}' for i in range(1,13)]
B={'SK':SK,'C+T':V[:20]+RB+['clavicle'],'C+SKS':V[:10]+['temporal_bone','occipital_bone','mandible','clavicle','scapula'],'SH':SH,'SH+R':SH+RB+V[7:19],'ARM':['scapula','clavicle','humerus','radius','ulna']+HAND,'T':V[7:20]+RB,'PEL':V[19:]+['sacrum','hip_bone','femur'],'LEG':['femur','tibia','fibula','patella']+FOOT,'FOOT':FOOT,'SHB':V[2:8]+['scapula','clavicle','rib_01','rib_02'],'PL':V[20:]+['sacrum','hip_bone'],'HY':V[:7]+['hyoid_bone','mandible'],'CV':V[:9]+['clavicle'],'CO':V[:4]+['occipital_bone'],'VS':V+['sacrum'],'TL':V[17:]+['sacrum','hip_bone','rib_12'],'S2':['temporal_bone','sphenoid_bone','occipital_bone'],'S3':['mandible','hyoid_bone','sphenoid_bone'],'TH':['sacrum','hip_bone','femur','patella']}
T='''facial_nerve|01_뇌신경|Facial nerve|얼굴신경|안면신경|la|SK|VII|표정근
vagus_nerve|01_뇌신경|Vagus nerve|미주신경|미주신경|al|C+T|X|후두·인두, 가슴과 배의 내장
accessory_nerve|01_뇌신경|Accessory nerve|더부신경|부신경|lp|C+SKS|XI|목빗근, 등세모근
brachial_plexus|02_팔|Brachial plexus|팔신경얼기|상완신경총|ap|SHB|C5–T1|팔과 팔이음뼈
suprascapular_nerve|02_팔|Suprascapular nerve|어깨위신경|견갑상신경|pa|SHB||
long_thoracic_nerve|02_팔|Long thoracic nerve|긴가슴신경|장흉신경|la|SH+R||
thoracodorsal_nerve|02_팔|Thoracodorsal nerve|가슴등신경|흉배신경|pa|SH+R||
axillary_nerve|02_팔|Axillary nerve|겨드랑신경|액와신경|pl|SH||
musculocutaneous_nerve|02_팔|Musculocutaneous nerve|근육피부신경|근피신경|al|ARM||
radial_nerve|02_팔|Radial nerve|노신경|요골신경|pal|ARM||
deep_branch_of_radial_nerve|02_팔|Deep branch of radial nerve|노신경 깊은가지|요골신경 심지|lap|ARM||
posterior_interosseous_nerve|02_팔|Posterior interosseous nerve|뒤뼈사이신경|후골간신경|pl|ARM||
median_nerve|02_팔|Median nerve|정중신경|정중신경|al|ARM||
anterior_interosseous_nerve|02_팔|Anterior interosseous nerve|앞뼈사이신경|전골간신경|al|ARM||
ulnar_nerve|02_팔|Ulnar nerve|자신경|척골신경|apm|ARM||
phrenic_nerve|03_몸통|Phrenic nerve|가로막신경|횡격막신경|al|C+T||
intercostal_nerves|03_몸통|Intercostal nerves|갈비사이신경|늑간신경|pal|T||
subcostal_nerve|03_몸통|Subcostal nerve|갈비밑신경|늑하신경|pl|T||
lumbar_plexus|04_골반과다리|Lumbar plexus|허리신경얼기|요신경총|al|PL|L1–L4|허리근, 넙다리 앞쪽과 안쪽
sacral_plexus|04_골반과다리|Sacral plexus|엉치신경얼기|천골신경총|ap|PL|L4–S4|볼기, 넙다리 뒤쪽, 종아리와 발
femoral_nerve|04_골반과다리|Femoral nerve|넙다리신경|대퇴신경|al|TH||
saphenous_nerve|04_골반과다리|Saphenous nerve|두렁신경|복재신경|am|LEG|L3–L4|종아리 안쪽 피부(감각신경)
obturator_nerve|04_골반과다리|Obturator nerve|폐쇄신경|폐쇄신경|am|TH||
lateral_femoral_cutaneous_nerve|04_골반과다리|Lateral femoral cutaneous nerve|가쪽넙다리피부신경|외측대퇴피신경|al|PEL|L2–L3|넙다리 가쪽 피부(감각신경)
superior_gluteal_nerve|04_골반과다리|Superior gluteal nerve|위볼기신경|상둔신경|pl|PL||
inferior_gluteal_nerve|04_골반과다리|Inferior gluteal nerve|아래볼기신경|하둔신경|pl|PL||
pudendal_nerve|04_골반과다리|Pudendal nerve|음부신경|음부신경|pm|PL||
sciatic_nerve|04_골반과다리|Sciatic nerve|궁둥신경|좌골신경|pl|TH|L4–S3|넙다리 뒤쪽 근육, 정강신경과 온종아리신경으로 이어짐
tibial_nerve|04_골반과다리|Tibial nerve|정강신경|경골신경|pm|LEG||
common_fibular_nerve|04_골반과다리|Common fibular nerve|온종아리신경|총비골신경|pla|LEG|L4–S2|깊은·얕은종아리신경으로 갈라짐
deep_fibular_nerve|04_골반과다리|Deep fibular nerve|깊은종아리신경|심비골신경|al|LEG||
superficial_fibular_nerve|04_골반과다리|Superficial fibular nerve|얕은종아리신경|천비골신경|la|LEG||
medial_plantar_nerve|04_골반과다리|Medial plantar nerve|안쪽발바닥신경|내측족저신경|im|FOOT||
lateral_plantar_nerve|04_골반과다리|Lateral plantar nerve|가쪽발바닥신경|외측족저신경|il|FOOT||
deep_temporal_nerves|01_뇌신경|Deep temporal nerves|깊은관자신경|심측두신경|la|SK||
masseteric_nerve|01_뇌신경|Masseteric nerve|깨물근신경|교근신경|la|SK||
nerve_to_medial_pterygoid|01_뇌신경|Nerve to medial pterygoid|안쪽날개근신경|내측익돌근신경|la|S2||
nerve_to_lateral_pterygoid|01_뇌신경|Nerve to lateral pterygoid|가쪽날개근신경|외측익돌근신경|la|S2||
nerve_to_mylohyoid|01_뇌신경|Nerve to mylohyoid|턱목뿔근신경|악설골근신경|ma|S3||
abducens_nerve|01_뇌신경|Abducens nerve|갓돌림신경|외전신경|sl|S2||
vestibulocochlear_nerve|01_뇌신경|Vestibulocochlear nerve|속귀신경|전정와우신경|sa|S2|VIII|청각과 평형감각(감각신경)
hypoglossal_nerve|01_뇌신경|Hypoglossal nerve|혀밑신경|설하신경|la|HY||
c1_fibres_via_hypoglossal_nerve|05_목|C1 fibres via hypoglossal nerve|혀밑신경을 따라가는 첫째목신경 섬유|설하신경 경유 제1경신경 섬유|la|HY||
ansa_cervicalis|05_목|Ansa cervicalis|목신경고리|경신경고리|la|HY||
anterior_rami_of_cervical_nerves|05_목|Anterior rami of cervical nerves|목신경 앞가지|경신경 전지|al|CV||
suboccipital_nerve|05_목|Suboccipital nerve|뒤통수밑신경|후두하신경|pl|CO||
posterior_rami_of_spinal_nerves|03_몸통|Posterior rami of spinal nerves|척수신경 뒤가지|척수신경 후지|pl|VS||
dorsal_scapular_nerve|02_팔|Dorsal scapular nerve|등쪽어깨신경|견갑배신경|pl|SHB||
lateral_pectoral_nerve|02_팔|Lateral pectoral nerve|가쪽가슴근신경|외측흉근신경|al|SHB||
medial_pectoral_nerve|02_팔|Medial pectoral nerve|안쪽가슴근신경|내측흉근신경|al|SHB||
subclavian_nerve|02_팔|Subclavian nerve|빗장밑근신경|쇄골하근신경|al|SHB||
upper_subscapular_nerve|02_팔|Upper subscapular nerve|위어깨밑신경|상견갑하신경|al|SHB||
lower_subscapular_nerve|02_팔|Lower subscapular nerve|아래어깨밑신경|하견갑하신경|al|SH||
anterior_rami_of_lumbar_nerves|04_골반과다리|Anterior rami of lumbar nerves|허리신경 앞가지|요신경 전지|al|PL||
anterior_rami_of_t12_l4|04_골반과다리|Anterior rami of T12–L4|T12–L4 앞가지|T12–L4 전지|al|TL||
iliohypogastric_nerve|04_골반과다리|Iliohypogastric nerve|엉덩아랫배신경|장골하복신경|al|TL||
ilioinguinal_nerve|04_골반과다리|Ilioinguinal nerve|엉덩샅굴신경|장골서혜신경|al|TL||
nerve_to_piriformis|04_골반과다리|Nerve to piriformis|궁둥구멍근신경|이상근신경|ap|PL||
nerve_to_obturator_internus|04_골반과다리|Nerve to obturator internus|속폐쇄근신경|내폐쇄근신경|pm|PL||
nerve_to_quadratus_femoris|04_골반과다리|Nerve to quadratus femoris|넙다리네모근신경|대퇴방형근신경|pl|PEL||
direct_branches_of_sacral_nerves_s4_s5|04_골반과다리|Direct branches of sacral nerves S4–S5|S4–S5 엉치신경 직접가지|S4–S5 천골신경 직접지|mp|PL||
tibial_part_of_sciatic_nerve|04_골반과다리|Tibial part of sciatic nerve|궁둥신경 정강부분|좌골신경 경골부|pl|TH||
common_fibular_part_of_sciatic_nerve|04_골반과다리|Common fibular part of sciatic nerve|궁둥신경 온종아리부분|좌골신경 총비골부|pl|TH||'''
W=dict(a='anterior',p='posterior',l='lateral',m='medial',i='inferior',s='superior');O=[];info={}
fs=lambda k:sorted(p.as_posix() for p in ND.glob(k+'__*.obj'))
for l in T.splitlines():
    k,r,e,ko,old,v,b,ro,inn=l.split('|');nm=f'{e}_{ko}'+(f'({old})' if old!=ko else '')
    O.append(dict(kind='nerve',release='schematic',region='03_신경/'+r,en=e,ko=ko,old=old,name=nm,id=k,suffix='_right_schematic',views=[W[c] for c in v],ctx=1,bones=B[b],parts=[[f,'nerve',e+' (schematic path)'] for f in fs(k)]));info[k]=dict(roots=ro,supplies=inn)
O.append(dict(kind='organ',release='schematic',region='04_뇌와척수',en='Spinal cord and cauda equina',ko='척수와 말총',old='척수와 마미',name='Spinal cord and cauda equina_척수와 말총(척수와 마미)',id='spinal_cord_and_cauda_equina',suffix='_schematic',views=['posterior','lateral'],ctx=1,bones=V+['sacrum'],parts=[[fs('spinal_cord')[0],'white','Spinal cord (schematic)']]+[[f,'nerve','Cauda equina (schematic)'] for f in fs('cauda_equina')]))
LD.mkdir(exist_ok=True);allp=[]
for f in sorted(ND.glob('*.obj')):
    n=f.name.split('__')[0];allp.append([f.as_posix(),'white' if n=='spinal_cord' else 'nerve',n+' (schematic)'])
    if n in('spinal_cord','cauda_equina'): continue
    if 'part_of_sciatic' in n: allp.pop();continue
    v,t=og.load(f);v=v*[-1,1,1]+[-1.4,0,0];(LD/f.name).write_text(''.join('v %.4f %.4f %.4f\n'%tuple(x) for x in v)+''.join('f %d %d %d\n'%tuple(x+1) for x in t[:,::-1]));allp.append([(LD/f.name).as_posix(),'nerve',n+' (schematic, left mirrored)'])
G={o['id']:o for o in json.load(open('organs.json',encoding='utf-8'))};allp+=G['brain']['parts']
O.append(dict(kind='nerve',release='schematic',region='03_신경/00_전체',en='Nervous system overview',ko='신경계통 전체',old='신경계 전체',name='Nervous system overview_신경계통 전체(신경계 전체)',id='nervous_system_overview',suffix='_schematic',views=['anterior','posterior','lateral'],ctx=1,bones=[o['id'] for o in CT if o['kind']=='bone'],parts=allp))
json.dump(O,open('nerves_cat.json','w',encoding='utf-8'),ensure_ascii=False,indent=1);json.dump(info,open('nerve_info.json','w',encoding='utf-8'),ensure_ascii=False);print(len(O),'빈 항목',[o['id'] for o in O if not o['parts']])
