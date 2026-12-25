# 장기·혈관·뇌·감각기관·연골·신경 제작 도구. 사용법:
#   python organs.py <OBJ폴더> <catalog.json> <organs.json> <출력 루트> <작업 수> [id,id...]
# 부분마다 종류(색)를 지정한 organs.json을 읽어 GLB와 투명 PNG를 만든다. 이미 있는 파일은 건너뛴다.
import sys,json,time,struct,traceback,os,re,numpy as np
from pathlib import Path
import importlib.util
def _imp(n):
    s=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
at=_imp('atlas');rb=at.rb
from scipy.spatial import cKDTree
# 종류: (밝은 색, 어두운 색, 윤기)
C={'brain':([.72,.50,.44],[.45,.24,.21],.08),'white':([.84,.77,.64],[.60,.50,.38],.08),'fluid':([.62,.74,.80],[.38,.52,.62],.22),'nerve':([.88,.74,.34],[.62,.46,.16],.10),'nerveb':([1.,.66,.03],[.72,.40,.02],.12),
'heart':([.52,.13,.09],[.28,.05,.04],.14),'artery':([.62,.07,.05],[.36,.03,.03],.14),'vein':([.14,.20,.45],[.07,.09,.24],.14),'tendon':([.86,.78,.64],[.62,.52,.38],.10),
'lung':([.72,.42,.38],[.48,.24,.23],.08),'cartilage':([.78,.82,.80],[.52,.60,.62],.14),'tongue':([.66,.26,.23],[.42,.13,.12],.10),'gut':([.76,.42,.33],[.50,.22,.17],.14),
'liver':([.36,.10,.06],[.21,.05,.03],.16),'bile':([.24,.36,.12],[.12,.20,.06],.18),'pancreas':([.82,.60,.36],[.58,.36,.18],.10),'spleen':([.36,.07,.09],[.20,.03,.05],.14),
'kidney':([.45,.13,.09],[.26,.06,.04],.16),'gland':([.78,.55,.36],[.54,.32,.18],.10),'eye':([.90,.88,.84],[.70,.58,.52],.25),'iris':([.28,.16,.07],[.10,.05,.02],.20),'ligament':([.93,.92,.88],[.64,.62,.58],.12),'tooth':([.90,.86,.74],[.70,.60,.42],.22),'ligamentb':([.40,.68,.86],[.16,.40,.60],.14),'skin':([.80,.60,.48],[.60,.40,.31],.08),'muscle':([.507,.124,.089],[.30,.05,.04],.10),'gum':([.74,.32,.30],[.50,.17,.17],.16)}
def surf(kinds,fid,scale):
    def go(pos,tri,bary,F,alb,ao):
        g=np.full(len(pos),.07);pid=fid[tri]
        for i,k in enumerate(kinds):
            m=pid==i
            if not m.any(): continue
            a,b,gl=C[k];n=.6*rb.noise(pos[m]/scale+3000,7,3)+.4*rb.noise(pos[m]/scale+3000,1.6,4)
            t=np.clip(.12+.55*(n-.5)+.45*(1-ao[m]),0,1)[:,None];alb[m]=np.array(a)*(1-t)+np.array(b)*t;g[m]=gl
        return alb,g
    return go
def glb(parts,path,name):
    b=b'';bv=[];ac=[];me=[];nd=[];ks=sorted({p[2] for p in parts});R=lambda a:np.c_[a[:,0],a[:,2],-a[:,1]]
    for v,f,kd,fj,lab in parts:
        k=len(ac);p=(R(v)/1000).astype('<f4');n=R(rb.normals(v,f)).astype('<f4');i=f.astype('<u4').ravel()
        for a,t in((p,34962),(n,34962),(i,34963)): bv.append({"buffer":0,"byteOffset":len(b),"byteLength":a.nbytes,"target":t});b+=a.tobytes()
        ac+=[{"bufferView":k,"componentType":5126,"count":len(p),"type":"VEC3","min":p.min(0).tolist(),"max":p.max(0).tolist()},{"bufferView":k+1,"componentType":5126,"count":len(n),"type":"VEC3"},{"bufferView":k+2,"componentType":5125,"count":len(i),"type":"SCALAR"}]
        me.append({"primitives":[{"attributes":{"POSITION":k,"NORMAL":k+1},"indices":k+2,"material":ks.index(kd)}]});nd.append({"mesh":len(me)-1,"name":lab,"extras":{"source_file":fj}})
    nd.append({"name":name,"children":list(range(len(me)))})
    mt=[{"name":k,"doubleSided":True,"pbrMetallicRoughness":{"baseColorFactor":[*C[k][0],1],"metallicFactor":0,"roughnessFactor":.5}} for k in ks]
    j={"asset":{"version":"2.0","copyright":rb.ATTR},"scene":0,"scenes":[{"nodes":[len(me)]}],"nodes":nd,"meshes":me,"materials":mt,"buffers":[{"byteLength":len(b)}],"bufferViews":bv,"accessors":ac}
    s=json.dumps(j,ensure_ascii=False).encode();s+=b' '*(-len(s)%4)
    path.write_bytes(struct.pack('<III',0x46546C67,2,28+len(s)+len(b))+struct.pack('<II',len(s),0x4E4F534A)+s+struct.pack('<II',len(b),0x004E4942)+b)
def load(p):
    v,f=rb.load(p)
    if len(f)>400:  # 원본에 섞인 아주 작은 조각 제거
        c=[x for x in at.comps(v,f) if len(x[1])>=20]
        if c: n=np.cumsum([0]+[len(x[0]) for x in c]);v,f=np.vstack([x[0] for x in c]),np.vstack([x[1]+n[i] for i,x in enumerate(c)])
    u,i=np.unique(f,return_inverse=True);return v[u],i.reshape(-1,3)  # 면에 안 쓰인 점 제거
