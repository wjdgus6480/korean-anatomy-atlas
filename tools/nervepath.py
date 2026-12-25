# 말초신경 모식 경로 제작. 원본 모델에 없는 신경을, 뼈·근육·동맥의 위치를 기준으로 교과서적 주행을 따라 관 모양으로 만든다(실측 아님).
#   python nervepath.py <OBJ폴더> <catalog.json> <organs.json> <canal.json> <출력 폴더>
import sys,json,numpy as np
from pathlib import Path
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from scipy.spatial import cKDTree
import organs as og
ob,cat,org,can,out=sys.argv[1:6];ob=Path(ob);O={o['id']:o for o in json.load(open(cat,encoding='utf-8'))};G={o['id']:o for o in json.load(open(org,encoding='utf-8'))};D=json.load(open(can));out=Path(out);out.mkdir(parents=True,exist_ok=True)
_m={}
def M(i):
    if i not in _m:
        P=O[i]['parts'] if i in O else [p for p in G[i]['parts']]
        _m[i]=np.vstack([og.at.refine(*og.load(ob/f'{p[0]}.obj'),9000)[0] for p in P])
    return _m[i]
DIR=dict(a=(0,-1),p=(0,1),l=(-1,0),m=(1,0))
def d2(s): v=np.sum([DIR[c] for c in s],axis=0).astype(float);return v/np.linalg.norm(v)
def E(i,z,s,off=3.):  # 구조물 i의 높이 z 단면에서 s 방향 바깥 표면 + off mm
    v=M(i);q=v[abs(v[:,2]-z)<4]
    if len(q)<4: q=v[np.argsort(abs(v[:,2]-z))[:20]]
    d=d2(s);t=q[:,:2]@d;k=q[t>t.max()-1.5].mean(0);return [*(k[:2]+d*off),z]
def A(fj,z,s='l',off=3.):  # 동맥 옆
    v=og.load(ob/f'{fj}.obj')[0];q=v[np.argsort(abs(v[:,2]-z))[:14]].mean(0);d=d2(s);return [*(q[:2]+d*off),z]
V=og.at.VERT
def root(n,k=1.):  # 척추사이구멍(오른쪽)
    if n[0]=='C': i=int(n[1:]);a,b=(V[i-2],V[i-1]) if i<8 else ('c7_vertebra','t1_vertebra')
    else: a={'T':'t','L':'l'}[n[0]]+n[1:]+'_vertebra';b=V[V.index(a)+1] if n!='L5' else None
    p=D[a];q=D[b] if b else dict(p,z=p['z']-30,y=-40,front=-46,hw=14)
    z=(p['z']+q['z'])/2;x=(p['x']+q['x'])/2;hw=(p['hw']+q['hw'])/2;y=(p['front']+q['front'])/2+3
    return np.array([[x-hw*.45,y+3,z+5],[x-hw-5*k,y+1,z],[x-hw-13*k,y-3,z-4]])
