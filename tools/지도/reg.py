import json,numpy as np,sys
from concurrent.futures import ProcessPoolExecutor as X
from scipy.spatial import cKDTree
J=lambda f:json.load(open(f,encoding='utf-8'))
def R(p): return np.array([l.split()[1:4] for l in open(p) if l.startswith('v ')],float)
A={o['id']:o for o in J('catalog.json') if o['kind']=='bone'};B={o['id']:o for o in J('catalog30.json') if o['kind']=='bone'}
def rigid(P,Q):
    a,b=P.mean(0),Q.mean(0);U,s,V=np.linalg.svd((P-a).T@(Q-b));D=np.diag([1,1,np.sign(np.linalg.det(V.T@U.T))]);r=V.T@D@U.T;return r,b-r@a
def one(i):
    a=np.vstack([R(f'../isa_all/{p[0]}.obj') for p in A[i]['parts']]);b=np.vstack([R(f'../bp3d30/obj/{p[0]}.obj') for p in B[i]['parts']])
    sym=None
    if A[i]['left']:
        L=np.vstack([R(f'../isa_all/{p}.obj') for p in A[i]['left']]);m=L*[-1,1,1];sym=(cKDTree(m).query(a)[0].mean(),m.mean(0)-a.mean(0))
    b=b[::max(1,len(b)//3000)];t=cKDTree(a);r=np.eye(3);d=a.mean(0)-b.mean(0)
    for _ in range(60):
        q=b@r.T+d;e,k=t.query(q);r,d=rigid(b,a[k])
    e=t.query(b@r.T+d)[0];c=b.mean(0)
    return i,len(a),len(np.vstack([b])),e.mean(),e.max(),(r@c+d-c),np.degrees(np.arccos(min(1,(np.trace(r)-1)/2))),sym,r.tolist(),d.tolist()
if __name__=='__main__':
    ids=[i for i in A if i in B]
    out={}
    with X(12) as p:
        for i,na,nb,e,mx,sh,ang,sym,r,d in p.map(one,ids):
            out[i]=dict(r=r,d=d);print(f'{i:34s} icp {e:.2f}/{mx:.1f} shift',sh.round(1),f'ang {ang:.1f}','sym' if sym else '',*( (round(sym[0],2),sym[1].round(1)) if sym else ()))
    json.dump(out,open('reg30.json','w'))
