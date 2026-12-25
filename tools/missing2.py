# 교재 대조로 찾은 빠진 신경 16개의 모식 경로. 위치는 뼈·근육·동맥을 기준으로 교과서적 주행을 따라 잡음(실측 아님)
#   python missing2.py <OBJ폴더> catalog.json organs.json canal.json <출력 폴더>
import sys
from pathlib import Path
_m=Path(__file__).with_name('missing.py').read_text(encoding='utf-8').split('# 청신경')
_loop='rep={}'+_m[1].split('rep={}',1)[1].split('# ================= 판')[0]
exec(compile(_m[0],'missing.py','exec'));_vag=[(-29,-86,1445),(-28,-94,1405),(-26,-101,1368),(-20,-107,1338)];N.clear()
scm=lambda z,s,o=2.:E('sternocleidomastoid',z,s,o)
occ=lambda x,z,o=5.:near('occipital_bone',(x,60,z),0)+A_(0,o,0)
P5,GG=(-13,-89,1512),(-21,-94,1514);V2=[GG,(-20,-103,1513),(-21,-115,1509),(-24,-127,1508),(-26,-142,1505),near('maxilla',(-27,-175,1498),2)]
add('trigeminal_nerve',[P5,(-17,-91,1514),GG],2.2,2.6,False);add('trigeminal_nerve',[GG,(-20,-95,1519),(-19,-100,1523),(-20,-112,1527)],1.2,.9,False);add('trigeminal_nerve',V2[:4],1.4,1.0,False);add('trigeminal_nerve',cat_(GG,(-25,-97,1508),V3,T3),1.6,1.4,False)
add('maxillary_nerve',V2,1.3,.9,False);io=V2[-1]
for e in((-14,-176,1497),(-18,-178,1484),(-30,-168,1482)): add('maxillary_nerve',cat_(io,(io+near('maxilla',e,2))/2+A_(0,-1,0),near('maxilla',e,2)),.7,.45,False)
add('maxillary_nerve',cat_(V2[2],(-23,-118,1500),near('maxilla',(-30,-122,1490),1.5)),.7,.5,False)
men=near('mandible',(-30,-175,1436),1.5)
add('mandibular_nerve',cat_(GG,(-25,-97,1508),V3,T3),1.6,1.4,False)
add('mandibular_nerve',cat_(T3,(-33,-103,1480),mm(-106,1470),mm(-110,1462,.5)),1.1,.9,False)
add('mandibular_nerve',cat_(mm(-110,1462,.5),mm(-122,1450,-2),mm(-140,1441,-3),men),.8,.7,False)
for e in((-14,-185,1438),(-20,-185,1446)): add('mandibular_nerve',cat_(men,(men+near('mandible',e,2))/2+A_(-1,-1.5,0),near('mandible',e,2)),.6,.4,False)
add('mandibular_nerve',cat_(T3,(-30,-107,1477),mm(-117,1462,3),mm(-128,1452,4),(-19,-140,1449),(-12,-152,1453)),1.0,.6,False)
add('mandibular_nerve',cat_(T3,(-37,-95,1487),(-50,-89,1487),(-62,-90,1492),outer(-90,1510,3),outer(-90,1530,3),outer(-88,1550,3)),.9,.5,False)
add('mandibular_nerve',cat_(T3,(-35,-112,1487),(-40,-124,1478),(-42,-138,1468)),.8,.5,False)
add('glossopharyngeal_nerve',[(-14,-77,1492),(-24,-73,1486),(-30,-80,1472),(-34,-90,1458),(-31,-101,1449),(-24,-112,1446),(-14,-121,1449)],1.2,.7,False)
g1=(-28,-88,1453);add('superior_laryngeal_nerve',[(-28,-81,1462),g1,(-26,-97,1441)],1.0,.9,False);add('superior_laryngeal_nerve',[(-26,-97,1441),(-24,-104,1433),(-19,-108,1428),(-14,-107,1423)],.8,.5,False);add('superior_laryngeal_nerve',[(-26,-97,1441),(-25,-104,1425),(-22,-108,1408),(-15,-111,1396)],.7,.5,False)
add('recurrent_laryngeal_nerve',[(-22,-105,1345),(-21,-103,1334),(-19,-95,1332),(-15,-88,1340),(-12,-87,1360),(-12,-89,1380),(-11,-92,1392),(-9,-95,1402)],1.0,.7,False)
q2=root('C2',.6)
add('greater_occipital_nerve',cat_(q2[1],(-20,-52,1460),(-24,-42,1458),(-20,-30,1464),occ(-19,1478,6),occ(-22,1495),occ(-25,1515),occ(-26,1535)),1.3,.7)
Zp=1418
add('lesser_occipital_nerve',cat_(root('C2',.8),scm(Zp+12,'p',1),scm(Zp+25,'p',2),scm(1455,'p',2),scm(1470,'p',3),occ(-48,1488,4),occ(-50,1505,4)),1.0,.6)
for s_ in((scm(Zp,'pl',2),scm(1432,'l',2),scm(1446,'l',3),scm(1458,'la',3),(-66,-88,1478)),): add('great_auricular_nerve',cat_(root('C3',.8),scm(Zp-1,'p',1),*s_),1.2,.8)
add('great_auricular_nerve',cat_(scm(1446,'l',3),scm(1460,'l',3),scm(1474,'l',4),(-70,-62,1490)),.8,.5)
add('transverse_cervical_nerve',cat_(root('C3',.8),scm(Zp-7,'p',1),scm(Zp-8,'l',2),scm(Zp-8,'a',2)),1.1,.9)
e=A_(*scm(Zp-8,'a',2));add('transverse_cervical_nerve',cat_(e,e+A_(9,-10,8),(-20,-138,1424)),.8,.5);add('transverse_cervical_nerve',cat_(e,e+A_(10,-7,-10),(-18,-124,1388)),.8,.5)
sc=cat_(root('C4',.8),scm(1402,'p',2),(-50,-86,1385));add('supraclavicular_nerves',sc,1.3,1.1)
for x,y,z in((-34,-122,1350),(-75,-118,1360),(-118,-84,1370)):
    t=near('clavicle',(x,y,1400),3);add('supraclavicular_nerves',cat_(sc[-1],(sc[-1]+t)/2+A_(0,-2,0),t,t+A_(-3,-16,-14) if x>-100 else t+A_(-18,-2,-12)),.9,.5)