def cat_(*a): return np.vstack([np.atleast_2d(np.array(x,float)) for x in a])
SAC=lambda i:np.array([[-7,-14,{1:882,2:860,3:841,4:824}[i]+3],[-17,-21,{1:880,2:858,3:839,4:822}[i]],[-24,-30,{1:874,2:853,3:836,4:820}[i]]],float)
BA,AX,RA,UA='FJ_BA','FJ_AX','FJ_RA','FJ_UA'
F={};[F.__setitem__(p[2],p[0]) for o in G.values() for p in o['parts']]
g=lambda o,n:[p[0] for p in G[o]['parts'] if p[2]==n][0]
AX=g('axillary_artery','right axillary artery');BA=g('brachial_artery','right brachial artery');RA=g('radial_artery','radial artery');UA=g('ulnar_artery','ulnar artery');AI=g('ulnar_artery','right anterior interosseous artery')
FA='FJ2143';PO=g('popliteal_artery','right popliteal artery');TA=g('anterior_tibial_artery','anterior tibial artery');PT=g('posterior_tibial_artery','right posterior tibial artery')
N={}
def add(k,pts,r0,r1=None,push=True): N.setdefault(k,[]).append((np.array(pts,float),r0,r1 or r0*.75,push))
# --- 팔신경얼기: 앞목갈비근 뒤 → 첫째갈비뼈 위 → 겨드랑동맥 둘레
gap={'C5':(-44,-83,1385),'C6':(-46,-84,1378),'C7':(-49,-84,1370),'C8':(-50,-85,1361),'T1':(-50,-86,1354)}
UT,MT,LT=(-66,-88,1361),(-64,-91,1356),(-62,-91,1350)
LC,PC,MC=(-108,-98,1334),(-110,-86,1330),(-108,-93,1318)
for n,t in(('C5',UT),('C6',UT),('C7',MT),('C8',LT),('T1',LT)): add('brachial_plexus',cat_(root(n,.8),gap[n],t),1.5,1.7)
for t,c in((UT,LC),(UT,PC),(MT,LC),(MT,PC),(LT,MC),(LT,PC)): add('brachial_plexus',cat_(t,((t[0]+c[0])/2,(t[1]+c[1])/2+1,(t[2]+c[2])/2+1),c),1.7,1.7)
add('brachial_plexus',cat_(LC,(-126,-97,1316),(-136,-94,1302)),1.8,1.7);add('brachial_plexus',cat_(PC,(-126,-83,1310),(-137,-79,1296)),1.8,1.8);add('brachial_plexus',cat_(MC,(-126,-89,1301),(-136,-88,1290)),1.7,1.7)
# --- 팔
add('musculocutaneous_nerve',cat_((-136,-94,1302),(-146,-93,1284),E('coracobrachialis',1262,'a',1),(-168,-91,1235),E('humerus',1180,'a',14),E('humerus',1130,'a',14),E('humerus',1085,'al',12),E('radius',1015,'al',11),E('radius',950,'l',9),E('radius',880,'l',8),E('radius',830,'al',7)),1.5,.7)
add('axillary_nerve',cat_((-137,-79,1296),(-143,-72,1288),E('humerus',1281,'mp',4),E('humerus',1279,'p',5),E('humerus',1279,'lp',5),E('humerus',1281,'l',5),E('humerus',1284,'al',6)),1.5,.8)
rad=cat_((-137,-79,1296),(-145,-75,1268),E('humerus',1235,'pm',4),E('humerus',1205,'p',3),E('humerus',1175,'pl',3),E('humerus',1145,'l',3.5),E('humerus',1110,'al',4),E('humerus',1070,'al',5),E('humerus',1045,'al',6))
add('radial_nerve',rad,2.1,1.7);add('radial_nerve',cat_(rad[-1],E('radius',1010,'al',9),A(RA,960,'l',4),A(RA,900,'l',4),E('radius',860,'l',4),E('radius',830,'pl',4),(-276,-103,800),(-272,-100,770)),1.1,.7)
pin=cat_(rad[-1],E('radius',1020,'al',4),E('radius',1005,'l',4),E('radius',990,'pl',4),E('radius',970,'p',4),(-236,-66,945),(-242,-70,910),(-250,-76,870),E('radius',830,'pm',4),(-258,-98,802))
add('deep_branch_of_radial_nerve',pin[:5],1.3,1.2);add('posterior_interosseous_nerve',pin[4:],1.2,.6)
med=cat_((-136,-94,1302),A(BA,1262,'a',4),A(BA,1210,'al',4),A(BA,1165,'a',4),A(BA,1115,'m',4),A(BA,1060,'m',5),(-208,-93,1020),(-222,-99,985),(-232,-103,940),(-240,-107,890),(-247,-118,850),(-253,-128,815),(-254,-131,795),(-256,-132,775))
add('median_nerve',med,2.1,1.5);add('median_nerve',cat_((-136,-88,1290),(-141,-89,1280),A(BA,1262,'a',4)),1.5,1.7)
add('anterior_interosseous_nerve',cat_(med[7],A(AI,960,'l',2.5),A(AI,920,'l',2.5),A(AI,880,'l',2.5),A(AI,852,'l',2.5),(-250,-108,830)),1.0,.6)
uln=cat_((-136,-88,1290),A(BA,1260,'m',4),A(BA,1210,'m',4),(-172,-68,1160),(-180,-62,1110),(-188,-57,1080),E('humerus',1062,'pm',2.5),(-193,-58,1045),(-199,-68,1015),A(UA,965,'m',4),A(UA,910,'m',4),A(UA,853,'m',4),A(UA,815,'m',4),(-243,-137,797),(-247,-135,782))
add('ulnar_nerve',uln,1.9,1.3)
add('suprascapular_nerve',cat_(UT,(-85,-73,1353),(-100,-56,1337),(-105,-46,1328),(-112,-38,1322),(-121,-34,1316),(-122,-24,1303)),1.3,.8)
add('long_thoracic_nerve',cat_(gap['C6'],(-56,-74,1360),(-74,-66,1345),E('serratus_anterior',1300,'l',2),E('serratus_anterior',1255,'l',2),E('serratus_anterior',1210,'l',2),E('serratus_anterior',1160,'l',2)),1.1,.6)
add('thoracodorsal_nerve',cat_(PC,(-128,-72,1300),(-134,-58,1272),(-136,-50,1245),(-132,-42,1215),(-126,-36,1185)),1.1,.7)
add('phrenic_nerve',cat_(root('C4',.8),E('scalenus_anterior',1405,'al',2),E('scalenus_anterior',1385,'a',2),E('scalenus_anterior',1365,'a',2),(-38,-101,1348),(-32,-106,1325),(-33,-112,1290),(-36,-118,1260),(-38,-122,1230),(-40,-124,1205)),1.1,.8)
# --- 갈비사이신경 T1–T11, 갈비밑신경 T12
def rib(i):
    v=M(f'rib_{i:02d}');c=np.array([-0.7,D[f't{i}_vertebra']['y']-30]);an=np.arctan2(-(v[:,0]-c[0]),(v[:,1]-c[1]));lo,hi=np.percentile(an,3),np.percentile(an,98);P=[]
    for t in np.linspace(lo+.12,hi,13):
        q=v[abs(an-t)<.07]
        if len(q)<4: continue
        rr=np.hypot(q[:,0]-c[0],q[:,1]-c[1]);w=q[q[:,2]<np.percentile(q[:,2],20)+1].mean(0);r_=np.hypot(*(w[:2]-c));k=(r_-1.)/r_;P.append([c[0]+(w[0]-c[0])*k,c[1]+(w[1]-c[1])*k,w[2]-2.5])
    return np.array(P)
