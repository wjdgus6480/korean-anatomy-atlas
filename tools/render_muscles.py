# 사용법: python render_muscles.py <근육 OBJ폴더> <뼈 OBJ폴더> <02_근육 폴더> <근육 id> [방향,방향...]
# 방향을 빼면 GLB를 만든다. 방향 뒤에 +를 붙이면(예: posterior+) 뼈와 함께 그린다.
import sys,json,struct,importlib.util,numpy as np
from pathlib import Path
_s=importlib.util.spec_from_file_location('rb',Path(__file__).with_name('render_bones.py'));rb=importlib.util.module_from_spec(_s);_s.loader.exec_module(rb)
M={'supraspinatus':('Supraspinatus_가시위근(극상근)',[('FJ1506','FMA32544','right supraspinatus')]),
'infraspinatus':('Infraspinatus_가시아래근(극하근)',[('FJ1500','FMA32547','right infraspinatus')]),
'subscapularis':('Subscapularis_어깨밑근(견갑하근)',[('FJ1504','FMA13414','right subscapularis')]),
'teres_minor':('Teres minor_작은원근(소원근)',[('FJ1508','FMA32553','right teres minor')]),
'deltoid':('Deltoid_어깨세모근(삼각근)',[('FJ1468','FMA34680','clavicular part'),('FJ1467','FMA34682','acromial part'),('FJ1513','FMA34684','spinal part')]),
'biceps_brachii':('Biceps brachii_위팔두갈래근(상완이두근)',[('FJ1512','FMA37684','short head'),('FJ1478','FMA37686','long head')])}
CTX=['FJ3384','FJ3368','FJ3362']
MUSCLE={"name":"muscle","doubleSided":True,"pbrMetallicRoughness":{"baseColorFactor":[.40,.075,.055,1],"metallicFactor":0,"roughnessFactor":.5}}
def glb(parts,path,name,material=MUSCLE):
    b=b'';bv=[];ac=[];me=[];nd=[]
    R=lambda a:np.c_[a[:,0],a[:,2],-a[:,1]]
    for v,f,(fj,fma,lab) in parts:
        k=len(ac);p=(R(v)/1000).astype('<f4');n=R(rb.normals(v,f)).astype('<f4');i=f.astype('<u4').ravel()
        for a,t in((p,34962),(n,34962),(i,34963)): bv.append({"buffer":0,"byteOffset":len(b),"byteLength":a.nbytes,"target":t});b+=a.tobytes()
        ac+=[{"bufferView":k,"componentType":5126,"count":len(p),"type":"VEC3","min":p.min(0).tolist(),"max":p.max(0).tolist()},{"bufferView":k+1,"componentType":5126,"count":len(n),"type":"VEC3"},{"bufferView":k+2,"componentType":5125,"count":len(i),"type":"SCALAR"}]
        me.append({"primitives":[{"attributes":{"POSITION":k,"NORMAL":k+1},"indices":k+2,"material":0}]});nd.append({"mesh":len(me)-1,"name":lab,"extras":{"fma_id":fma,"source_file":fj}})
    nd.append({"name":name,"children":list(range(len(me)))})
    j={"asset":{"version":"2.0","copyright":rb.ATTR},"scene":0,"scenes":[{"nodes":[len(me)]}],"nodes":nd,"meshes":me,
     "materials":[material],"buffers":[{"byteLength":len(b)}],"bufferViews":bv,"accessors":ac}
    s=json.dumps(j,ensure_ascii=False).encode();s+=b' '*(-len(s)%4)
    path.write_bytes(struct.pack('<III',0x46546C67,2,28+len(s)+len(b))+struct.pack('<II',len(s),0x4E4F534A)+s+struct.pack('<II',len(b),0x004E4942)+b)
