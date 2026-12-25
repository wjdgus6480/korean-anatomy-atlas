import json,sys,os,ctypes,time,zlib,base64,collections,numpy as np
from pathlib import Path
os.environ['OMP_NUM_THREADS']=os.environ['OPENBLAS_NUM_THREADS']='1'
W=Path(__file__).resolve().parent.parent;os.chdir(W);sys.path[:0]=[str(W),str(W/'map')]
import atlas as at,organs as og
J=lambda f:json.load(open(f,encoding='utf-8'))
dll=ctypes.CDLL(str(W/'map/qem.dll'));dll.simplify.restype=ctypes.c_size_t;dll.simplify.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_size_t,ctypes.c_double,ctypes.c_size_t]
def weld(v,f):
    u,ix=np.unique(np.round(v,3),axis=0,return_inverse=True);f=ix.ravel()[f];f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])];return u,f
def simp(v,f,tol,minf=24):
    v,f=weld(v,f);a=np.ascontiguousarray(v,np.float64).copy();b=np.ascontiguousarray(f,np.uint32).copy()
    m=dll.simplify(a.ctypes.data,len(a),b.ctypes.data,len(b),tol,minf);f=b[:m].astype(int);_,first=np.unique(f,return_index=True);o=f.ravel()[np.sort(first)];r=np.zeros(len(a),int);r[o]=np.arange(len(o));return a[o],r[f]
MODE={'external_oblique':'down_front','external_intercostal':'down_front','internal_intercostal':'up_front','diaphragm':'dome','internal_oblique':'up_front','transversus_abdominis':'horiz','occipitofrontalis':'vert','orbicularis_oculi':'ring','orbicularis_oris':'ring'}
def fib(h,p,sc):  # 근섬유 결 좌표: 원통은 원 위의 점으로 바꿔 이음매를 없앰
    c=h.coords(p)
    if h.mode=='dome': a=c[:,0]/70;c=np.c_[np.cos(a)*70,np.sin(a)*70,c[:,2]]
    elif h.mode is None and not h.fan and not h.flat: R=np.clip(h.wid*.45,5,26);a=c[:,0]/R;c=np.c_[np.cos(a)*R,np.sin(a)*R,c[:,2]]
    return c/sc
TOL={'bone':.42,'muscle':.5,'nerve':.22,'artery':.3,'vein':.32,'brain':.5}
def group(g):
    from scipy.spatial import cKDTree
    k=g['kind'];parts=[]
    if any('bp3d30' in p for p in g['files']): import warp
    H=J('map/heart.json')
    for p in g['files']:
        v,f=(at.rb.load if k in('bone','muscle') else og.load)(p)
        if g['items'][0] in at.MAIN: v,f=at.comps(v,f)[0]
        if 'bp3d30' in p:
            t=v@np.array(H['r']).T+H['d'];v=t if 'heart' in g['items'] else (t+warp.warp(v))/2 if 'lungs' in g['items'] else warp.warp(v)
        parts.append((v,f))
    if k=='muscle' and g['items'][0] in at.SPLIT: parts=[c for v,f in parts for c in at.comps(v,f) if len(c[1])>(300 if g['items'][0]=='lumbricals_hand' else 40)]
    out=[];n0=sum(len(f) for _,f in parts);A=np.vstack([v for v,_ in parts]);sc=float(np.clip(np.ptp(A,axis=0).max()/170,.12,1.6))
    for i,(v,f) in enumerate(parts):
        e=np.ptp(v,axis=0);ext=e.max();tol=min(TOL.get(k,.45),max(.035,ext*(.0035 if k=='nerve' else .006)))
        # 큰 구조일수록 오차를 조금 더 허용, 가는 관은 굵기에 맞춤
        if k in('artery','vein','nerve'): vol=abs(np.einsum('ij,ij->i',v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum()/6);ar=np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1).sum()/2;tol=min(tol,max(.04,2*vol/ar*.17))
        a,b=simp(v,f,tol*QF);x=None
        if k=='muscle':
            h=at.Fibre(v,f,i);h.mode=MODE.get(g['items'][0]);h.hole=(A.min(0)+A.max(0))/2;th=h.thin*0 if g['items'][0] in at.NOTENDON else h.thin
            if g['items'][0] in at.SHORT: th=th*(1/(1+np.exp((np.minimum(h.pos,1-h.pos)-at.SHORT[g['items'][0]])/.02)))
            d,j=cKDTree(v).query(a,k=4);w=1/(d+.05);t=(th[j]*w).sum(1)/w.sum(1);x=np.c_[fib(h,a,sc),t]
        out.append((a,b,x))
    return n0,out
QF=1.35
def zz(a): return np.where(a>=0,a*2,-a*2-1)
def planes(u): u=u.astype(np.uint16);return (u&255).astype(np.uint8).tobytes()+(u>>8).astype(np.uint8).tobytes()
def enc(ch,mus):
    a=np.vstack([c[0] for c in ch]);n=np.cumsum([0]+[len(c[0]) for c in ch]);f=np.vstack([c[1]+n[i] for i,c in enumerate(ch)]);lo=a.min(0);s=max(np.ptp(a,axis=0).max(),1e-6)/16383
    q=np.round((a-lo)/s).astype(int);b=b''
    for c in range(3): b+=planes(zz(np.diff(q[:,c],prepend=0)))
    I=f.ravel();hi=np.maximum.accumulate(np.r_[-1,I[:-1]])+1;b+=planes(hi-I)
    if mus:
        x=np.vstack([c[2] for c in ch])
        for c in range(3): b+=planes(zz(np.diff(np.clip(np.round(x[:,c]*32),-16000,16000).astype(int),prepend=0)))
        b+=np.round(np.clip(x[:,3],0,1)*255).astype(np.uint8).tobytes()
    return dict(v=len(a),f=len(f),o=[round(float(t),3) for t in lo],s=float(f'{s:.6g}'),b=[*map(lambda t:round(float(t),1),a.min(0)),*map(lambda t:round(float(t),1),a.max(0))]),b
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    t0=time.time();G=J('map/groups.json');order=sorted(range(len(G)),key=lambda i:-sum(os.path.getsize(p) for p in G[i]['files']));res={}
    with ProcessPoolExecutor(12) as ex:
        for i,r in zip(order,ex.map(group,[G[i] for i in order],chunksize=1)): res[i]=r
    raw=b'';M=[];st=collections.Counter();ot=collections.Counter()
    for i,g in enumerate(G):
        n0,ps=res[i];ot[g['kind']]+=n0;ch=[];c=0
        def flush():
            global raw
            m,b=enc(ch,g['kind']=='muscle');raw+=b;st[g['kind']]+=m['f'];M.append(dict(m,g=i))
        for p in ps:
            if c+len(p[0])>65000 and ch: flush();ch=[];c=0
            assert len(p[0])<=65000,g;ch.append(p);c+=len(p[0])
        flush()
    z=zlib.compress(raw,9);open('map/data.z','wb').write(z);json.dump(M,open('map/meshes.json','w'))
    print('삼각형',sum(ot.values()),'→',sum(st.values()),dict(st));print('압축',round(len(z)/1e6,2),'MB, base64',round(len(z)*4/3e6,2),'MB',round(time.time()-t0),'초')