for i in range(1,13): add('subcostal_nerve' if i==12 else 'intercostal_nerves',cat_(root(f'T{i}')[:2],rib(i)),1.0,.7)
# --- 허리엉치신경얼기
ps=lambda z,s,o=2.:E('psoas_major',z,s,o)
fem0=ps(905,'l',2);ob0=ps(900,'m',2)
for n in('L2','L3','L4'): add('lumbar_plexus',cat_(root(n),(-40,-72,{'L2':985,'L3':955,'L4':930}[n]),(-56,-72,930 if n!='L4' else 918),fem0),1.6,1.8);add('lumbar_plexus',cat_(root(n),(-34,-66,{'L2':975,'L3':945,'L4':922}[n]),ob0),1.1,1.2)
add('lumbar_plexus',cat_(root('L1'),(-34,-62,1015),(-60,-56,1000),(-92,-62,975)),1.1,.9)
fem=cat_(fem0,ps(880,'l',2),ps(855,'l',2),(-74,-128,835),A(FA,815,'l',8),A(FA,790,'l',8),A(FA,755,'l',7));add('femoral_nerve',fem,2.4,1.8)
for e in((-92,-128,690),(-80,-137,680),(-66,-133,660)): add('femoral_nerve',cat_(fem[-2],((fem[-1][0]+e[0])/2,-137,735),e),1.1,.7)
add('saphenous_nerve',cat_(fem[-1],A(FA,700,'a',5),A(FA,620,'a',5),A(FA,560,'am',5),(-36,-100,500),(-27,-78,440),(-26,-66,390),E('tibia',330,'m',5),E('tibia',230,'m',5),E('tibia',130,'m',5),E('tibia',50,'am',5),(-46,-92,0),(-52,-118,-22)),1.1,.6)
add('obturator_nerve',cat_(ob0,(-40,-60,875),(-48,-66,850),(-50,-82,828),(-53,-96,806),(-56,-104,788),(-56,-108,755),(-54,-108,710),(-52,-104,660)),1.5,.8)
add('lateral_femoral_cutaneous_nerve',cat_(root('L2'),ps(985,'l',3),(-92,-62,940),(-112,-88,905),(-118,-128,868),(-126,-136,820),(-138,-128,740),(-144,-116,650),(-138,-112,560)),1.0,.6)
SCI=(-70,-36,826)
for n,q in(('L4',root('L4')),('L5',root('L5')),('S1',SAC(1)[1:]),('S2',SAC(2)[1:]),('S3',SAC(3)[1:])): add('sacral_plexus',cat_(q,(-44,-34,868) if n[0]=='L' else (-42,-33,{'S1':858,'S2':846,'S3':836}[n]),(-56,-34,840),SCI),1.6,2.0)
sci=cat_(SCI,(-80,-30,808),(-88,-32,785),(-90,-36,762),(-90,-38,735),E('femur',690,'p',16),E('femur',640,'p',18),E('femur',590,'p',18),E('femur',540,'p',18),E('femur',500,'p',17))
sci[1:4,1]=[E('gemellus_superior',800,'p',3)[1],E('quadratus_femoris',782,'p',3)[1],E('quadratus_femoris',762,'p',3)[1]]
add('sciatic_nerve',sci,4.2,3.6,'s')
S0=sci[-1]
add('tibial_nerve',cat_(S0,A(PO,453,'p',9),A(PO,420,'p',9),A(PO,385,'p',9),A(PO,350,'p',7),A(PO,315,'p',6),A(PT,265,'pl',5),A(PT,208,'pl',4),A(PT,150,'pl',4),A(PT,90,'pl',4),A(PT,42,'p',4),A(PT,10,'p',4),A(PT,-15,'p',3)),2.7,1.8)
tn=cat_(A(PT,-15,'p',3))[0]
add('medial_plantar_nerve',cat_(tn,(-56,-74,-32),(-62,-88,-42),(-68,-108,-46),(-70,-128,-48),(-73,-150,-52),(-76,-170,-58)),1.3,.8);add('lateral_plantar_nerve',cat_(tn,(-58,-68,-38),(-70,-82,-48),(-88,-92,-54),(-104,-102,-57),(-112,-118,-58),(-116,-135,-59)),1.2,.7)
cf=cat_(S0,(-96,-50,455),(-105,-46,415),(-112,-42,380),E('fibula',350,'p',4),E('fibula',338,'pl',3.5),E('fibula',328,'l',3.5),E('fibula',318,'al',3.5));add('common_fibular_nerve',cf,2.2,1.7)
add('deep_fibular_nerve',cat_(cf[-1],E('fibula',300,'a',4),A(TA,270,'l',4),A(TA,210,'l',4),A(TA,150,'l',4),A(TA,90,'l',4),A(TA,45,'l',4),A(TA,12,'l',4),(-80,-110,2),(-82,-130,-8),(-80,-150,-18)),1.4,.7)
add('superficial_fibular_nerve',cat_(cf[-1],E('fibula',290,'al',6),E('fibula',230,'al',7),E('fibula',170,'al',8),E('fibula',110,'al',9),E('fibula',50,'a',11),(-98,-96,10),(-98,-120,-6),(-98,-142,-20)),1.4,.7)
add('superior_gluteal_nerve',cat_((-56,-34,846),(-72,-28,856),(-90,-34,862),(-108,-50,862),(-122,-66,856)),1.3,.8);add('inferior_gluteal_nerve',cat_((-58,-34,836),(-72,-26,824),(-84,-20,812),(-92,-14,798)),1.3,.8)
add('pudendal_nerve',cat_(SAC(3)[-1],(-46,-30,826),(-54,-32,812),(-50,-42,796),(-42,-56,780),(-32,-74,768),(-20,-92,760)),1.3,.7)
# --- 뇌신경 일부
for e in([(-57,-112,1505),(-62,-128,1545)],[(-57,-125,1500),(-56,-150,1512)],[(-55,-125,1482),(-46,-158,1480)],[(-53,-112,1456),(-47,-140,1438),(-36,-160,1436)],[(-51,-100,1448),(-44,-112,1418)]): add('facial_nerve',cat_((-43,-76,1479),(-51,-90,1475),*e),1.2,.6,False)
add('vagus_nerve',cat_((-25,-72,1484),(-29,-86,1445),(-28,-94,1405),(-26,-101,1368),(-20,-107,1338),(-13,-92,1300),(-9,-80,1262),(-6,-84,1215),(-4,-98,1160),(-4,-112,1120)),1.4,.9)
add('accessory_nerve',cat_((-28,-70,1484),(-42,-78,1456),(-50,-72,1425),(-55,-62,1395),(-64,-46,1362),(-68,-26,1322),(-62,-16,1285)),1.2,.7)
# --- 척수
cd=[[-1,-64,1494],[-1,-58,1481]]+[[D[v]['x'],D[v]['y'],D[v]['z']] for v in V[1:20]];cd.append([-.7,-64,1045]);cr=np.interp(np.arange(len(cd)),[0,4,7,10,17,19,len(cd)-1],[5,5.6,5.6,4,4.4,4.6,1.2])
CORD=(np.array(cd,float),cr)
for i in range(-4,5): add('cauda_equina',[[-.7+i*.6,-61+abs(i)*.3,1075],[-.7+i*1.1,-69,1040],[-.7+i*1.4,-70,1000],[-.7+i*1.5,-64,960],[-.7+i*1.5,-49,926],[-.7+i*1.3,-46,918]],.7,.6,False)
# --- 뼈와 겹치면 바깥으로 밀기
BV=[];BN=[]
for o in O.values():
    if o['kind']=='bone' and o['region']!='01_머리뼈':
        for p in o['parts']: v,f=og.at.refine(*og.load(ob/f'{p[0]}.obj'),26000);BV.append(v);BN.append(og.rb.normals(v,f))
