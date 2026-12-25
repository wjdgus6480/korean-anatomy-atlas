# 전신 제작 도구. 사용법:
#   python atlas.py <OBJ폴더> <catalog.json> <출력 루트> <작업 수> [id,id...]
# catalog.json의 뼈와 근육마다 GLB와 방향별 투명 PNG를 만든다. 이미 있는 파일은 건너뛴다.
# 필요 패키지: numpy pillow scipy. render_bones.py와 render_muscles.py가 같은 폴더에 있어야 한다.
import sys,json,time,importlib.util,traceback,os,numpy as np
from pathlib import Path
from PIL import Image
from PIL.PngImagePlugin import PngInfo
from scipy.ndimage import gaussian_filter,map_coordinates
from scipy.spatial import cKDTree
def _imp(n):
    s=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
rb=_imp('render_bones')
VIEW=rb.VIEW
import ctypes
try: _dll=ctypes.CDLL(str(Path(__file__).resolve().with_name('raster.dll')))
except OSError: _dll=None  # raster.dll이 없으면 느린 numpy 방식을 씀
def raster(X,Y,z,f,W,H):
    if _dll is None: return raster_np(X,Y,z,f,W,H)
    A=lambda q,t:np.ascontiguousarray(q,t);p=lambda q:q.ctypes.data_as(ctypes.c_void_p)
    X,Y,z,f=A(X,np.float64),A(Y,np.float64),A(z,np.float64),A(f,np.int32);Zb=np.full((H,W),-1e9,np.float32);T=np.full((H,W),-1,np.int32);U=np.zeros((H,W),np.float32);V=np.zeros((H,W),np.float32)
    _dll.raster(p(X),p(Y),p(z),p(f),len(f),W,H,p(Zb),p(T),p(U),p(V));return Zb,T,U,V
