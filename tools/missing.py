# 원본에 없는 구조를 모식도로 만드는 도구: 작은 신경 가지 28개, 작은허리근, 갑상샘·귀밑샘, 사랑니, 여성 생식기관, 귀, 관절 인대
#   python missing.py <OBJ폴더> catalog.json organs.json canal.json <출력 폴더>   (lm.npz 필요: lm.py가 만듦)
import sys,numpy as np
from pathlib import Path
_src=Path(__file__).with_name('nervepath.py').read_text(encoding='utf-8').split("rep={}")[0].replace("if o['kind']=='bone' and o['region']!='01_머리뼈':","if o['kind']=='bone':")
exec(compile(_src,'nervepath.py','exec'));N.clear()
L=np.load(Path(__file__).with_name('lm.npz'));_t={}
def near(k,p,o=0.):  # 구조물 k에서 p에 가장 가까운 표면 점(o>0이면 p 쪽으로 띄움)
    if k not in _t: _t[k]=cKDTree(L[k])
    p=np.array(p,float);q=L[k][_t[k].query(p)[1]].astype(float);d=p-q;n=np.linalg.norm(d);return q+(d/n*o if n>1e-6 else 0)
def into(k,p,e=1.5):  # 근육 속으로 e mm
    q=near(k,p);d=q-np.array(p,float);n=np.linalg.norm(d);return q+(d/n*e if n>1e-6 else 0)
A_=lambda *a:np.array(a,float)
# ================= 신경 가지 =================
V3=A_(-26,-99.5,1503);T3=A_(-26.5,-100,1491)
_sk=np.vstack([L[k] for k in('temporal_bone','sphenoid_bone','parietal_bone','frontal_bone')]).astype(float)
def outer(y,z,o=1.3):  # 머리뼈 가쪽 바깥면
    m=(np.hypot(_sk[:,1]-y,_sk[:,2]-z)<4)&(_sk[:,0]<-25);return A_(_sk[m,0].min()-o,y,z)
add('deep_temporal_nerves',cat_(V3,T3,(-34,-105,1497),(-44,-111,1503),*[outer(y,z) for y,z in((-117,1515),(-121,1527),(-124,1542),(-123,1558))]),1.0,.6);add('deep_temporal_nerves',cat_(T3,(-34,-101,1495),(-46,-102,1500),*[outer(y,z) for y,z in((-103,1514),(-103,1526),(-99,1542),(-94,1558))]),1.0,.6)
add('masseteric_nerve',cat_(V3,T3,(-35,-104,1504),(-42,-113,1494),(-48,-117,1489),into('masseter',(-48,-119,1480)),into('masseter',(-49,-122,1466),2.5)),1.1,.7)
add('nerve_to_medial_pterygoid',cat_(V3,T3,(-26,-104,1485),into('medial_pterygoid',(-24,-108,1478)),into('medial_pterygoid',(-25,-111,1470),3)),1.0,.6)
add('nerve_to_lateral_pterygoid',cat_(V3,T3+[-1,0,3],(-27,-103,1496),into('lateral_pterygoid',(-25,-106,1498),2),into('lateral_pterygoid',(-24,-109,1500),5)),1.0,.6)
mm=lambda y,z,o=1.6:near('mandible',(-20,y,z),0)+A_(o,0,0)
add('nerve_to_mylohyoid',cat_(V3,T3,(-32,-103,1481),mm(-108,1470),mm(-116,1458),mm(-126,1447),(-26,-134,1438),into('mylohyoid',(-19,-143,1430),.5),(-13,-152,1432)),1.1,.6)
hy=cat_((-11,-77,1489),(-17,-71,1486),(-25,-70,1480),(-30,-78,1466),(-32,-91,1449),(-29,-104,1440),(-24,-117,1438),(-17,-129,1437),(-14,-138,1438),into('genioglossus',(-14,-148,1440),2))
add('hypoglossal_nerve',hy,1.3,.8);add('hypoglossal_nerve',cat_(hy[7],into('hyoglossus',(-16,-133,1442),1)),.8,.6)
c1=cat_((-17,-66,1476),(-26,-70,1474));add('c1_fibres_via_hypoglossal_nerve',cat_(c1,hy[3]+[-1.6,0,0],hy[4]+[-1.6,0,1],hy[5]+[-1.5,0,-1.5],hy[6]+[-1,0,-2],into('geniohyoid',(-12,-132,1432),1)),.9,.6);add('c1_fibres_via_hypoglossal_nerve',cat_(hy[5]+[-1.5,0,-1.5],(-26,-110,1431),into('thyrohyoid',(-24,-112,1422),1)),.8,.6)
an=cat_(hy[4]+[-1,0,-1],(-31,-98,1430),(-30,-102,1405),(-29,-106,1382),(-31,-104,1373));add('ansa_cervicalis',an,1.0,.9)
for n in('C2','C3'): add('ansa_cervicalis',cat_(root(n,.8),(-33,-82,root(n)[2][2]-8),(-37,-92,1412),(-36,-99,1390),an[-1]),1.0,.9)
for m,p,q in(('sternohyoid',(-22,-116,1378),(-20,-122,1365)),('sternothyroid',(-23,-112,1370),(-20,-118,1355)),('omohyoid',(-30,-108,1388),(-32,-104,1378))): add('ansa_cervicalis',cat_(an[-2] if m!='sternothyroid' else an[-1],p,into(m,q,1)),.8,.5)
rs={'C1':cat_((-12,-66,1477),(-22,-68,1475),(-29,-73,1469))}
for i in range(2,9): rs[f'C{i}']=root(f'C{i}',.8)
for n,q in rs.items():
    e=gap[n] if n in gap else (-31,-76,1462) if n=='C1' else q[-1]+A_(-9,-4,-7);add('anterior_rami_of_cervical_nerves',cat_(q,e),1.5,1.4)