def outdir(o,root,d):
    r=o['region'];return root/r/d/o['name'] if '/' not in r else root/r.split('/')[0]/d/r.split('/')[1]/o['name']
def work(a):
    o,ob,root,bones=a;t0=time.time();log={'id':o['id']}
    try:
        ob,root=Path(ob),Path(root);nm=o['name'];mp=lambda x:Path(x) if '/' in x else ob/f'{x}.obj'
        P=[(*load(mp(p[0])),p[1],Path(p[0]).stem,p[2]) for p in o['parts']];d3,d2=outdir(o,root,'3D'),outdir(o,root,'2D');d3.mkdir(parents=True,exist_ok=True);d2.mkdir(parents=True,exist_ok=True)
        g=d3/f"{nm}{o['suffix']}.glb"
        if not g.exists(): glb(P,g,nm)
        R=[at.refine(v,f,max(1500,40000//len(P))) for v,f,*_ in P];V=np.vstack([r[0] for r in R]);off=np.cumsum([0]+[len(r[0]) for r in R]);F=np.vstack([r[1]+off[i] for i,r in enumerate(R)])
        fid=np.concatenate([np.full(len(r[1]),i) for i,r in enumerate(R)]);K=[p[2] for p in P];sc=float(np.clip(np.ptp(V,axis=0).max()/170,.12,1.6));S=surf(K,fid,sc)
        for w in o['views']:
            p=d2/f"{nm}{o['suffix']}_{w}.png"
            if not p.exists(): at.render(V,F,w,p,surface=S)
        if o.get('ctx') and not list(d2.glob('*_with-bones.png')):
            t=cKDTree(V);use=[]
            for b in bones:
                if o.get('bones') is not None:
                    if b['id'] in o['bones'] and (not b['left'] or 'right' not in o['suffix']): use.append(b)
                    continue
                if b['left'] and o['suffix']: continue
                bv=rb.load(ob/f"{b['f']}.obj")[0]
                if (bv.min(0)>V.max(0)+o['ctx']).any() or (bv.max(0)<V.min(0)-o['ctx']).any(): continue
                if t.query(bv[::max(1,len(bv)//2000)],distance_upper_bound=o['ctx'])[0].min()<o['ctx']: use.append(b)
            rg={b['region'] for b in use}
            if o.get('bones') is None: use+=[b for b in bones if b not in use and b['region'] in rg&{'05_손','07_발'} and not b['left']]
            thick=1.1 if o['kind']=='nerve' or o['id']=='spinal_cord_and_cauda_equina' else 0  # 뼈와 함께 그릴 때만 신경을 굵고 진하게
            VV,FF,I=[V+rb.normals(V,F)*thick],[F],[fid];n=len(V);K=['nerveb' if k=='nerve' and thick else 'ligamentb' if o.get('drawn') and k in('ligament','cartilage') else k for k in K];cr=o.get('crop')
            for b in use:
                v,f=at.refine(*rb.load(ob/f"{b['f']}.obj"),30000 if cr else 12000)
                if cr:  # 관절 둘레만 남김
                    q=v[f].mean(1);f=f[((q>V.min(0)-cr)&(q<V.max(0)+cr)).all(1)]
                    if not len(f): continue
                    u,j=np.unique(f,return_inverse=True);v,f=v[u],j.reshape(-1,3)
                VV.append(v);FF.append(f+n);I.append(np.full(len(f),-1));n+=len(v)
            VV,FF,I=np.vstack(VV),np.vstack(FF),np.concatenate(I);sco={}
            for w in('anterior','posterior','lateral','medial'):
                X,Y,z,k,W,H,_=at.cam(VV,w,360);T=at.raster(X,Y,z,FF,W,H)[1];T0=at.raster(X,Y,z,F,W,H)[1];sco[w]=((T>=0)&(I[np.maximum(T,0)]>=0)).sum()/max((T0>=0).sum(),1)
            w=o['views'][0]
            if sco.get(w,0)<.5: w=max(sco,key=sco.get)
            log.update(best=w,visible=round(sco[w],2),bones=len(use))
            if use: at.render(VV,FF,w,d2/f"{nm}{o['suffix']}_{w}_with-bones.png",surface=surf(K,I,sc))
        log['sec']=round(time.time()-t0,1)
    except Exception: log['error']=traceback.format_exc()[-700:]
    return log
if __name__=='__main__':
    from multiprocessing import Pool
    os.environ['OMP_NUM_THREADS']=os.environ['OPENBLAS_NUM_THREADS']='1'
    ob,cat,org,root,n=sys.argv[1:6];O=json.load(open(cat,encoding='utf-8'));bones=[dict(f=x,id=o['id'],region=o['region'],left=L) for o in O if o['kind']=='bone' for L,xs in((False,[p[0] for p in o['parts']]),(True,o.get('left',[]))) for x in xs]
    J=[o for o in json.load(open(org,encoding='utf-8')) if o['parts'] and (len(sys.argv)<7 or o['id'] in sys.argv[6].split(','))];t=time.time();Path(root).mkdir(parents=True,exist_ok=True)
    with Pool(int(n)) as p,open(Path(root)/'_log.jsonl','a',encoding='utf-8') as lf:
        for i,r in enumerate(p.imap_unordered(work,[(o,ob,root,bones) for o in J],chunksize=1),1):
            lf.write(json.dumps(r,ensure_ascii=False)+'\n');lf.flush()
            if 'error' in r: print('ERROR',r['id'],r['error'],flush=True)
            if i%20==0 or i==len(J): print(i,'/',len(J),round(time.time()-t),'s',flush=True)
