# 사용법: python render_bones.py <OBJ폴더> <01_뼈 폴더> <scapula|humerus|clavicle> [방향,방향...]
# 방향을 빼면 GLB를 만들고, 넣으면 투명 PNG를 만든다. 필요 패키지: numpy pillow scipy
import sys,json,struct,numpy as np
from pathlib import Path
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
B={'scapula':('FJ3384','FMA13395','Scapula_어깨뼈(견갑골)',0),
   'humerus':('FJ3368','FMA23130','Humerus_위팔뼈(상완골)',2),
   'clavicle':('FJ3362','FMA13322','Clavicle_빗장뼈(쇄골)',2)}
VIEW={'anterior':([1,0,0],[0,0,1]),'posterior':([-1,0,0],[0,0,1]),'lateral':([0,-1,0],[0,0,1]),
      'medial':([0,1,0],[0,0,1]),'superior':([1,0,0],[0,1,0]),'inferior':([-1,0,0],[0,1,0])}
ATTR='BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International'
def load(p):
    v=[];f=[]
    for l in open(p,encoding='utf-8',errors='replace'):
        t=l.split()
        if not t: continue
        if t[0]=='v': v.append([float(x) for x in t[1:4]])
        elif t[0]=='f':
            i=[int(x.split('/')[0])-1 for x in t[1:]]
            f+= [[i[0],i[k],i[k+1]] for k in range(1,len(i)-1)]
    v=np.array(v);f=np.array(f)
    u,inv=np.unique(np.round(v,4),axis=0,return_inverse=True); f=inv.reshape(-1)[f]
    f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]
    a,b,c=u[f[:,0]],u[f[:,1]],u[f[:,2]]
    if np.einsum('ij,ij->i',a-u.mean(0),np.cross(b-u.mean(0),c-u.mean(0))).sum()<0: f=f[:,::-1]
    return u,f
def loop(v,f):  # one Loop subdivision step (rendering only)
    n=len(v);e=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1)
    opp=np.concatenate([f[:,2],f[:,0],f[:,1]])
    ue,inv,cnt=np.unique(e,axis=0,return_inverse=True,return_counts=True);inv=inv.reshape(-1)
    o=np.zeros((len(ue),3));np.add.at(o,inv,v[opp])
    s=v[ue[:,0]]+v[ue[:,1]]
    m=np.where((cnt==2)[:,None],s*3/8+o/8,s/2)
    nb=np.zeros((n,3));k=np.zeros(n)
    np.add.at(nb,ue[:,0],v[ue[:,1]]);np.add.at(nb,ue[:,1],v[ue[:,0]]);np.add.at(k,ue.ravel(),1)
    bd=np.zeros(n,bool);bd[ue[cnt!=2].ravel()]=True
    kk=np.maximum(k,1);be=(5/8-(3/8+np.cos(2*np.pi/kk)/4)**2)/kk
    w=v*(1-kk*be)[:,None]+nb*be[:,None];w[bd]=v[bd]
    q=n+inv.reshape(3,-1).T
    return np.vstack([w,m]),np.vstack([np.c_[f[:,0],q[:,0],q[:,2]],np.c_[f[:,1],q[:,1],q[:,0]],np.c_[f[:,2],q[:,2],q[:,1]],q])
def normals(v,f):
    g=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);n=np.zeros_like(v)
    for i in range(3): np.add.at(n,f[:,i],g)
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
def noise(p,scale,seed):
    from scipy.ndimage import map_coordinates
    g=np.random.default_rng(seed).random((32,32,32));q=np.asarray(p)/scale;i=np.floor(q);t=q-i
    return map_coordinates(g,(np.mod(i,32)+t*t*(3-2*t)).T,order=1,mode='grid-wrap')