for n in('C3','C4'): e=rs[n][-1]+A_(-9,-4,-7);add('anterior_rami_of_cervical_nerves',cat_(e,e+A_(-6,6,-6),into('levator_scapulae',e+A_(-8,10,-10),1.5)),1.0,.6)
for n,m in(('C4','longus_colli'),('C5','scalenus_anterior'),('C6','scalenus_medius')): e=rs[n][-1];add('anterior_rami_of_cervical_nerves',cat_(e,e+A_(-3,-2,-3),into(m,e+A_(-6,-2,-6) if 'scal' in m else (-14,-84,e[2]-6),1)),.8,.5)
so=cat_((-14,-58,1478),(-20,-53,1479),(-24,-47,1477));add('suboccipital_nerve',so,1.1,1.0)
for m,p in(('rectus_capitis_posterior_major',(-23,-42,1476)),('rectus_capitis_posterior_minor',(-10,-40,1480)),('obliquus_capitis_superior',(-31,-46,1480)),('obliquus_capitis_inferior',(-24,-50,1466))): add('suboccipital_nerve',cat_(so[-1],(so[-1]+A_(*p))/2,into(m,p,1)),.8,.5)
for n in[f'C{i}' for i in range(2,9)]+[f'T{i}' for i in range(1,13)]+[f'L{i}' for i in range(1,6)]:
    q=root(n,.6);s=q[1]+A_(-3,7,-1);b=s+A_(-1,9,-3);add('posterior_rami_of_spinal_nerves',cat_(q[1],s,b),1.0,.9)
    z=b[2]-7;add('posterior_rami_of_spinal_nerves',cat_(b,b+A_(3,7,-4),into('multifidus',(-9,b[1]+13,z),1.5)),.75,.5)
    lt='longissimus_thoracis' if n[0]!='C' else 'semispinalis_capitis';add('posterior_rami_of_spinal_nerves',cat_(b,b+A_(-5,5,-5),into(lt,(b[0]-10,b[1]+10,z-3),1.5)),.75,.5)
_ab=[(-5,-88,1503),(-9,-97,1508),(-16,-99,1520),(-18.8,-107,1521),(-18.8,-116,1522.5),(-22,-126,1520)]
add('abducens_nerve',cat_(_ab,into('lateral_rectus',(-31,-136,1521),.5),into('lateral_rectus',(-34,-143,1522),1)),.9,.6,False)
add('dorsal_scapular_nerve',cat_(root('C5',.8),(-41,-78,1387),(-50,-70,1379),(-60,-52,1364),(-66,-34,1348),(-64,-20,1325),(-62,-10,1290),into('rhomboid_major',(-62,-8,1262),1),into('rhomboid_major',(-66,-6,1235),1)),1.2,.6)
add('lateral_pectoral_nerve',cat_(LC,(-107,-112,1330),(-104,-125,1322),(-101,-138,1312),into('pectoralis_major',(-99,-150,1298),1.5)),1.2,.7);add('lateral_pectoral_nerve',cat_((-104,-125,1322),(-90,-134,1318),into('pectoralis_major',(-78,-146,1310),1.5)),.9,.6)
mp=into('pectoralis_minor',(-105,-112,1300),1);add('medial_pectoral_nerve',cat_(MC,(-107,-103,1310),mp,near('pectoralis_minor',mp+A_(1,-25,-6))+A_(0,-3,0),into('pectoralis_major',mp+A_(2,-45,-12),1.5)),1.1,.6)
add('subclavian_nerve',cat_(UT,(-68,-97,1352),(-69,-103,1342),into('subclavius',(-70,-106,1332),1.5)),1.0,.6)
add('upper_subscapular_nerve',cat_(PC,(-109,-78,1322),into('subscapularis',(-108,-70,1312),1)),1.1,.7);ls=cat_(PC,(-117,-79,1312),(-123,-73,1296));add('lower_subscapular_nerve',cat_(ls,into('subscapularis',(-122,-66,1280),1)),1.1,.6);add('lower_subscapular_nerve',cat_(ls[-1],(-130,-68,1280),into('teres_major',(-136,-64,1266),1.5)),.9,.6)
for i,n in enumerate(('L1','L2','L3','L4')):
    q=root(n);add('anterior_rami_of_lumbar_nerves',cat_(q,q[-1]+A_(-6,-7,-7)),1.6,1.4);add('anterior_rami_of_lumbar_nerves',cat_(q[-1],q[-1]+A_(-1,-7,-3),into('psoas_major',q[-1]+A_(-2,-14,-6),2)),.9,.6)
for n in('T12','L1','L2','L3','L4'): q=root(n);add('anterior_rami_of_t12_l4',cat_(q,q[-1]+A_(-4,1,-6)),1.4,1.2);add('anterior_rami_of_t12_l4',cat_(q[-1]+A_(-4,1,-6),into('quadratus_lumborum',q[-1]+A_(-12,8,-12),1.5)),.9,.6)
TV=L['transversus_abdominis'].astype(float);cy=-105.
def wall(deg,z,o=1.):  # 배벽(배가로근 바깥면): 앞=0도, 오른쪽=90도
    a=np.arctan2(-(TV[:,0]+.7),-(TV[:,1]-cy));t=np.radians(deg)
    for w in(.09,.18,.35):
        m=(abs(a-t)<w)&(abs(TV[:,2]-z)<w*90)
        if m.sum()>3: break
    r=np.percentile(np.hypot(TV[m,0]+.7,TV[m,1]-cy),85)+o;return A_(-.7-np.sin(t)*r,cy-np.cos(t)*r,z)