BV,BN=np.vstack(BV),np.vstack(BN);T=cKDTree(BV)
def signed(P): d,i=T.query(P,k=6);s=((P[:,None]-BV[i])*BN[i]).sum(2);n=(BN[i]*np.exp(-d/3)[...,None]).sum(1);return np.where(np.median(s,1)<0,-d[:,0],d[:,0]),n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
def spline(P,step=1.5):
    t=np.r_[0,np.cumsum(np.sqrt(np.linalg.norm(np.diff(P,axis=0),axis=1)))];n=max(8,int(np.linalg.norm(np.diff(P,axis=0),axis=1).sum()/step));return PchipInterpolator(t,P)(np.linspace(0,t[-1],n))
def tube(P,R,k=12):
    P=np.asarray(P);t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);u=np.cross(t[0],[1,.3,.2]);u/=np.linalg.norm(u);v=[];n=len(P);a=np.arange(k)*2*np.pi/k
    for i in range(n):
        u=u-t[i]*(u@t[i]);u/=np.linalg.norm(u);w=np.cross(t[i],u);v.append(P[i]+R[i]*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*w))
    v=np.vstack(v+[P[:1]-t[0]*R[0]*.6,P[-1:]+t[-1]*R[-1]*.6]);f=[]
    for i in range(n-1):
        for j in range(k): q=i*k+j;s=i*k+(j+1)%k;f+=[[q,s,q+k],[s,s+k,q+k]]
    for j in range(k): f+=[[n*k,(j+1)%k,j],[n*k+1,(n-1)*k+j,(n-1)*k+(j+1)%k]]
    return v,np.array(f)