def raster_np(X,Y,z,f,W,H):
    """작은 삼각형은 묶어서, 큰 삼각형은 하나씩 칠하는 z-buffer"""
    Zb=np.full(W*H,-1e9,np.float32);T=np.full(W*H,-1,np.int32);U=np.zeros(W*H,np.float32);V=np.zeros(W*H,np.float32)
    a,b,d=f.T;D=(Y[b]-Y[d])*(X[a]-X[d])+(X[d]-X[b])*(Y[a]-Y[d])
    x0=np.floor(np.minimum(np.minimum(X[a],X[b]),X[d])).astype(int);x1=np.ceil(np.maximum(np.maximum(X[a],X[b]),X[d])).astype(int)+1
    y0=np.floor(np.minimum(np.minimum(Y[a],Y[b]),Y[d])).astype(int);y1=np.ceil(np.maximum(np.maximum(Y[a],Y[b]),Y[d])).astype(int)+1
    n=np.maximum(x1-x0,y1-y0);ok=abs(D)>1e-9;lo=0
    def put(idx,px,py):
        A,B,C=a[idx][:,None],b[idx][:,None],d[idx][:,None];dd=D[idx][:,None];gx=px+.5;gy=py+.5
        l=((Y[B]-Y[C])*(gx-X[C])+(X[C]-X[B])*(gy-Y[C]))/dd;m=((Y[C]-Y[A])*(gx-X[C])+(X[A]-X[C])*(gy-Y[C]))/dd;q=1-l-m
        o=(l>=-1e-6)&(m>=-1e-6)&(q>=-1e-6)&(px>=0)&(px<W)&(py>=0)&(py<H)
        if not o.any(): return
        zz=(l*z[A]+m*z[B]+q*z[C])[o];k=(py*W+px)[o];t=np.broadcast_to(idx[:,None],o.shape)[o];l=l[o];m=m[o]
        zz=zz.astype(np.float32);np.maximum.at(Zb,k,zz);w=zz>=Zb[k];k=k[w];T[k]=t[w];U[k]=l[w];V[k]=m[w]
    for s in(4,8,16,32,64,128):
        I=np.nonzero(ok&(n>lo)&(n<=s))[0];lo=s
        gy,gx=np.divmod(np.arange(s*s),s);step=max(1,1500000//(s*s))
        for i in range(0,len(I),step): J=I[i:i+step];put(J,x0[J][:,None]+gx,y0[J][:,None]+gy)
    for t in np.nonzero(ok&(n>128))[0]:
        gy,gx=np.mgrid[max(y0[t],0):min(y1[t],H),max(x0[t],0):min(x1[t],W)]
        if gx.size: put(np.array([t]),gx.reshape(1,-1),gy.reshape(1,-1))
    r=lambda q:q.reshape(H,W)
    return r(Zb),r(T),r(U),r(V)
def cam(P,view,S,fill=.9):
    r,u=(np.array(q,float) for q in VIEW[view]);w=np.cross(r,u);x,y,z=P@r,P@u,P@w
    k=S*fill/max(np.ptp(x),np.ptp(y));W=int(np.ptp(x)*k)+9;H=int(np.ptp(y)*k)+9
    return (x-x.min())*k+4,(y.max()-y)*k+4,z,k,W,H,(r,u,w)
def render(v,f,view,path,size=2048,ss=2,surface=None):
    N=rb.normals(v,f);S=size*ss;X,Y,z,k,W,H,(r,u,w)=cam(v,view,S);ext=np.ptp(v,axis=0).max();g=float(np.clip(ext/170,.12,1.6))
    W+=-W%ss;H+=-H%ss;Zb,T,U,V=raster(X,Y,z,f,W,H);M0=T>=0
    bl=lambda q:q.reshape(H//ss,ss,W//ss,ss).swapaxes(1,2).reshape(H//ss,W//ss,-1)
    bz=bl(Zb);flat=bl(M0).all(2)&(np.ptp(bz,axis=2)<6*ss/k)
    M=M0&~np.repeat(np.repeat(flat,ss,0),ss,1);M[::ss,::ss]|=flat;F=f[T[M]];l,m=U[M][:,None],V[M][:,None];q=1-l-m
    n=N[F[:,0]]*l+N[F[:,1]]*m+N[F[:,2]]*q;n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
    pos=(v[F[:,0]]*l+v[F[:,1]]*m+v[F[:,2]]*q);nv=np.c_[n@r,n@u,n@w];nv[nv[:,2]<0]*=-1
    ao=np.ones(len(F));yy,xx=np.nonzero(M);zc=Zb[M]
    for mm in(1.5*g,5*g,14*g):
        sg=mm*k;st=max(1,int(sg/6));Ms=M0[::st,::st].astype(np.float32);Zs=np.where(M0[::st,::st],Zb[::st,::st],0)
        G=gaussian_filter(Zs,sg/st)/np.maximum(gaussian_filter(Ms,sg/st),1e-3)
        ao*=np.exp(-.55*np.clip((map_coordinates(G,np.stack([yy/st,xx/st]),order=1,mode='nearest')-zc)/mm,0,2.2))
    nl=lambda d:np.clip(nv@(np.array(d)/np.linalg.norm(d)),0,1)
    key,fill,rim=nl([-.55,.65,.75]),nl([.8,.1,.6]),nl([.2,-.7,.35]);pg=pos/g+3000
    a1,a2,a3=rb.noise(pg,9,1),rb.noise(pg,2.2,2),rb.noise(pg,.7,3)
    mix=np.clip(.22*(a1-.5)*2+.12*(a2-.5)*2+.30*(1-ao)+.10,0,1)[:,None]
    alb=(np.array([.80,.69,.50])*(1-mix)+np.array([.60,.45,.27])*mix)*(1+.07*(a3-.5))[:,None];gloss=.07
    if surface is not None: alb,gloss=surface(pos,T[M],np.c_[l,m,q],F,alb,ao)
    L=(.30*ao)[:,None]*np.array([.95,.97,1.05])+(.95*key*(.35+.65*ao))[:,None]*np.array([1.04,1,.94])+(.26*fill*ao)[:,None]*np.array([.92,.97,1.08])+(.08*rim)[:,None]
    h=np.array([-.55,.65,.75]);h=h/np.linalg.norm(h)+[0,0,1];h/=np.linalg.norm(h)
    col=alb*L+(gloss*np.clip(nv@h,0,1)**24*ao)[:,None];col=np.clip(col,0,None);col=np.clip(col*(1+col/2.2)/(1+col)*1.12,0,1)**(1/2.2)
    W2,H2=-(-W//ss),-(-H//ss);I=np.zeros((H,W,4),np.float32);I[M,:3]=col;I[M,3]=1
    c0=I[::ss,::ss][flat];I=I.reshape(H2,ss,W2,ss,4).mean((1,3));I[flat]=c0;A=I[...,3:];I[...,:3]=np.where(A>0,I[...,:3]/np.maximum(A,1e-6),0)
    O=np.zeros((size,size,4),np.uint8);oy,ox=(size-H2)//2,(size-W2)//2;O[oy:oy+H2,ox:ox+W2]=(I*255+.5).astype(np.uint8)
    pi=PngInfo();pi.add_itxt('Copyright',rb.ATTR+' (rendered/adapted)');tmp=str(path)+'.tmp';Image.fromarray(O,'RGBA').save(tmp,format='PNG',pnginfo=pi,compress_level=5);os.replace(tmp,path)
def refine(v,f,target=22000):
    while len(f)*4<=target: v,f=rb.loop(v,f)
    return v,f
class Fibre:
    """근육 한 부분의 섬유 결과 힘줄 색. 원본에 없는 설명용 표현."""
    def __init__(s,v,f,seed):
        s.c=v.mean(0);C=v-s.c;s.ax=np.linalg.eigh(C.T@C)[1][:,::-1];L=C@s.ax;s.ext=np.ptp(L[:,0]);s.wid=np.ptp(L[:,1]);s.seed=seed
        s.B=np.linspace(L[:,0].min(),L[:,0].max(),17);h=s.ext/14;mid=[];wd=[]
        for b in s.B:
            k=abs(L[:,0]-b)<h
            if k.sum()<3: k=np.argsort(abs(L[:,0]-b))[:6]
            q=L[k,1:];mid.append((q.max(0)+q.min(0))/2);wd.append(np.ptp(q[:,0]))
        s.C=gaussian_filter(np.array(mid),(1,0),mode='nearest');wd=np.array(wd);s.mw=np.median(wd);s.hw=np.maximum(gaussian_filter(wd,1.2,mode='nearest')/2,1e-3);s.fan=s.ext/s.wid<1.9
        a,b=wd[:4].mean(),wd[-4:].mean();s.sg=1 if a<=b else -1  # 좁은 쪽을 모이는 점으로 봄
        s.tip=np.array([s.B[0] if s.sg>0 else s.B[-1],*(s.C[0] if s.sg>0 else s.C[-1])])
        s.spread=min(a,b)/max(a,b,1e-6)
        # 두께: 안쪽 법선 방향으로 마주 보는 표면까지의 거리
        n=rb.normals(v,f);idx=np.arange(len(v));P,NN=v,n
        if len(v)>9000: sel=np.random.default_rng(0).choice(len(v),9000,False);P,NN=v[sel],n[sel]
        t=cKDTree(P);kk=min(160,len(P));d,j=t.query(v,k=kk);dirs=P[j]-v[:,None];along=-(dirs*n[:,None]).sum(2)
        opp=(NN[j]*n[:,None]).sum(2)<-.2;good=opp&(along>.72*np.maximum(d,1e-6))&(d>1e-4);th=np.where(good,d,np.inf).min(1);far=d[:,-1];th=np.where(np.isfinite(th),th,far)
        ref=np.percentile(th,85);q=th/ref
        nb=np.minimum(kk,14);q=np.median(q[j[:,:nb]] if len(P)==len(v) else q[sel][j[:,:nb]],axis=1)
        bm=np.array([np.median(q[k]) if (k:=abs(L[:,0]-b)<h).sum()>2 else 1 for b in s.B]);lo=bm<.52;run=np.cumprod(lo)|np.cumprod(lo[::-1])[::-1]  # 힘줄은 양 끝에서 이어진 구간에만
        end=np.interp(L[:,0],s.B,np.where(run>0,bm,1.));s.pos=(L[:,0]-L[:,0].min())/max(np.ptp(L[:,0]),1e-6)
        s.thin=1/(1+np.exp((q-.75)/.06))/(1+np.exp((end-.47)/.05))*(ref>.13*s.mw)*(s.ext/s.mw>2.2);s.flat=ref<.4*s.mw
    mode=None;hole=None
    def coords(s,p):
        if s.mode in('down_front','up_front'):  # 몸통 벽: 앞쪽으로 갈수록 내려가는/올라가는 결
            cy=-35.;R=120.;arc=np.arctan2(-(p[:,1]-cy),np.abs(p[:,0])+1e-6)*R;sg=1 if s.mode=='down_front' else -1
            return np.c_[(p[:,2]+sg*arc*.9)/1.2,np.zeros(len(p)),(p[:,2]-sg*arc)/55]
        if s.mode=='horiz':  # 배가로근: 몸통을 가로로 두르는 결
            arc=np.arctan2(-(p[:,1]+35.),np.abs(p[:,0])+1e-6)*120.;return np.c_[p[:,2]*1.2,np.zeros(len(p)),arc/55]
        if s.mode=='vert':  # 이마·뒤통수: 위아래로 가는 결
            return np.c_[np.arctan2(p[:,1]+80.,p[:,0])*80,np.zeros(len(p)),p[:,2]/55]
        if s.mode=='ring':  # 눈·입 둘레의 고리 모양 결
            c=(s.c if s.hole is None else s.hole);d=np.c_[p[:,0]-c[0],p[:,2]-c[2]];return np.c_[np.hypot(d[:,0],d[:,1]*1.25)*1.3,np.zeros(len(p)),np.arctan2(d[:,1],d[:,0])*.6]
        if s.mode=='dome':  # 가로막: 중심널힘줄에서 퍼지는 결
            d=p[:,:2]-s.c[:2];return np.c_[np.arctan2(d[:,1],d[:,0])*70,np.zeros(len(p)),np.hypot(*d.T)/55]
        q=(p-s.c)@s.ax
        if s.fan and s.spread<.8:
            o=s.tip.copy();o[0]-=s.sg*s.ext*.25;x=(q[:,0]-o[0])*s.sg;y=q[:,1]-o[1];return np.c_[np.arctan2(y,np.maximum(x,1e-3))*s.ext*.8,q[:,2]/7,np.hypot(x,y)/55]
        y=q[:,1]-np.interp(q[:,0],s.B,s.C[:,0]);z=q[:,2]-np.interp(q[:,0],s.B,s.C[:,1])
        if s.fan: return np.c_[y,z/7,q[:,0]/55]
        if s.flat: return np.c_[y/np.interp(q[:,0],s.B,s.hw)*s.mw*.5,z/7,q[:,0]/55]
        return np.c_[np.arctan2(z,y)*np.clip(s.wid*.45,5,26),np.zeros(len(q)),q[:,0]/55]
def surf(parts,fid,nfv,scale):
    """parts: Fibre 목록, fid: 면마다 근육 번호(-1은 뼈), nfv: 꼭짓점별 얇은 정도"""
    def go(pos,tri,bary,F,alb,ao):
        g=np.full(len(pos),.07);pid=fid[tri]
        for k,h in enumerate(parts):
            m=pid==k
            if not m.any(): continue
            c=h.coords(pos[m])/scale+[300,300,300];fib=.6*rb.noise(c,1.,11+k)+.4*rb.noise(c*[2.2,1,1],1.,31+k);big=rb.noise(pos[m]/scale+3000,14,5)
            mix=np.clip(.62-1.68*(fib-.5)+.30*(1-ao[m])-.35*(big-.5),0,1)[:,None]
            a=np.array([.43,.105,.075])*1.18*(1-mix)+np.array([.24,.040,.032])*1.25*mix
            t=(nfv[F[m]]*bary[m]).sum(1);t=np.clip(t+(fib-.5)*.5*(t>.04)*(t<.96),0,1)[:,None]
            alb[m]=a*(1-t)+np.array([.92,.80,.60])*(1-.22*(1-fib))[:,None]*t;g[m]=.12-.06*t[:,0]
        return alb,g
    return go
def outdir(o,root,d): return root/('01_뼈' if o['kind']=='bone' else '02_근육')/d/o['region']/o['name']
_mesh={}
NOTENDON={'rotatores_cervicis','rotatores_thoracis','rotatores_lumborum','interspinales_cervicis','interspinales_thoracis','interspinales_lumborum','anterior_cervical_intertransversarii','posterior_cervical_intertransversarii','medial_lumbar_intertransversarii','lateral_lumbar_intertransversarii','aryepiglotticus','lateral_cricoarytenoid','thyroarytenoid','vocalis','salpingopharyngeus','palatopharyngeus','external_intercostal','internal_intercostal','external_oblique','diaphragm','trapezius','obliquus_capitis_superior','transversus_thoracis','platysma','serratus_anterior','gluteus_maximus','adductor_magnus','coccygeus','occipitofrontalis','orbicularis_oculi','orbicularis_oris','zygomaticus_major','zygomaticus_minor','buccinator','corrugator_supercilii','procerus','nasalis','levator_labii_superioris_alaeque_nasi','levator_labii_superioris','levator_anguli_oris','risorius','depressor_anguli_oris','depressor_labii_inferioris','mentalis','internal_oblique','transversus_abdominis','latissimus_dorsi','multifidus','quadratus_lumborum','rectus_abdominis'}
EYE={'superior_rectus','inferior_rectus','lateral_rectus','medial_rectus','superior_oblique','inferior_oblique','levator_palpebrae_superioris'}
SHORT=dict({k:.12 for k in EYE|{'pectoralis_minor','longissimus_thoracis','psoas_major'}},extensor_carpi_ulnaris=.27,flexor_carpi_ulnaris=.3,lumbricals_foot=.15,dorsal_interossei_hand=.12)
SPLIT={'dorsal_interossei_foot','lumbricals_hand','dorsal_interossei_hand','palmar_interossei','plantar_interossei','lumbricals_foot'}  # 한 파일에 여러 힘살: 나눠서 결을 계산
MAIN={'iliococcygeus','pubococcygeus','puborectalis'}  # 원본에 떨어져 있는 작은 조각 제외
def comps(v,f):
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    u,ix=np.unique(np.round(v,4),axis=0,return_inverse=True);g=ix.ravel()[f];n,l=connected_components(coo_matrix((np.ones(len(g)*2),(np.r_[g[:,0],g[:,1]],np.r_[g[:,1],g[:,2]])),shape=(len(u),)*2),directed=False)
    fl=l[g[:,0]];o=[]
    for k in range(n):
        q=f[fl==k]
        if len(q): a,b=np.unique(q,return_inverse=True);o.append((v[a],b.reshape(-1,3)))
    return sorted(o,key=lambda c:-len(c[1]))
NOSCAP={'iliocostalis_cervicis','iliocostalis_thoracis','iliocostalis_lumborum','longissimus_cervicis','longissimus_thoracis','serratus_posterior_superior','external_intercostal','internal_intercostal','semispinalis_thoracis','multifidus','quadratus_lumborum'}
VERT=['c1_atlas','c2_axis']+[f'c{i}_vertebra' for i in range(3,8)]+[f't{i}_vertebra' for i in range(1,13)]+[f'l{i}_vertebra' for i in range(1,6)]
_c=' '.join(VERT[:7]);_o='frontal_bone sphenoid_bone maxilla zygomatic_bone ethmoid lacrimal_bone nasal_bone palatine_bone'
_ph='mandible hyoid_bone sphenoid_bone temporal_bone palatine_bone thyroid_cartilage cricoid_cartilage';_la='cricoid_cartilage arytenoid_cartilage'
CTX={**{k:(_ph,'posterior') for k in('superior_pharyngeal_constrictor','middle_pharyngeal_constrictor','inferior_pharyngeal_constrictor','stylopharyngeus','salpingopharyngeus','palatopharyngeus','levator_veli_palatini','tensor_veli_palatini')},'cricothyroid':('thyroid_cartilage cricoid_cartilage hyoid_bone','anterior'),**{k:('thyroid_cartilage '+_la,'posterior') for k in('posterior_cricoarytenoid','transverse_arytenoid','oblique_arytenoid')},**{k:(_la,'lateral') for k in('lateral_cricoarytenoid','aryepiglotticus','thyroarytenoid','vocalis')},
'mylohyoid':('mandible hyoid_bone','inferior'),'geniohyoid':('mandible hyoid_bone','inferior'),'genioglossus':('mandible hyoid_bone','posterior'),'hyoglossus':('mandible hyoid_bone','posterior'),'stylohyoid':('mandible hyoid_bone temporal_bone','lateral'),'thyrohyoid':('hyoid_bone','anterior'),
'longus_colli':(_c+' t1_vertebra t2_vertebra t3_vertebra','anterior'),'longus_capitis':(_c+' occipital_bone','anterior'),'rectus_capitis_anterior':('c1_atlas occipital_bone','anterior'),'rectus_capitis_lateralis':('c1_atlas occipital_bone','posterior'),
**{k:('c1_atlas c2_axis occipital_bone','posterior') for k in('rectus_capitis_posterior_major','rectus_capitis_posterior_minor','obliquus_capitis_superior')},**{k:(_o,'anterior') for k in EYE}}
def mesh(ob,x):
    if x not in _mesh: _mesh[x]=rb.load(ob/f'{x}.obj')
    return _mesh[x]
def work(a):
    o,ob,root,bones=a;t0=time.time();ob,root=Path(ob),Path(root);nm=o['name'].replace('/','-');log={'id':o['id']}
    try:
        P=[mesh(ob,p[0]) for p in o['parts']]
        if o.get('mirror'): P=[(v*[-1,1,1],f[:,::-1]) for v,f in P]
        if o['id'] in MAIN: P=[comps(v,f)[0] for v,f in P]
        d3=outdir(o,root,'3D');d3.mkdir(parents=True,exist_ok=True);g=d3/f"{nm}{o['suffix']}.glb"
        if not g.exists():
            rm=_imp('render_muscles');rm.glb([(v,f,(p[0],p[1],p[2])) for (v,f),p in zip(P,o['parts'])],g,o['name'],*([{"name":"bone","pbrMetallicRoughness":{"baseColorFactor":[.76,.63,.42,1],"metallicFactor":0,"roughnessFactor":.65}}] if o['kind']=='bone' else []))
        d2=outdir(o,root,'2D');d2.mkdir(parents=True,exist_ok=True);R=[refine(v,f) for v,f in ([c for v,f in P for c in comps(v,f) if len(c[1])>(300 if o['id']=='lumbricals_hand' else 40)] if o['id'] in SPLIT else P)]
        V=np.vstack([q[0] for q in R]);off=np.cumsum([0]+[len(q[0]) for q in R]);F=np.vstack([q[1]+off[i] for i,q in enumerate(R)]);sf=None;sc=1
        if o['kind']=='muscle':
            FB=[Fibre(v,f,i) for i,(v,f) in enumerate(R)]
            for h in FB: h.mode={'external_oblique':'down_front','external_intercostal':'down_front','internal_intercostal':'up_front','diaphragm':'dome','internal_oblique':'up_front','transversus_abdominis':'horiz','occipitofrontalis':'vert','orbicularis_oculi':'ring','orbicularis_oris':'ring'}.get(o['id']);h.hole=(V.min(0)+V.max(0))/2
            for h in FB:
                if o['id'] in NOTENDON: h.thin=h.thin*0
                elif o['id'] in SHORT: h.thin=h.thin*(1/(1+np.exp((np.minimum(h.pos,1-h.pos)-SHORT[o['id']])/.02)))
            fid=np.concatenate([np.full(len(q[1]),i) for i,q in enumerate(R)]);thin=np.concatenate([h.thin for h in FB]);sc=float(np.clip(np.ptp(V,axis=0).max()/170,.12,1.6));sf=surf(FB,fid,thin,sc)
        for w in o['views']:
            p=d2/f"{nm}{o['suffix']}_{w}.png"
            if not p.exists(): render(V,F,w,p,surface=sf)
        if o['kind']=='muscle' and not list(d2.glob('*_with-bones.png')) :
            t=cKDTree(V);use=[];regs=set()
            for b in bones:
                bv=mesh(ob,b['f'])[0]
                if (bv.min(0)>V.max(0)+6).any() or (bv.max(0)<V.min(0)-6).any(): continue
                if t.query(bv[::max(1,len(bv)//3000)],distance_upper_bound=6)[0].min()<6: use.append(b);regs.add(b['region'])
            vi=[VERT.index(b['id']) for b in use if b['id'] in VERT]
            if vi: use+=[b for b in bones if b['id'] in VERT[min(vi):max(vi)+1] and b not in use]
            full=[r for r in('01_머리뼈','05_손','07_발') if r in regs];use+=[b for b in bones if b['region'] in full and b not in use and (b['region']=='01_머리뼈' or not b['left'])]
            if o['region']!='01_머리와목' and o['suffix']: use=[b for b in use if not b['left'] or b['region']=='01_머리뼈']
            if o['id'] in CTX: use=[b for b in bones if b['id'] in CTX[o['id']][0].split()]
            if o['id'] in NOSCAP: use=[b for b in use if b['id'] not in('scapula','clavicle','humerus')]
            VV,FF,I=[V],[F],[fid];n=len(V)
            for b in use:
                v,f=mesh(ob,b['f']);v,f=refine(v,f,12000);VV.append(v);FF.append(f+n);I.append(np.full(len(f),-1));n+=len(v)
            VV,FF,I=np.vstack(VV),np.vstack(FF),np.concatenate(I);score={}
            for w in('anterior','posterior','lateral','medial','superior','inferior'):
                X,Y,z,k,W,H,_=cam(VV,w,360);T=raster(X,Y,z,FF,W,H)[1];vis=((T>=0)&(I[np.maximum(T,0)]>=0)).sum()
                T0=raster(X,Y,z,F,W,H)[1];score[w]=(vis/max((T0>=0).sum(),1),vis)
            side=[w for w in('anterior','posterior','lateral','medial') if w in score]
            want=CTX.get(o['id'],(0,o['best']))[1]
            best=want if score[want][0]>=(.2 if o['id'] in CTX else .35) else max(side,key=lambda w:score[w][0])
            if score[best][0]<(.2 if o['id'] in CTX else .3): best=max(score,key=lambda w:score[w][0])
            log.update(best=best,visible=round(score[best][0],2),bones=len(use))
            if score[best][0]>=.2 and use: render(VV,FF,best,d2/f"{nm}{o['suffix']}_{best}_with-bones.png",surface=surf(FB,I,np.concatenate([thin,np.zeros(len(VV)-len(V))]),sc))
        log['sec']=round(time.time()-t0,1)
    except Exception: log['error']=traceback.format_exc()[-700:]
    _mesh.clear() if len(_mesh)>260 else None
    return log
if __name__=='__main__':
    from multiprocessing import Pool
    os.environ['OMP_NUM_THREADS']=os.environ['OPENBLAS_NUM_THREADS']='1'
    ob,cat,root,n=sys.argv[1:5];O=json.load(open(cat,encoding='utf-8'));bones=[dict(f=p[0],id=o['id'],region=o['region'],left=False) for o in O if o['kind']=='bone' for p in o['parts']]+[dict(f=x,id=o['id'],region=o['region'],left=True) for o in O if o['kind']=='bone' for x in o.get('left',[])]
    ids=sys.argv[5].split(',') if len(sys.argv)>5 else None;J=[o for o in O if (ids is None and not o.get('done')) or (ids and o['id'] in ids)];t=time.time();bad=0
    with Pool(int(n)) as p,open(Path(root)/'_log.jsonl','a',encoding='utf-8') as lf:
        for i,r in enumerate(p.imap_unordered(work,[(o,ob,root,bones) for o in J],chunksize=1),1):
            lf.write(json.dumps(r,ensure_ascii=False)+'\n');lf.flush();bad+='error' in r
            if 'error' in r: print('ERROR',r['id'],r['error'],flush=True)
            if i%25==0 or i==len(J): print(i,'/',len(J),round(time.time()-t),'s errors',bad,flush=True)