add('iliohypogastric_nerve',cat_(root('L1'),(-34,-62,1019),(-60,-52,1003),(-88,-58,985),(-112,-72,972),wall(80,960),wall(65,935),wall(50,905),wall(35,875),wall(20,852)),1.2,.6)
add('ilioinguinal_nerve',cat_(root('L1'),(-34,-63,1013),(-60,-54,992),(-90,-62,968),(-111,-78,955),wall(82,940),wall(68,905),wall(55,875),wall(42,848),wall(28,826),(-24,-152,812)),1.2,.6)
for i in(1,2): q=SAC(i);add('nerve_to_piriformis',cat_(q[1:],into('piriformis',q[-1]+A_(-10,-6,-6),1.5)),1.1,.7)
add('nerve_to_obturator_internus',cat_(SAC(1)[1:],(-46,-31,850),(-60,-26,830),(-60,-19,819),(-51,-23,809),into('obturator_internus',(-46,-38,803),1)),1.2,.7);add('nerve_to_obturator_internus',cat_((-60,-19,819),into('gemellus_superior',(-66,-24,814),1)),.8,.6)
add('nerve_to_quadratus_femoris',cat_(root('L5'),(-46,-36,862),(-66,-40,836),(-77,-41,812),(-85,-45,798),into('gemellus_inferior',(-88,-47,792),.5),into('quadratus_femoris',(-93,-60,776),1)),1.2,.7)
q=SAC(4);q5=A_([-6,-12,812],[-12,-18,808],[-17,-22,805])
for r_,m,p in((q,'coccygeus',(-26,-26,816)),(q,'iliococcygeus',(-28,-36,806)),(q5,'pubococcygeus',(-17,-32,796)),(q5,'puborectalis',(-18,-42,786))): add('direct_branches_of_sacral_nerves_s4_s5',cat_(r_[1:] if r_ is q else r_,into(m,p,1)),1.0,.6)
sc2=np.array(sci);tg=np.gradient(sc2,axis=0);lat=np.cross(tg,[0,1,0]);lat/=np.linalg.norm(lat,axis=1,keepdims=True);lat*=np.sign(-lat[:,:1])
tp,fp=sc2-lat*2.5,sc2+lat*2.5;add('tibial_part_of_sciatic_nerve',tp,2.7,2.5,'s');add('common_fibular_part_of_sciatic_nerve',fp,2.1,2.0,'s')
def bra(k,Pm,z,m,p): i=np.argmin(abs(Pm[:,2]-z));a=Pm[i];t=into(m,p,2);add(k,cat_(a,a*.6+t*.4+A_(0,1,8),t),1.0,.6)
for z,m,p in((735,'semitendinosus',(-66,-36,700)),(735,'biceps_femoris',(-78,-34,690)),(690,'semimembranosus',(-62,-48,640)),(690,'adductor_magnus',(-72,-62,650))): bra('tibial_part_of_sciatic_nerve',tp,z,m,p)
bra('common_fibular_part_of_sciatic_nerve',fp,590,'biceps_femoris',(-104,-52,545))
# 청신경(제8뇌신경)
add('vestibulocochlear_nerve',cat_((-13,-84,1504),(-19,-81,1506),(-25,-80,1506),(-30,-87,1504)),1.3,1.0,False);add('vestibulocochlear_nerve',cat_((-25,-80,1506),(-31,-79,1507),(-35,-79,1507)),1.0,.8,False)
rep={};SKN={'abducens_nerve','vestibulocochlear_nerve'}
for k,P_ in N.items():
    w=[]
    for j,(P,a,b,push) in enumerate(P_):
        Q=spline(np.array(P,float));e0,e1=Q[0].copy(),Q[-1].copy();Q=gaussian_filter1d(Q,3,axis=0,mode='nearest');Q[0],Q[-1]=e0,e1;R=np.linspace(a,b,len(Q));r0=min(8,len(Q)//3)
        if push:
            for it in range(50):
                s,n=signed(Q);m=np.clip(R+.6-s,0,4);m[:r0]=0;m[-2:]*=.3
                if m.max()<.3: break
                m=gaussian_filter1d(m,2);Q=Q+n*m[:,None]*.6;e0,e1=Q[0].copy(),Q[-1].copy();Q=gaussian_filter1d(Q,1.3,axis=0,mode='nearest');Q[0],Q[-1]=e0,e1
        s,_=signed(Q);w.append((round(float((s[r0:]-R[r0:]).min()),1),int((s[r0:]<0).sum()),len(Q)));v,f=tube(Q,R,10);obj(out/f'{k}__{j:02d}.obj',v,f)
    rep[k]=w
print('신경',len(rep));print('뼈와 겹친 점이 있는 신경:',{k:(sum(x[1] for x in w),sum(x[2] for x in w)) for k,w in rep.items() if sum(x[1] for x in w)})
# ================= 판·띠 모양(인대, 근육) =================
rep2={}
def sheet(k,rows,th,nu=9,push=True,step=1.6,gapmm=.25,keep=1):
    """rows: [(왼쪽 점,오른쪽 점),…] 시작 부착선 → 끝 부착선. th: 두께(숫자 또는 줄마다). 뼈 표면 밖으로 밀어낸다."""
    C=np.array([[np.array(a,float)*(1-u)+np.array(b,float)*u for u in np.linspace(0,1,nu)] for a,b in rows]) if not isinstance(rows,np.ndarray) else rows
    d=np.linalg.norm(np.diff(C,axis=0),axis=2).mean(1);t=np.r_[0,np.cumsum(d)];nv=max(6,int(t[-1]/step));tt=np.linspace(0,t[-1],nv);X=PchipInterpolator(t,C)(tt);nu=X.shape[1];H=np.interp(tt,t,np.broadcast_to(np.array(th,float),(len(t),)))[:,None]*np.ones((1,nu))/2
    prof=np.sqrt(np.clip(1-np.linspace(-1,1,nu)**2*.9,0,1));H=H*prof
    if push:
        for it in range(40):
            s,n=signed(X.reshape(-1,3));s=s.reshape(nv,nu);n=n.reshape(nv,nu,3);m=np.clip(H+gapmm-s,0,4);m[:keep]=0;m[-keep:]=0
            if m.max()<.25: break
            X=X+n*gaussian_filter1d(gaussian_filter1d(m,1.2,axis=0),1,axis=1)[...,None]*.7;a,b=X[:keep].copy(),X[-keep:].copy();X=gaussian_filter1d(X,.9,axis=0,mode='nearest');X[:keep],X[-keep:]=a,b
    du,dv=np.gradient(X,axis=1),np.gradient(X,axis=0);n=np.cross(du,dv);n/=np.maximum(np.linalg.norm(n,axis=2,keepdims=True),1e-9)
    s=signed(X.reshape(-1,3))[0].reshape(nv,nu);rep2[k]=max(rep2.get(k,0),float((s[keep:-keep]<-.3).mean()));return slab(X,n*H[...,None])
def slab(X,O_,closed=False):  # 가운데 면 ± 두께 → 닫힌 입체
    nv,nu=X.shape[:2];v=np.vstack([(X+O_).reshape(-1,3),(X-O_).reshape(-1,3)]);I=np.arange(nv*nu).reshape(nv,nu);m=nv*nu;f=[]
    q=lambda a,b,c,d:f.extend([[a,b,c],[a,c,d]])
    for i in range(nv if closed else nv-1):
        k=(i+1)%nv
        for j in range(nu-1): q(I[i,j],I[i,j+1],I[k,j+1],I[k,j]);q(I[i,j]+m,I[k,j]+m,I[k,j+1]+m,I[i,j+1]+m)
        q(I[i,0]+m,I[i,0],I[k,0],I[k,0]+m);q(I[i,-1],I[i,-1]+m,I[k,-1]+m,I[k,-1])
    if not closed:
        for j in range(nu-1): q(I[0,j+1],I[0,j],I[0,j]+m,I[0,j+1]+m);q(I[-1,j],I[-1,j+1],I[-1,j+1]+m,I[-1,j]+m)
    f=np.array(f);vol=np.einsum('ij,ij->i',v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum();return v,(f if vol>0 else f[:,::-1])
save=lambda k,vf,j=0:obj(out/f'{k}__{j:02d}.obj',*vf)
fe,ti,fi='femur','tibia','fibula'
# 무릎
save('anterior_cruciate_ligament',sheet('acl',[(near(ti,(-79,-94,372)),near(ti,(-71,-95,372))),((-80,-85,379),(-74,-82,379)),((-83,-73,387),(-78,-71,389)),(near(fe,(-82,-66,388)),near(fe,(-80,-63,397)))],4.2,gapmm=0,keep=2))
save('posterior_cruciate_ligament',sheet('pcl',[(near(ti,(-79,-58,361)),near(ti,(-69,-57,361))),((-76,-59,370),(-68,-59,370)),((-72,-66,380),(-66,-64,378)),(near(fe,(-66,-78,386)),near(fe,(-65,-68,383)))],4.6,gapmm=0,keep=2))
md=lambda z,y,b:near(b,(-20,y,z));save('medial_collateral_ligament',sheet('mcl',[(md(400,-82,fe),md(400,-74,fe)),(md(385,-84,fe)+[1,0,0],md(385,-73,fe)+[1,0,0]),(md(371,-86,fe)+[2,0,0],md(371,-74,fe)+[2,0,0]),(md(358,-89,ti)+[1,0,0],md(358,-78,ti)+[1,0,0]),(md(338,-92,ti)+[1,0,0],md(338,-82,ti)+[1,0,0]),(md(318,-94,ti),md(318,-86,ti))],1.8))
save('lateral_collateral_ligament',sheet('lcl',[(near(fe,(-130,-76,397)),near(fe,(-130,-71,397))),((-116,-71,382),(-116,-67,382)),((-116,-67,368),(-116,-63,368)),(near(fi,(-125,-66,354)),near(fi,(-125,-61,354)))],3.2))
save('patellar_ligament',sheet('pl',[((-94,-114,366),(-72,-115,366)),((-93,-117.5,355),(-74,-118,355)),((-94,-120,343),(-78,-120,343)),(near(ti,(-94,-125,331)),near(ti,(-81,-125,331)))],3.0))
from scipy.interpolate import griddata,LinearNDInterpolator
def height(bn,box,top):  # 뼈 표면 높이(top=True 위쪽 면, False 아래쪽 면)
    v=np.vstack([og.at.refine(*og.load(ob/f'{p[0]}.obj'),60000)[0] for p in O[bn]['parts']]);m=(v[:,0]>box[0])&(v[:,0]<box[1])&(v[:,1]>box[2])&(v[:,1]<box[3])&(v[:,2]>box[4])&(v[:,2]<box[5]);v=v[m];k=np.round(v[:,:2]/1.5).astype(int);u,ix=np.unique(k,axis=0,return_inverse=True);ix=ix.ravel();z=np.full(len(u),-1e9 if top else 1e9);(np.maximum if top else np.minimum).at(z,ix,v[:,2]);return cKDTree(u*1.5),z
B_=(-125,-30,-125,-45);TT,TZ=height(ti,(*B_,350,385),True);FT,FZ=height(fe,(*B_,362,410),False)
hz=lambda T_,Z,p:(lambda d,i:(Z[i]/(d+.4)).sum(1)/(1/(d+.4)).sum(1))(*T_.query(p,k=5))
def meniscus(k,c,rx,ry,a0,a1,w):
    A=np.radians(np.linspace(a0,a1,46));rr=np.linspace(0,1,7);X=np.zeros((46,7,3));Hh=np.zeros((46,7));e=np.minimum(1,np.minimum(np.arange(46),45-np.arange(46))/6+.35)
    for i,a in enumerate(A):
        ww=w*e[i]**.4
        for j,r in enumerate(rr):
            x=c[0]+np.cos(a)*(rx-ww+ww*r);y=c[1]+np.sin(a)*(ry-ww+ww*r);p=np.array([[x,y]]);zb=hz(TT,TZ,p)[0]+.3;zt=min(hz(FT,FZ,p)[0]-.3,zb+(1.2+5.*r)*e[i]**.5);zt=max(zt,zb+.7);X[i,j]=[x,y,(zb+zt)/2];Hh[i,j]=(zt-zb)/2
    X=gaussian_filter1d(gaussian_filter1d(X,1.2,axis=0,mode='nearest'),.6,axis=1,mode='nearest');save(k,slab(X,np.stack([0*Hh,0*Hh,gaussian_filter1d(Hh,1.5,axis=0,mode='nearest')],2)));print(k,'두께',round(float(Hh[:,0].mean()*2),1),round(float(Hh[:,-1].mean()*2),1))
meniscus('medial_meniscus',(-59,-82),20.5,24.5,-145,145,9);meniscus('lateral_meniscus',(-93,-83),15.,17.,25,335,8.5)
# 발목
ta,ca,na='talus','calcaneus','navicular'
save('anterior_talofibular_ligament',sheet('atfl',[(near(fi,(-100,-76,-10)),near(fi,(-100,-74,-18))),((-95,-80,-11),(-95,-79,-18)),(near(ta,(-93,-86,-9)),near(ta,(-92,-85,-16)))],1.8))
save('posterior_talofibular_ligament',sheet('ptfl',[(near(fi,(-90,-52,-12)),near(fi,(-90,-54,-18))),((-84,-49,-12),(-84,-50,-17)),(near(ta,(-74,-44,-12)),near(ta,(-74,-44,-17)))],2.2))
save('calcaneofibular_ligament',sheet('cfl',[(near(fi,(-104,-67,-24)),near(fi,(-104,-61,-25))),((-101,-60,-32),(-101,-55,-32)),(near(ca,(-104,-54,-41)),near(ca,(-104,-49,-41)))],2.4))
save('deltoid_ligament',sheet('delt',[(near(ti,(-46,-90,-1)),near(ti,(-46,-70,-1))),((-50,-95,-10),(-53,-66,-10)),(near(na,(-52,-104,-20)),near(ta,(-54,-54,-19)))],2.2,nu=15));save('deltoid_ligament',sheet('delt',[(near(ti,(-46,-84,-3)),near(ti,(-46,-77,-3))),((-50,-82,-14),(-50,-73,-14)),(near(ca,(-50,-82,-29)),near(ca,(-50,-68,-29)))],2.0),1)
# 어깨
sp,cl='scapula','clavicle'
save('coracoacromial_ligament',sheet('ca',[(near(sp,(-158,-80,1343)),near(sp,(-147,-80,1343))),(near(sp,(-141,-96,1333)),near(sp,(-133,-84,1334)))],2.0))
save('acromioclavicular_ligament',sheet('ac',[(near(sp,(-151,-73,1356)),near(sp,(-151,-60,1356))),((-144.5,-74,1354),(-144.5,-62,1354)),(near(cl,(-136,-75,1360)),near(cl,(-136,-63,1360)))],1.6))
save('coracoclavicular_ligament',sheet('cc',[(near(sp,(-127,-84,1342)),near(sp,(-119,-79,1342))),(near(cl,(-128,-76,1338)),near(cl,(-118,-72,1338)))],3.0,step=.8,gapmm=0,keep=2));save('coracoclavicular_ligament',sheet('cc',[(near(sp,(-117,-76,1340)),near(sp,(-112,-70,1340))),(near(cl,(-114,-66,1338)),near(cl,(-104,-66,1338)))],3.0,step=.8,gapmm=0,keep=2),1)
# 팔꿉
hu,ra,ul='humerus','radius','ulna'
save('ulnar_collateral_ligament',sheet('ucl',[(near(hu,(-184,-73,1038)),near(hu,(-184,-66,1039))),((-190,-79,1030),(-190,-58,1033)),(near(ul,(-193,-82,1021)),near(ul,(-192,-53,1030)))],2.0,nu=13))
rh=L[ra][abs(L[ra][:,2]-1027)<3.5];rc=(rh[:,:2].max(0)+rh[:,:2].min(0))/2;rr=np.percentile(np.hypot(*(rh[:,:2]-rc).T),97)+1.1;ang=np.radians(np.linspace(-35,265,40))
ax=np.array([rc[0],rc[1],1026.]);u0=near(ul,[*rc,1026])-ax;u0=u0[:2]/np.linalg.norm(u0[:2]);b0=np.arctan2(u0[1],u0[0]);th=b0+np.radians(np.linspace(32,328,42))
X=np.array([[[rc[0]+np.cos(t)*rr,rc[1]+np.sin(t)*rr,z] for z in np.linspace(1022,1031,7)] for t in th]);e=[near(ul,X[0,3])-X[0,3],near(ul,X[-1,3])-X[-1,3]]
for i in range(5): X[i]+=e[0]*((5-i)/5)**1.5;X[-1-i]+=e[1]*((5-i)/5)**1.5
nn=np.zeros_like(X);nn[...,0]=X[...,0]-rc[0];nn[...,1]=X[...,1]-rc[1];nn/=np.linalg.norm(nn,axis=2,keepdims=True);save('annular_ligament_of_radius',slab(X,nn*.9))
save('radial_collateral_ligament',sheet('rcl',[(near(hu,(-246,-72,1050)),near(hu,(-246,-65,1050))),((-243,-79,1040),(-243,-63,1040)),((rc[0]-rr*.92,rc[1]-rr*.45,1028.5),(rc[0]-rr*.92,rc[1]+rr*.45,1028.5))],1.9))
# 엉덩관절과 골반
hb,sa='hip_bone','sacrum'
save('iliofemoral_ligament',sheet('ilf',[(near(hb,(-108,-118,846)),near(hb,(-98,-118,842))),((-113,-112,828),(-92,-114,824)),((-122,-106,808),(-96,-108,798)),(near(fe,(-131,-110,797)),near(fe,(-107,-110,764)))],4.,nu=15))
save('sacrotuberous_ligament',sheet('stl',[(near(sa,(-38,-2,862)),near(sa,(-9,0,803))),((-42,-13,835),(-27,-16,795)),((-50,-24,805),(-42,-27,784)),(near(hb,(-62,-22,786)),near(hb,(-50,-30,766)))],3.,nu=15))
save('sacrospinous_ligament',sheet('ssl',[(near(sa,(-24,-16,832)),near(sa,(-10,-17,802))),((-36,-24,824),(-30,-25,810)),(near(hb,(-46,-30,822)),near(hb,(-46,-32,814)))],2.4,nu=11))
# 척주
SPN=[b for b in V[1:]]+['sacrum'];S_=[]
def body(fn,z0,z1,xs,k=2.,st=3):
    P=[];pts=np.vstack([L[b] for b in SPN]+[L['intervertebral_disks']]).astype(float)
    for z in np.arange(z1,z0,-st):
        q=pts[(abs(pts[:,2]-z)<k)&(abs(pts[:,0]+.7)<xs)]
        if len(q): P.append([-.7,fn(q[:,1]),z])
    return np.array(P)
from scipy.ndimage import minimum_filter1d,maximum_filter1d
_bp=np.vstack([L[b] for b in SPN]+[L['intervertebral_disks']]).astype(float);zz=np.arange(1460,905,-3.);wd=np.interp(zz,[905,1080,1300,1462],[12,9.5,7,5]);AL=np.zeros((len(zz),9,3))
for j,u in enumerate(np.linspace(-1,1,9)):
    y=np.full(len(zz),np.nan)
    for i,z in enumerate(zz):
        m=(abs(_bp[:,2]-z)<3)&(abs(_bp[:,0]+.7-u*wd[i])<3);y[i]=_bp[m,1].min() if m.any() else np.nan
    g=np.isfinite(y);y=np.interp(-zz,-zz[g],y[g]);y=gaussian_filter1d(maximum_filter1d(minimum_filter1d(y,11),11),1.2)-1.6;AL[:,j]=np.c_[-.7+u*wd,y,zz]
AL=gaussian_filter1d(AL,1.,axis=1,mode='nearest');save('anterior_longitudinal_ligament',sheet('all',AL,1.6,step=3,push=False))
P_=np.array([[-.7,D[v]['front']+1.0,D[v]['z']] for v in V[1:]]+[[-.7,-45,925]]);wp=np.interp(P_[:,2],[925,1080,1300,1465],[4,4.5,5.5,7]);save('posterior_longitudinal_ligament',sheet('pll',np.stack([P_+np.c_[u*wp,0*wp,0*wp] for u in np.linspace(-1,1,7)],1),1.2,step=3,push=False))
tips=[];
for b in V[6:]+['sacrum']: v=L[b];v=v[abs(v[:,0]+.7)<6];
for b in V[6:]: v=L[b].astype(float);v=v[abs(v[:,0]+.7)<7];t=v[v[:,1]>v[:,1].max()-2];tips.append([-.7,t[:,1].mean()+1.4,t[:,2].mean()])
v=L[sa].astype(float);v=v[(abs(v[:,0]+.7)<6)&(v[:,2]>880)];t=v[np.argmax(v[:,1]-.0*v[:,2])];tips.append([-.7,t[1]+1,t[2]]);tips=np.array(tips);tips=tips[np.argsort(-tips[:,2])]
save('supraspinous_ligament',sheet('ssp',np.stack([tips+[u*3.2,0,0] for u in np.linspace(-1,1,7)],1),2.0,step=3))
nt=[]
for b in V[1:7]: v=L[b].astype(float);v=v[abs(v[:,0]+.7)<7];t=v[v[:,1]>v[:,1].max()-2.5];nt.append([-.7,t[:,1].mean(),t[:,2].mean()])
oc=L['occipital_bone'].astype(float);oc=oc[(abs(oc[:,0])<5)&(oc[:,2]<1535)];i0=oc[np.argmax(oc[:,1])];i1=oc[(oc[:,2]<1490)|(oc[:,1]<-25)];lo=i1[np.argmax(i1[:,1])];nt=np.array([[-.7,lo[1]+1,lo[2]]]+nt);bk=np.array([[-.7,i0[1],i0[2]]]+[[-.7,np.interp(z,[nt[-1][2],i0[2]],[nt[-1][1]+1.5,i0[1]-6]),z+4] for z in nt[1:,2]]);bk[-1]=nt[-1]+[0,1.5,1]
save('nuchal_ligament',sheet('nl',np.stack([nt*(1-u)+bk*u for u in np.linspace(0,1,9)],1),1.8,step=3,push=False));print('inion',i0,'opisthion',lo)
# 작은허리근: 큰허리근 앞면 위
pm=lambda z,o:(lambda q:q)(near('psoas_major',(-28 if z>960 else -45,-140,z)))+A_(0,-o,0)
rows=[(near('t12_vertebra',(-26,-82,1062)),near('t12_vertebra',(-24,-92,1058))),(near('l1_vertebra',(-34,-84,1040))+A_(-3,0,0),near('l1_vertebra',(-32,-98,1038))+A_(-3,-1,0))]
for z,w in((1015,7),(990,6.5),(965,4),(935,2.6),(900,2.4),(865,2.4)):
    c=pm(z,1.8) if z>950 else near('psoas_major',(-20,-112 if z>880 else -125,z))+A_(2.2,-1.2,0);rows.append((c+A_(-w,.6,0),c+A_(w,.6,0)))
rows.append((near(hb,(-68,-122,838))+A_(-3,-1,2),near(hb,(-60,-122,834))+A_(0,-1,2)));rows.append((near(hb,(-66,-122,826)),near(hb,(-50,-125,818))))
save('psoas_minor',sheet('psoas_minor',rows,[2.5,5,6.5,6,3,2,1.8,1.7,1.6,1.4],nu=11))
print('인대·근육 뼈 속 비율',{k:round(v,2) for k,v in rep2.items() if v>.01})
# ================= 샘·자궁 등 덩어리 모양: 거리장 → 표면 =================
def nets(fn,lo,hi,h):  # surface nets
    ax=[np.arange(a,b+h,h) for a,b in zip(lo,hi)];Gd=np.stack(np.meshgrid(*ax,indexing='ij'),-1);n=Gd.shape[:3];D_=fn(Gd.reshape(-1,3)).reshape(n);S_=D_<0;c=np.zeros(tuple(x-1 for x in n)+(3,));w=np.zeros(tuple(x-1 for x in n))
    for a in range(3):
        A0=np.take(D_,range(n[a]-1),a);A1=np.take(D_,range(1,n[a]),a);X_=(A0<0)!=(A1<0);t=np.where(X_,A0/np.where(A0==A1,1,A0-A1),0);b,cx=[x for x in range(3) if x!=a]
        for i in(0,1):
            for j in(0,1):
                sl=[slice(None)]*3;sl[b]=slice(i,n[b]-1+i);sl[cx]=slice(j,n[cx]-1+j);x=X_[tuple(sl)];tt=t[tuple(sl)];p=np.zeros(x.shape+(3,));p[...,a]=tt;p[...,b]=i;p[...,cx]=j;c+=p*x[...,None];w+=x
    act=w>0;id_=np.full(act.shape,-1);id_[act]=np.arange(act.sum());ii=np.argwhere(act);v=(ii+c[act]/w[act][:,None])*h+np.array([a[0] for a in ax]);f=[]
    for a in range(3):
        b,cx=(a+1)%3,(a+2)%3;A0=np.take(S_,range(n[a]-1),a);A1=np.take(S_,range(1,n[a]),a);e=np.argwhere(A0!=A1);e=e[(e[:,b]>0)&(e[:,cx]>0)&(e[:,b]<n[b]-1)&(e[:,cx]<n[cx]-1)];fl=S_[tuple(e.T)]
        def g_(db,dc): q=e.copy();q[:,b]-=db;q[:,cx]-=dc;return id_[tuple(q.T)]
        q=np.c_[g_(0,0),g_(1,0),g_(1,1),g_(0,1)];q=np.where(fl[:,None],q,q[:,::-1]);f+=[q[:,[0,1,2]],q[:,[0,2,3]]]
    f=np.vstack(f);vol=np.einsum('ij,ij->i',v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum();f=f if vol>0 else f[:,::-1]
    for _ in range(3):  # 가벼운 다듬기
        m=np.zeros_like(v);k=np.zeros(len(v))
        for i in range(3): np.add.at(m,f[:,i],v[f[:,(i+1)%3]]);np.add.at(k,f[:,i],1)
        v=v*.5+m/np.maximum(k,1)[:,None]*.5
    return v,f
def ell(c,r,R=None):
    c,r=A_(*c),A_(*r)
    def g(p): q=p-c;q=q if R is None else q@R;k=np.linalg.norm(q/r,axis=1);return (k-1)*r.min()*np.where(k<1,1,1.2)
    return g
def cap(P,R,fl=(1,1,1)):
    P=np.array(P,float);R=np.broadcast_to(np.array(R,float),(len(P),));Q=spline(P,.8);t=np.linspace(0,1,len(Q));rr=np.interp(t,np.linspace(0,1,len(P)),R);T_=cKDTree(Q/np.array(fl))
    def g(p): d,i=T_.query(p/np.array(fl),k=6);return (d-rr[i]).min(1)
    return g
def su(*F,k=2.5):
    def g(p):
        d=F[0](p)
        for f in F[1:]: e=f(p);h=np.clip(.5+.5*(e-d)/k,0,1);d=e*(1-h)+d*h-k*h*(1-h)
        return d
    return g
def minus(F,ks,o=.5):
    T_=[]
    for k in ks:
        for g in [x for x in MG if k in x['items'] and x['side']!='L']:
            for p in g['files']:
                v,f=og.load(p);v=warp.warp(v) if 'bp3d30' in p else v;v,f=og.at.refine(v,f,20000);T_.append((cKDTree(v),v,og.rb.normals(v,f)))
    def g(p):
        d=F(p);m=d<3
        for t,v,n in T_: e,i=t.query(p[m],k=3);s=((p[m][:,None]-v[i])*n[i]).sum(2).mean(1);s=np.where(s<0,-e[:,0],e[:,0]);d[m]=np.maximum(d[m],o-s)
        return d
    return g
import json;sys.path.insert(0,'map');import warp;MG=json.load(open('map/groups.json',encoding='utf-8'))
mx=lambda p:[-1.4-p[0],p[1],p[2]]
def big(v,f,mn=60): c=[x for x in og.at.comps(v,f) if len(x[1])>mn];return c[0]
lob=[(-23.5,-101,1409),(-22,-100,1397),(-18.7,-98,1382),(-16.5,-98,1366)];th_=su(cap(lob,[2.4,5.,8.,6.2]),cap([mx(p) for p in lob],[2.4,5.,8.,6.2]),cap([(-14,-106,1375),(-.7,-110,1375),(12.6,-106,1375)],[5,4.2,5]),k=3)
save('thyroid_gland',big(*nets(minus(th_,['trachea','thyroid_cartilage','cricoid_cartilage','larynx','esophagus'],.4),(-32,-125,1350),(31,-82,1420),1.)))
pg=su(ell((-61,-103,1482),(7.5,15,19)),ell((-55,-90,1466),(8,8,17)),ell((-51,-88,1484),(8,6,11)),k=5)
save('parotid_gland',big(*nets(minus(pg,['mandible','masseter','sternocleidomastoid','temporal_bone','digastric'],.6),(-76,-125,1440),(-38,-72,1508),1.)))
dp=[near('masseter',(-90,y,z))+A_(-1.6,0,0) for y,z in((-112,1488),(-122,1487),(-132,1485),(-142,1482))];Q=spline(np.vstack([[(-61,-108,1487)],dp,[(-47,-149,1477),(-41,-149,1473)]]));save('parotid_gland',tube(Q,np.full(len(Q),1.3),10),1)
# 자궁, 자궁관, 난소, 질
X0=-.7;ut=su(cap([(X0,-53,807),(X0,-56,820),(X0,-65,833)],[9.5,9,9.5]),ell((X0,-88,845),(21,24,13.5),np.array([[1,0,0],[0,.94,-.34],[0,.34,.94]])),k=9)
save('uterus',nets(ut,(-30,-122,790),(29,-38,868),1.3))
tb=[(-19,-98,852),(-31,-94,858),(-43,-84,861),(-53,-70,857),(-54,-58,849),(-47,-53,843)];Q=spline(np.array(tb,float));R=np.interp(np.linspace(0,1,len(Q)),[0,.45,.8,.95,1],[1.6,2.0,3.2,3.6,5.2])
for s_,j in((0,0),(1,1)):
    v,f=tube(Q,R,14);v=v*[-1,1,1]+[-1.4,0,0] if s_ else v;save('uterine_tubes',(v,f[:,::-1] if s_ else f),j)
    v,f=nets(ell((-41,-61,838),(7,14,9),None),(-52,-80,825),(-30,-42,852),.9);v=v*[-1,1,1]+[-1.4,0,0] if s_ else v;save('ovaries',(v,f[:,::-1] if s_ else f),j)
save('vagina',nets(cap([(X0,-53,808),(X0,-56,795),(X0,-64,778),(X0,-73,760)],[5.2,5,4.6,4.2],(2.4,1,1)),(-22,-85,748),(21,-40,820),1.))
# 사랑니
from scipy.spatial.transform import Rotation as RT
for u in('upper','lower'):
    p=[x for x in G[f'{u}_second_molar']['parts']][0][0];v,f=og.load(ob/f'{p}.obj');c=v.mean(0);c1=L[f'{u}_first_molar'].mean(0);v=(v-c)*[.92,.88,.9];c2=c+(c-c1)*[.8,.93,.7]
    if u=='upper': save('upper_third_molar',(v+c2+[0,0,1.2],f));continue
    best=None;w=v[::max(1,len(v)//220)];rt_=w[:,2]<np.percentile(w[:,2],45);cr=w[:,2]>np.percentile(w[:,2],60)  # 뿌리는 턱뼈 안, 치아머리는 밖이 되는 자리 찾기
    for yaw in(0,-15,-30):
        for pit in(0,20,40):
            R_=RT.from_euler('zx',[yaw,pit],degrees=True).as_matrix();q=w@R_.T
            for dx in(-4,-2.5,-1,.5):
                for dy in(-1,.5,2):
                    for dz in(-5,-3.5,-2):
                        s_=signed(q+c2+[dx,dy,dz])[0];k=(s_[rt_]>0).mean()+.8*(s_[cr]<0).mean()+.03*abs(dz+3)+.01*abs(dy)+.002*abs(yaw+pit)
                        if best is None or k<best[0]: best=(k,(s_[rt_]>0).mean(),(s_[cr]<0).mean(),yaw,pit,dx,dy,dz,R_)
    print('아래 사랑니: 점수, 뿌리 밖, 머리 묻힘, 각도, 이동',[round(float(x),2) for x in best[:8]]);save('lower_third_molar',(v@best[8].T+c2+best[5:8],f))
# 귀
th=np.linspace(0,2*np.pi,72,endpoint=False);r=np.linspace(.16,1,16);cy_,cz=-74.,1503.
def outl(t):  # 귓바퀴 테두리(뒤=0도, 위=90도)
    y,z=np.cos(t),np.sin(t);return np.stack([np.where(y>0,24,12)*y*(1-.12*(z<-.5)),np.where(z>0,32,31)*z],-1)
Ou=outl(th);X=np.zeros((72,16,3))
for i,t in enumerate(th):
    for j,q in enumerate(r):
        y,z=Ou[i]*q+[-6*(1-q),-3*(1-q)];back=np.cos(t)>-.55;lobe=np.sin(t)<-.72
        g_=lambda c,w:np.exp(-((q-c)/w)**2);h=6.*g_(.97,.07)*(0 if lobe else 1)*(1 if back or np.sin(t)>.3 else .25)+4.2*g_(.62,.1)*(1 if back and not lobe else .2)-7*np.clip(1-q/.5,0,1)**.8+(6*np.exp(-((t-np.pi)/.35)**2)*g_(.45,.16))+(2. if lobe else 0)*g_(.7,.3)
        X[i,j]=[-(63.5+.42*max(y+16,0)+h),cy_+y,cz+z]
X=gaussian_filter1d(gaussian_filter1d(X,2.6,axis=0,mode='wrap'),.7,axis=1,mode='nearest');du,dv=np.gradient(X,axis=1),np.roll(X,-1,0)-np.roll(X,1,0);n=np.cross(du,dv);n/=np.linalg.norm(n,axis=2,keepdims=True);save('auricle',slab(X,n*1.15,True))
def hollow(P,R,w=.9,k=20):
    Q=spline(np.array(P,float),1.);R=np.interp(np.linspace(0,1,len(Q)),np.linspace(0,1,len(R)),R);v,f=tube(Q,R,k);v2,_=tube(Q,R-w,k);m=len(Q)*k;f=f[(f<m).all(1)];a=np.arange(k);b=(a+1)%k;e=(len(Q)-1)*k
    return np.vstack([v[:m],v2[:m]]),np.vstack([f,f[:,::-1]+m,np.c_[a,a+m,b],np.c_[b,a+m,b+m],np.c_[e+a,e+b,e+a+m],np.c_[e+b,e+b+m,e+a+m]])
save('external_acoustic_meatus',hollow([(-65,-80,1501),(-59,-81.5,1502),(-52,-84,1502),(-43,-87,1500)],[5.2,4.3,4.0,4.8]))
dc=A_(-42,-87.4,1499.8);dn=A_(-.82,-.2,-.5);dn/=np.linalg.norm(dn);du_=np.cross(dn,[0,0,1]);du_/=np.linalg.norm(du_);dv_=np.cross(du_,dn);X=np.array([[dc+(du_*np.cos(t)*3.7+dv_*np.sin(t)*4.)*q-dn*1.6*(1-q)**1.3 for q in np.linspace(.002,1,8)] for t in np.linspace(0,2*np.pi,40,endpoint=False)]);save('tympanic_membrane',slab(X,np.broadcast_to(dn*.18,X.shape),True))
um=dc-dn*1.9;mh=um+A_(1.2,.4,6.2);inc=mh+A_(1.6,2.3,-.4);st=A_(-36.2,-83.6,1500.6)
save('auditory_ossicles',nets(su(cap([um,(um+mh)/2,mh],[.55,.6,.8]),ell(mh,(1.5,1.5,1.7)),k=.6),um-4,mh+4,.17),0);save('auditory_ossicles',nets(su(ell(inc,(1.4,1.7,1.5)),cap([inc,inc+A_(.3,.2,-3.6),st+A_(-1.2,0,.2)],[.9,.6,.45]),cap([inc,inc+A_(.2,3.4,.2)],[.9,.4]),k=.5),np.minimum(inc,st)-5,np.maximum(inc,st)+5,.18),1)
sf=st+A_(3.0,.2,.4);save('auditory_ossicles',nets(su(cap([st-A_(1,0,0),st],[.5,.45]),cap([st,st+A_(1.3,-1.2,.2),sf+A_(0,-1.1,0)],[.33]*3),cap([st,st+A_(1.3,1.3,.2),sf+A_(0,1.1,0)],[.33]*3),ell(sf,(.4,1.6,.85)),k=.25),st-3,sf+3,.13),2)
# 달팽이관: 2.5바퀴, 꼭대기는 앞가쪽
cc=A_(-30.5,-90,1502.5);axc=A_(-.62,-.72,-.3);axc/=np.linalg.norm(axc);e1=np.cross(axc,[0,0,1]);e1/=np.linalg.norm(e1);e2=np.cross(axc,e1);t=np.linspace(0,2.55*2*np.pi,150);u=t/t[-1];rad=4.1*(1-u)**.8+.75;Q=cc+np.outer(4.6*u**1.15-1.5,axc)+np.outer(rad*np.cos(t),e1)+np.outer(rad*np.sin(t),e2);save('cochlea',tube(Q,1.25*(1-u)+.5,14))
vs=A_(-34,-83.5,1503);save('semicircular_canals',nets(su(ell(vs,(2.4,3.2,2.4)),k=1),vs-5,vs+5,.5),0);save('semicircular_canals',tube(spline(np.array([Q[0],vs]),.5),np.full(len(spline(np.array([Q[0],vs]),.5)),1.2),12),4)
c0=vs+A_(-1.5,3.5,1.5);s2=2**-.5
for j,(a,b,o_) in enumerate(((A_(-s2,-s2,0),A_(0,0,1),A_(0,0,2.6)),(A_(-s2,s2,0),A_(0,0,1),A_(-.6,1.8,.6)),(A_(-s2,-s2,.45),A_(-s2,s2,.25),A_(-1.4,.6,0)))): a=a/np.linalg.norm(a);b=b-a*(a@b);b/=np.linalg.norm(b);cn=c0+o_;d0=np.arctan2((vs-cn)@b,(vs-cn)@a);t=d0+np.radians(np.linspace(48,312,40));Q2=cn+np.outer(3.3*np.cos(t),a)+np.outer(3.3*np.sin(t),b);Q2=spline(np.vstack([[vs],Q2,[vs]]),.3);e=np.arange(len(Q2));save('semicircular_canals',tube(Q2,.62+.5*np.exp(-((e-len(Q2)*.1)/4)**2),12),j+1)
Q=spline(A_([-37.5,-89,1500],[-31,-95,1496],[-23,-104,1491],[-15,-112,1487]));save('auditory_tube',tube(Q,np.interp(np.linspace(0,1,len(Q)),[0,.45,1],[1.8,1.1,2.9]),14))
import collections;print('파일',len(list(out.glob('*.obj'))),'구조',len({p.name.split('__')[0] for p in out.glob('*.obj')}))