def obj(p,v,f): open(p,'w').write('# schematic path, positioned on BodyParts3D bones\n'+''.join('v %.4f %.4f %.4f\n'%tuple(x) for x in v)+''.join('f %d %d %d\n'%tuple(x+1) for x in f))
rep={}
P0,a0,b0,_=N['suprascapular_nerve'][0];best=None
for nx in(-103,-106,-109):
    for nz_ in(1326,1329,1332):
        for x in(-120,-124,-128,-132):
            for y in(-28,-34,-40,-46):
                for z in(1310,1316,1322):
                    q=P0.copy();q[3]=(nx,-47,nz_);q[5]=(x,y,z);w=signed(spline(q))[0]-1.2;c=(int((w<0).sum()),-float(w.min()))
                    if best is None or c<best[0]: best=(c,q)
N['suprascapular_nerve'][0]=(best[1],a0,b0,True);print('suprascapular search',best[0],best[1][[3,5]].tolist())
for k,L in N.items():
    worst=[]
    for j,(P,a,b,push) in enumerate(L):
        Q=spline(P);Q=np.c_[[gaussian_filter1d(Q[:,c],4,mode='nearest') for c in range(3)]].T;Q[0],Q[-1]=P[0],P[-1];R=np.linspace(a,b,len(Q));root_=8 if k in('phrenic_nerve','lateral_femoral_cutaneous_nerve','intercostal_nerves','subcostal_nerve','brachial_plexus','sacral_plexus','lumbar_plexus','vagus_nerve','accessory_nerve') else 0
        if push:
            for it in range(40):
                s,n=signed(Q);m=np.clip(R+.6-s,0,4);m[:root_]=0
                if m.max()<.3: break
                m=gaussian_filter1d(m,2);Q=Q+n*m[:,None]*.6;e0,e1=Q[0].copy(),Q[-1].copy();Q=np.c_[[gaussian_filter1d(Q[:,c],1.5,mode='nearest') for c in range(3)]].T;Q[0],Q[-1]=e0,e1
        s,_=signed(Q);worst.append((round(float((s[root_:]-R[root_:]).min()),1),int((s[root_:]<0).sum()),len(Q)));v,f=tube(Q,R);obj(out/f'{k}__{j}.obj',v,f)
    rep[k]=worst
P=spline(CORD[0]);t=np.linspace(0,1,len(P));R=np.interp(t,np.linspace(0,1,len(CORD[1])),CORD[1]);v,f=tube(P,R,20);obj(out/'spinal_cord__0.obj',v,f);s,_=signed(P);print('cord clearance min',round(float((s-R)[4:-4].min()),1))
for k,w in rep.items(): print(k,'여유',min(x[0] for x in w),'뼈 속 점',sum(x[1] for x in w),'/',sum(x[2] for x in w))