def glb(v,f,path,name,fma,fid):
    n=normals(v,f);R=lambda a:np.c_[a[:,0],a[:,2],-a[:,1]]
    p=(R(v)/1000).astype('<f4');n=R(n).astype('<f4');i=f.astype('<u4').ravel()
    b=p.tobytes()+n.tobytes()+i.tobytes()
    j={"asset":{"version":"2.0","copyright":ATTR},"scene":0,"scenes":[{"nodes":[0]}],
     "nodes":[{"mesh":0,"name":name,"extras":{"fma_id":fma,"source_file":fid,"side":"right"}}],
     "meshes":[{"primitives":[{"attributes":{"POSITION":0,"NORMAL":1},"indices":2,"material":0}]}],
     "materials":[{"name":"bone","pbrMetallicRoughness":{"baseColorFactor":[.76,.63,.42,1],"metallicFactor":0,"roughnessFactor":.65}}],
     "buffers":[{"byteLength":len(b)}],
     "bufferViews":[{"buffer":0,"byteOffset":0,"byteLength":p.nbytes,"target":34962},{"buffer":0,"byteOffset":p.nbytes,"byteLength":n.nbytes,"target":34962},{"buffer":0,"byteOffset":2*p.nbytes,"byteLength":i.nbytes,"target":34963}],
     "accessors":[{"bufferView":0,"componentType":5126,"count":len(p),"type":"VEC3","min":p.min(0).tolist(),"max":p.max(0).tolist()},{"bufferView":1,"componentType":5126,"count":len(n),"type":"VEC3"},{"bufferView":2,"componentType":5125,"count":len(i),"type":"SCALAR"}]}
    s=json.dumps(j,ensure_ascii=False).encode();s+=b' '*(-len(s)%4)
    path.write_bytes(struct.pack('<III',0x46546C67,2,28+len(s)+len(b))+struct.pack('<II',len(s),0x4E4F534A)+s+struct.pack('<II',len(b),0x004E4942)+b)