def main():
    mo,bo,out=map(Path,sys.argv[1:4]);key=sys.argv[4];name,src=M[key]
    parts=[(*rb.load(mo/f'{s[0]}.obj'),s) for s in src]
    if len(sys.argv)==5:
        d=out/'3D'/name;d.mkdir(parents=True,exist_ok=True);glb(parts,d/f'{name}_right.glb',name)
        for _,_,s in parts:
            suf='' if len(src)==1 else '_'+s[2].replace(' ','-')
            (d/f'{name}_right{suf}_원본.obj').write_bytes((mo/f'{s[0]}.obj').read_bytes())
        print(name,'parts',len(parts),'faces',sum(len(p[1]) for p in parts));return
    hum=rb.load(bo/'FJ3368.obj')[0];V=[];F=[];I=[];info=[];o=0
    allv=np.vstack([p[0] for p in parts])
    for v,f,s in parts:
        # 정지부(힘줄) 위치: 위팔뼈에 붙는 쪽 끝. 두갈래근은 아래쪽 끝.
        if key=='biceps_brachii': tip=allv[np.argsort(allv[:,2])[:12]].mean(0)
        elif key=='deltoid': tip=allv[np.argsort(allv[:,2])[:25]].mean(0)
        else: tip=v[np.argsort(v[:,0])[:12]].mean(0)
        c=v-v.mean(0);ax=np.linalg.eigh(c.T@c)[1][:,::-1]
        info.append((tip,ax,v.mean(0),np.linalg.norm(v-tip,axis=1).max()))
        for _ in range(2): v,f=rb.loop(v,f)
        V.append(v);F.append(f+o);I.append(np.full(len(f),len(info)-1));o+=len(v)
    def surface_for(ids):
        def surface(pos,tri,bone,ao):
            alb=bone.copy();g=np.full(len(pos),.07);pid=ids[tri]
            for k,(tip,ax,cen,ext) in enumerate(info):
                m=pid==k
                if not m.any(): continue
                q=pos[m];d=q-tip;r=np.linalg.norm(d,axis=1)
                if key=='biceps_brachii': loc=(q-cen)@ax;u=np.c_[loc[:,0]/60,loc[:,1]/1.0,loc[:,2]/1.0]+100
                elif key=='deltoid':  # 정지부에서 위로 퍼지는 자오선 방향 결
                    A=allv[allv[:,2]>np.quantile(allv[:,2],.5)].mean(0)-tip;A/=np.linalg.norm(A)
                    e1=np.cross(A,[0,1.,0]);e1/=np.linalg.norm(e1);e2=np.cross(A,e1);dv=(0,0)
                    u=np.c_[np.arctan2(d@e2-dv[1],d@e1-dv[0])*45,np.zeros(len(d)),r/55]+200
                elif key in('supraspinatus','teres_minor'):  # 방추형: 근육 중심선을 따라가는 결
                    lv=(allv-cen)@ax;lq=(q-cen)@ax;B=np.linspace(lv[:,0].min(),lv[:,0].max(),9)
                    C=np.array([[np.ptp(lv[abs(lv[:,0]-b)<np.ptp(lv[:,0])/7][:,j])/2+lv[abs(lv[:,0]-b)<np.ptp(lv[:,0])/7][:,j].min() for j in(1,2)] for b in B])
                    y=lq[:,1]-np.interp(lq[:,0],B,C[:,0]);z=lq[:,2]-np.interp(lq[:,0],B,C[:,1])
                    u=np.c_[np.arctan2(z,y)*16,np.zeros(len(q)),lq[:,0]/45]+200
                else:  # 섬유가 힘줄 쪽으로 모이도록, 근육의 넓은 면 위에서 방사형 결
                    sg=np.sign((cen-tip)@ax[:,0]) or 1;x=(d@ax[:,0])*sg+ext*.25;y=d@ax[:,1];z=d@ax[:,2]
                    u=np.c_[np.arctan2(y,np.maximum(x,1))*ext*.8,z/7,r/55]+200
                fib=.6*rb.noise(u,1.0,11+k)+.4*rb.noise(u*[2.2,1,1] if key!='biceps_brachii' else u*[1,2.2,2.2],1.0,31+k);big=rb.noise(q+500,14,5)
                red=np.array([.43,.105,.075]);deep=np.array([.24,.040,.032]);ten=np.array([.92,.80,.60])
                mix=np.clip(.62-1.05*(fib-.5)*1.6+.30*(1-ao[m])-.35*(big-.5),0,1)[:,None]
                a=red*1.18*(1-mix)+deep*1.25*mix
                L=np.clip((ext*.13)*(1+.9*(fib-.5)*2),6,30)
                t=1/(1+np.exp((r-L)/(ext*.03)))
                if key=='biceps_brachii':  # 위쪽 긴 힘줄
                    h=(q[:,2]-allv[:,2].min())/np.ptp(allv[:,2]);t=np.maximum(t,1/(1+np.exp(-(h-.75-.03*(fib-.5))/.012)))
                a=a*(1-t[:,None])+ten*(1-.22*(1-fib))[:,None]*t[:,None]
                alb[m]=a;g[m]=.12-.06*t
            return alb,g
        return surface
    d=out/'2D'/name;d.mkdir(parents=True,exist_ok=True)
    for w in sys.argv[5].split(','):
        VV,FF,II=list(V),list(F),list(I);n=o
        if w.endswith('+'):
            for b in CTX+(['radius','ulna'] if key=='biceps_brachii' else []):
                v,f=rb.load(bo/f'{b}.obj')
                if len(f)<9000: v,f=rb.loop(v,f)
                VV.append(v);FF.append(f+n);II.append(np.full(len(f),-1));n+=len(v)
        nm=f'{name}_right_{w.rstrip("+")}'+('_with-bones' if w.endswith('+') else '')
        rb.render(np.vstack(VV),np.vstack(FF),w.rstrip('+'),d/f'{nm}.png',surface=surface_for(np.concatenate(II)));print(nm)
if __name__=='__main__': main()