add('medial_brachial_cutaneous_nerve',cat_(MC,(-137,-84,1287),A(BA,1255,'m',8),A(BA,1205,'m',12),A(BA,1160,'m',16),A(BA,1115,'pm',18),(-178,-52,1075)),.9,.5)
ma=cat_(MC,(-136,-90,1288),A(BA,1258,'m',6),A(BA,1205,'m',9),A(BA,1160,'am',13),A(BA,1110,'am',15),(-186,-102,1060));add('medial_antebrachial_cutaneous_nerve',ma,1.0,.8)
add('medial_antebrachial_cutaneous_nerve',cat_(ma[-1],(-205,-116,1000),(-222,-122,930),(-238,-126,860)),.7,.4);add('medial_antebrachial_cutaneous_nerve',cat_(ma[-1],(-192,-78,1020),(-206,-66,960),(-222,-72,890)),.7,.4)
gf=cat_(root('L2'),(-36,-70,985),ps(958,'a',2),ps(930,'a',2),ps(900,'a',2),ps(872,'a',2));add('genitofemoral_nerve',gf,1.1,.9);add('genitofemoral_nerve',cat_(root('L1'),(-34,-66,1010),gf[1]),.9,.9)
add('genitofemoral_nerve',cat_(gf[-1],(-62,-134,842),A(FA,818,'la',9),A(FA,770,'a',16)),.8,.5);add('genitofemoral_nerve',cat_(gf[-1],(-50,-138,845),(-38,-150,822),(-24,-154,800)),.8,.5)
add('posterior_femoral_cutaneous_nerve',cat_(SAC(2)[1:],(-46,-31,840),(-66,-30,824),(-78,-22,800),(-84,-16,770),E('biceps_femoris',720,'p',4),E('biceps_femoris',640,'p',4),E('biceps_femoris',560,'p',4),(-92,-24,470),(-92,-14,420)),1.3,.6)
add('sural_nerve',cat_(A(PO,430,'p',12),A(PO,400,'p',20),E('gastrocnemius',345,'p',2),E('gastrocnemius',290,'p',3),E('gastrocnemius',240,'p',3),E('soleus',170,'pl',4),E('fibula',110,'p',10),E('fibula',60,'p',8),E('fibula',28,'p',8),E('calcaneus',2,'l',5),E('cuboid',-24,'l',5),near('metatarsal_5',(-135,-140,-40),4),near('metatarsal_5',(-135,-165,-48),4)),1.2,.6)
exec(compile(_loop,'loop','exec'))