def render(v,f,view,path,size=2048,ss=2,surface=None):
    r,u=map(np.array,VIEW[view]);r=r.astype(float);u=u.astype(float);w=np.cross(r,u)
    N=normals(v,f);c=(v.min(0)+v.max(0))/2;P=v-c
    x,y,z=P@r,P@u,P@w;ext=max(np.ptp(x),np.ptp(y));S=size*ss;k=S*.9/ext
    X=(x-(x.max()+x.min())/2)*k+S/2;Y=S/2-(y-(y.max()+y.min())/2)*k
    Zb=np.full((S,S),-1e9);T=np.full((S,S),-1,int);U=np.zeros((S,S));V=np.zeros((S,S))
    for t,(a,b,d) in enumerate(f):
        x0,x1=int(max(min(X[a],X[b],X[d]),0)),int(min(max(X[a],X[b],X[d])+2,S));y0,y1=int(max(min(Y[a],Y[b],Y[d]),0)),int(min(max(Y[a],Y[b],Y[d])+2,S))
        D=(Y[b]-Y[d])*(X[a]-X[d])+(X[d]-X[b])*(Y[a]-Y[d])
        if abs(D)<1e-9: continue
        gx=np.arange(x0,x1)+.5;gy=(np.arange(y0,y1)+.5)[:,None]
        l=((Y[b]-Y[d])*(gx-X[d])+(X[d]-X[b])*(gy-Y[d]))/D;m=((Y[d]-Y[a])*(gx-X[d])+(X[a]-X[d])*(gy-Y[d]))/D;q=1-l-m
        zz=l*z[a]+m*z[b]+q*z[d];s=(slice(y0,y1),slice(x0,x1))
        o=(l>=-1e-6)&(m>=-1e-6)&(q>=-1e-6)&(zz>Zb[s])
        Zb[s][o]=zz[o];T[s][o]=t;U[s][o]=l[o];V[s][o]=m[o]
    M=T>=0;F=f[T[M]];l,m=U[M][:,None],V[M][:,None];q=1-l-m
    n=N[F[:,0]]*l+N[F[:,1]]*m+N[F[:,2]]*q;n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
    pos=v[F[:,0]]*l+v[F[:,1]]*m+v[F[:,2]]*q
    nv=np.c_[n@r,n@u,n@w];nv[nv[:,2]<0]*=-1
    ao=np.ones(M.sum());mf=M.astype(float)
    for mm in(1.5,5,14):
        sg=mm*k;st=max(1,int(sg/6));Ms=mf[::st,::st];Zs=np.where(M,Zb,0)[::st,::st]
        g=gaussian_filter(Zs,sg/st)/np.maximum(gaussian_filter(Ms,sg/st),1e-3)
        if st>1:
            from scipy.ndimage import zoom
            yy,xx=np.nonzero(M);from_=np.stack([yy/st,xx/st])
            from scipy.ndimage import map_coordinates
            gg=map_coordinates(g,from_,order=1,mode='nearest')
        else: gg=g[M]
        ao*=np.exp(-.55*np.clip((gg-Zb[M])/mm,0,2.2))
    nl=lambda d:np.clip(nv@(np.array(d)/np.linalg.norm(d)),0,1)
    key=nl([-.55,.65,.75]);fill=nl([.8,.1,.6]);rim=nl([.2,-.7,.35])
    a1=noise(pos,9,1);a2=noise(pos,2.2,2);a3=noise(pos,.7,3)
    base=np.array([.80,.69,.50]);dark=np.array([.60,.45,.27])
    mix=np.clip(.22*(a1-.5)*2+.12*(a2-.5)*2+.30*(1-ao)+.10,0,1)[:,None]
    alb=(base*(1-mix)+dark*mix)*(1+.07*(a3-.5))[:,None]
    gloss=.07
    if surface is not None: alb,gloss=surface(pos,T[M],alb,ao)
    L=(.30*ao)[:,None]*np.array([.95,.97,1.05])+(.95*key*(.35+.65*ao))[:,None]*np.array([1.04,1,.94])+(.26*fill*ao)[:,None]*np.array([.92,.97,1.08])+(.08*rim)[:,None]
    h=np.array([-.55,.65,.75]);h=h/np.linalg.norm(h)+[0,0,1];h/=np.linalg.norm(h)
    col=alb*L+(gloss*np.clip(nv@h,0,1)**24*ao)[:,None]
    col=np.clip(col,0,None);col=col*(1+col/2.2)/(1+col)*1.12;col=np.clip(col,0,1)**(1/2.2)
    I=np.zeros((S,S,4));I[M,:3]=col;I[M,3]=1
    I=I.reshape(size,ss,size,ss,4).mean((1,3));A=I[...,3:];I[...,:3]=np.where(A>0,I[...,:3]/np.maximum(A,1e-6),0)
    from PIL.PngImagePlugin import PngInfo
    pi=PngInfo();pi.add_itxt('Copyright',ATTR+' (rendered/adapted)')
    Image.fromarray((I*255+.5).astype('uint8'),'RGBA').save(path,pnginfo=pi,optimize=False)
if __name__=='__main__':
    OBJ=Path(sys.argv[1]);OUT=Path(sys.argv[2]);key=sys.argv[3]
    fid,fma,name,sub=B[key];v,f=load(OBJ/f'{fid}.obj')
    if len(sys.argv)==4:
        d=OUT/'3D'/name;d.mkdir(parents=True,exist_ok=True)
        glb(v,f,d/f'{name}_right.glb',name,fma,fid);(d/f'{name}_right_원본.obj').write_bytes((OBJ/f'{fid}.obj').read_bytes())
        print(name,'verts',len(v),'faces',len(f))
    else:
        for _ in range(sub): v,f=loop(v,f)
        d=OUT/'2D'/name;d.mkdir(parents=True,exist_ok=True)
        for w in sys.argv[4].split(','): render(v,f,w,d/f'{name}_right_{w}.png');print(name,w)
