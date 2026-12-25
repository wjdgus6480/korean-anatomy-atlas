# missing2.py가 만든 신경의 목록(new_nerves.json)과 왼쪽 거울상을 만든다
import json,organs as og
from pathlib import Path
CT=json.load(open('new_muscles.json',encoding='utf-8'));reg=lambda r:[o['id'] for o in CT if o['region']==r and o['kind']=='bone']
SK=reg('01_머리뼈');V=og.at.VERT;S2=[x for x in SK if x not in('parietal_bone','frontal_bone','zygomatic_bone')]
B=dict(SK=SK,S3=[x for x in SK if x!='zygomatic_bone'],FO=['femur','tibia','fibula','patella']+reg('07_발'),LX=['mandible','hyoid_bone','thyroid_cartilage','cricoid_cartilage','clavicle','rib_01','manubrium_of_sternum']+V[:10],CX=['temporal_bone','occipital_bone','mandible','hyoid_bone','clavicle','scapula','parietal_bone','manubrium_of_sternum']+V[:9],ARM=['scapula','clavicle','humerus','radius','ulna']+reg('05_손'),PEL=V[18:]+['sacrum','hip_bone','femur'],TH=V[21:]+['sacrum','hip_bone','femur','tibia','fibula','patella'],GP=['mandible','hyoid_bone','thyroid_cartilage','cricoid_cartilage','sphenoid_bone','temporal_bone','occipital_bone'])
T='''trigeminal_nerve|01_뇌신경|Trigeminal nerve|삼차신경|삼차신경|la|S3
maxillary_nerve|01_뇌신경|Maxillary nerve|위턱신경|상악신경|la|S3
mandibular_nerve|01_뇌신경|Mandibular nerve|아래턱신경|하악신경|lma|S3
glossopharyngeal_nerve|01_뇌신경|Glossopharyngeal nerve|혀인두신경|설인신경|la|GP
superior_laryngeal_nerve|01_뇌신경|Superior laryngeal nerve|위후두신경|상후두신경|la|GP
recurrent_laryngeal_nerve|01_뇌신경|Recurrent laryngeal nerve|되돌이후두신경|반회후두신경|lpa|LX
greater_occipital_nerve|05_목|Greater occipital nerve|큰뒤통수신경|대후두신경|pl|CX
lesser_occipital_nerve|05_목|Lesser occipital nerve|작은뒤통수신경|소후두신경|lp|CX
great_auricular_nerve|05_목|Great auricular nerve|큰귓바퀴신경|대이개신경|la|CX
transverse_cervical_nerve|05_목|Transverse cervical nerve|가로목신경|경횡신경|la|CX
supraclavicular_nerves|05_목|Supraclavicular nerves|빗장위신경|쇄골상신경|al|CX
medial_brachial_cutaneous_nerve|02_팔|Medial brachial cutaneous nerve|안쪽위팔피부신경|내측상완피신경|am|ARM
medial_antebrachial_cutaneous_nerve|02_팔|Medial antebrachial cutaneous nerve|안쪽아래팔피부신경|내측전완피신경|am|ARM
genitofemoral_nerve|04_골반과다리|Genitofemoral nerve|음부넙다리신경|음부대퇴신경|al|PEL
posterior_femoral_cutaneous_nerve|04_골반과다리|Posterior femoral cutaneous nerve|뒤넙다리피부신경|후대퇴피신경|pl|TH
sural_nerve|04_골반과다리|Sural nerve|장딴지신경|비복신경|pl|FO'''
W=dict(a='anterior',p='posterior',l='lateral',m='medial');O=[];LD=Path('nobj6L');LD.mkdir(exist_ok=True)
for l in T.splitlines():
    k,r,e,ko,old,v,b=l.split('|');fs=sorted(Path('nobj6').glob(k+'__*.obj'));assert fs,k
    O.append(dict(kind='nerve',release='schematic',region='03_신경/'+r,en=e,ko=ko,old=old,name=f'{e}_{ko}'+(f'({old})' if old!=ko else ''),id=k,suffix='_right_schematic',views=[W[c] for c in v],ctx=1,bones=B[b],parts=[[f.as_posix(),'nerve',e+' (schematic path)'] for f in fs]))
json.dump(O,open('new_nerves.json','w',encoding='utf-8'),ensure_ascii=False,indent=1);print(len(O))
