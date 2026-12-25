import json,numpy as np
from scipy.spatial import cKDTree
from reg import R,rigid
J=lambda f:json.load(open(f,encoding='utf-8'));REG=J('reg30.json');C3={o['id']:o for o in J('catalog30.json') if o['kind']=='bone'};C={o['id']:o for o in J('catalog.json') if o['kind']=='bone'}
B3={i:R(f"../bp3d30/obj/{o['parts'][0][0]}.obj") for i,o in C3.items()}
HEAD=['frontal_bone','parietal_bone','temporal_bone','occipital_bone','sphenoid_bone','maxilla','zygomatic_bone','nasal_bone']
def aff(ids):  # 머리뼈 전체를 한 번에 맞춤(크기 차이 포함)
    a=np.vstack([R(f'../isa_all/{f}.obj') for i in ids for f in [p[0] for p in C[i]['parts']]+C[i]['left']]);b=np.vstack([B3[i] for i in ids]);b=np.vstack([b,b*[-1,1,1]]);b=b[::max(1,len(b)//12000)]
    t=cKDTree(a);M=np.eye(3);d=np.array([0,8,-8.])
    for _ in range(80):
        e,k=t.query(b@M.T+d);s=e<np.percentile(e,90);X=np.c_[b[s],np.ones(s.sum())];Y=np.linalg.lstsq(X,a[k[s]],rcond=None)[0];M,d=Y[:3].T,Y[3]
    print('head',e.mean().round(2),M.round(3).tolist(),d.round(1));return M,d
T={i:(np.array(x['r']),np.array(x['d'])) for i,x in REG.items()}
h=aff(HEAD)
for i in C3:
    if C3[i]['region']=='01_머리뼈' and i not in('mandible','hyoid_bone'): T[i]=h
PT=[];ID=[];K=list(T)
for n,i in enumerate(K):
    v=B3[i][::max(1,len(B3[i])//1500)];q=np.vstack([v]+([v*[-1,1,1]] if C3[i]['suffix'] else []));PT.append(q);ID.append(np.c_[np.full(len(q),n),np.r_[np.zeros(len(v)),np.ones(len(q)-len(v))]])
PT=np.vstack(PT);ID=np.vstack(ID).astype(int);tr=cKDTree(PT)
def warp(v,k=160):
    d,j=tr.query(v,k=k);w=1/(d+6)**3;out=np.zeros_like(v);W=w.sum(1)
    for n in np.unique(ID[j].reshape(-1,2),axis=0):
        m=(ID[j]==n).all(2);ww=(w*m).sum(1);s=ww>0;r,t=T[K[n[0]]];q=v[s]*([-1,1,1] if n[1] else 1);q=q@r.T+t;q=q*([-1,1,1] if n[1] else 1);out[s]+=q*ww[s,None]
    return out/W[:,None]
def inside(P,v,f):  # +x 방향 광선이 표면을 지나는 횟수
    n=0;a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]
    for p in P:
        d=(b[:,1]-a[:,1])*(c[:,2]-a[:,2])-(c[:,1]-a[:,1])*(b[:,2]-a[:,2]);u=((p[1]-a[:,1])*(c[:,2]-a[:,2])-(c[:,1]-a[:,1])*(p[2]-a[:,2]))/np.where(d==0,1e-30,d);w=((b[:,1]-a[:,1])*(p[2]-a[:,2])-(p[1]-a[:,1])*(b[:,2]-a[:,2]))/np.where(d==0,1e-30,d)
        s=(u>=0)&(w>=0)&(u+w<=1);x=a[s,0]+u[s]*(b[s,0]-a[s,0])+w[s]*(c[s,0]-a[s,0]);n+=(x>p[0]).sum()%2
    return n/len(P)
if __name__=='__main__':
    import atlas as at
    O={o['id']:o for o in J('organs.json')};rng=np.random.default_rng(0)
    pa=np.vstack([R(f'../isa_all/{p[0]}.obj') for i in('pulmonary_arteries','bronchial_tree') for p in O[i]['parts']]);pa=pa[abs(pa[:,0]-pa[:,0].mean())>45];pa=pa[rng.choice(len(pa),300)]
    for l,g in(('이동 -10',lambda v:v+[0,-.16,-10.02]),('갈비뼈 기준 변형',warp),('가운데',lambda v:(v+[0,-.16,-10.02]+warp(v))/2)):
        t=sum(inside(pa,g(v),f) for v,f in(at.rb.load(p[0]) for p in O['lungs']['parts']));ribs=np.vstack([R(f"../isa_all/{f}.obj") for i in C if i.startswith('rib_') for f in [C[i]['parts'][0][0]]+C[i]['left']]);r=ribs[rng.choice(len(ribs),500)]
        q=sum(inside(r,g(v),f) for v,f in(at.rb.load(p[0]) for p in O['lungs']['parts']));print(l,'허파 혈관·기관지 포함',round(t,3),'갈비뼈 침범',round(q,3))
    # 근육: 변형 뒤 뼈와의 간격 비교
    ab=cKDTree(np.vstack([R(f"../isa_all/{f}.obj") for o in C.values() for f in [p[0] for p in o['parts']]+o['left']]))
    for o in J('catalog30.json'):
        if o['kind']=='muscle':
            v=R(f"../bp3d30/obj/{o['parts'][0][0]}.obj");v=v[::max(1,len(v)//4000)];a=tr.query(v)[0];b=ab.query(warp(v))[0];s=warp(v)-v;print(o['id'],'뼈까지 5%% %.1f→%.1f, 중앙 %.1f→%.1f'%(*np.percentile(a,5,keepdims=1),*np.percentile(b,5,keepdims=1),np.median(a),np.median(b)),'이동',s.min(0).round(),s.max(0).round())
