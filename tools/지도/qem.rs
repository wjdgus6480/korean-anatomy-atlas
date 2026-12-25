// 삼각형 줄이기(quadric error). v: xyz f64, f: u32*3. 허용 오차 tol(mm) 안에서만 모서리를 합친다.
use std::collections::BinaryHeap;use std::cmp::Ordering;
type Q=[f64;10];
#[derive(PartialEq)] struct E{c:f64,a:u32,b:u32,va:u32,vb:u32,p:[f64;3]}
impl Eq for E{} impl PartialOrd for E{fn partial_cmp(&self,o:&Self)->Option<Ordering>{Some(self.cmp(o))}} impl Ord for E{fn cmp(&self,o:&Self)->Ordering{o.c.partial_cmp(&self.c).unwrap_or(Ordering::Equal)}}
fn sub(a:[f64;3],b:[f64;3])->[f64;3]{[a[0]-b[0],a[1]-b[1],a[2]-b[2]]} fn cr(a:[f64;3],b:[f64;3])->[f64;3]{[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]} fn dot(a:[f64;3],b:[f64;3])->f64{a[0]*b[0]+a[1]*b[1]+a[2]*b[2]}
fn pl(n:[f64;3],p:[f64;3],w:f64)->Q{let d=-dot(n,p);let(a,b,c)=(n[0],n[1],n[2]);[a*a*w,a*b*w,a*c*w,a*d*w,b*b*w,b*c*w,b*d*w,c*c*w,c*d*w,d*d*w]}
fn ev(q:&Q,p:[f64;3])->f64{let(x,y,z)=(p[0],p[1],p[2]);q[0]*x*x+2.*q[1]*x*y+2.*q[2]*x*z+2.*q[3]*x+q[4]*y*y+2.*q[5]*y*z+2.*q[6]*y+q[7]*z*z+2.*q[8]*z+q[9]}
fn best(q:&Q,a:[f64;3],b:[f64;3])->(f64,[f64;3]){let m=[(a[0]+b[0])/2.,(a[1]+b[1])/2.,(a[2]+b[2])/2.];
 let det=q[0]*(q[4]*q[7]-q[5]*q[5])-q[1]*(q[1]*q[7]-q[5]*q[2])+q[2]*(q[1]*q[5]-q[4]*q[2]);let mut c=vec![a,b,m];
 if det.abs()>1e-4{let r=[-q[3],-q[6],-q[8]];let dx=r[0]*(q[4]*q[7]-q[5]*q[5])-q[1]*(r[1]*q[7]-q[5]*r[2])+q[2]*(r[1]*q[5]-q[4]*r[2]);let dy=q[0]*(r[1]*q[7]-q[5]*r[2])-r[0]*(q[1]*q[7]-q[5]*q[2])+q[2]*(q[1]*r[2]-r[1]*q[2]);let dz=q[0]*(q[4]*r[2]-r[1]*q[5])-q[1]*(q[1]*r[2]-r[1]*q[2])+r[0]*(q[1]*q[5]-q[4]*q[2]);let p=[dx/det,dy/det,dz/det];let l=dot(sub(a,b),sub(a,b));if dot(sub(p,m),sub(p,m))<l*2.{c.push(p)}}
 let l=dot(sub(a,b),sub(a,b));let mut o=(1e300,m);for p in c{let e=ev(q,p).max(0.)+l*1e-6;if e<o.0{o=(e,p)}}o}
#[no_mangle] pub unsafe extern "C" fn simplify(v:*mut f64,nv:usize,f:*mut u32,nf:usize,tol:f64,minf:usize)->usize{
 let vs=std::slice::from_raw_parts_mut(v,nv*3);let fs=std::slice::from_raw_parts_mut(f,nf*3);
 let mut p:Vec<[f64;3]>=(0..nv).map(|i|[vs[3*i],vs[3*i+1],vs[3*i+2]]).collect();let mut t:Vec<[u32;3]>=(0..nf).map(|i|[fs[3*i],fs[3*i+1],fs[3*i+2]]).collect();
 let mut al=vec![true;nf];let mut inc:Vec<Vec<u32>>=vec![vec![];nv];let mut q=vec![[0f64;10];nv];let mut n=nf;let mut ed=std::collections::HashMap::<(u32,u32),(u32,u32)>::new();
 for(i,x) in t.iter().enumerate(){if x[0]==x[1]||x[1]==x[2]||x[0]==x[2]{al[i]=false;n-=1;continue}
  let g=cr(sub(p[x[1] as usize],p[x[0] as usize]),sub(p[x[2] as usize],p[x[0] as usize]));let l=dot(g,g).sqrt();
  for k in 0..3{inc[x[k] as usize].push(i as u32);let(a,b)=(x[k],x[(k+1)%3]);let e=ed.entry((a.min(b),a.max(b))).or_insert((0,i as u32));e.0+=1}
  if l>1e-12{let u=[g[0]/l,g[1]/l,g[2]/l];let k=pl(u,p[x[0] as usize],1.);for j in 0..3{for m in 0..10{q[x[j] as usize][m]+=k[m]}}}}
 for(&(a,b),&(c,i)) in &ed{if c==1{let x=t[i as usize];let g=cr(sub(p[x[1] as usize],p[x[0] as usize]),sub(p[x[2] as usize],p[x[0] as usize]));let d=sub(p[b as usize],p[a as usize]);let h=cr(d,g);let l=dot(h,h).sqrt();if l>1e-12{let k=pl([h[0]/l,h[1]/l,h[2]/l],p[a as usize],4.);for m in 0..10{q[a as usize][m]+=k[m];q[b as usize][m]+=k[m]}}}}
 let mut ver=vec![0u32;nv];let mut dead=vec![false;nv];let mut h=BinaryHeap::new();
 let mk=|a:u32,b:u32,q:&Vec<Q>,p:&Vec<[f64;3]>,ver:&Vec<u32>|{let mut s=q[a as usize];for m in 0..10{s[m]+=q[b as usize][m]}let(c,o)=best(&s,p[a as usize],p[b as usize]);E{c,a,b,va:ver[a as usize],vb:ver[b as usize],p:o}};
 let mut ks:Vec<_>=ed.keys().cloned().collect();ks.sort();for(a,b) in ks{h.push(mk(a,b,&q,&p,&ver))}
 let lim=tol*tol;
 while let Some(e)=h.pop(){if e.c>lim||n<=minf{break}let(a,b)=(e.a as usize,e.b as usize);if dead[a]||dead[b]||ver[a]!=e.va||ver[b]!=e.vb{continue}
  let mut ok=true;let mut na=vec![];let mut nb=vec![];
  for &(s,o) in &[(a,b),(b,a)]{for &i in &inc[s]{let i=i as usize;if !al[i]{continue}let x=t[i];for &k in &x{if k as usize!=s{if s==a{na.push(k)}else{nb.push(k)}}}if x.contains(&(o as u32)){continue}
    let c=[p[x[0] as usize],p[x[1] as usize],p[x[2] as usize]];let mut d=c;for k in 0..3{if x[k] as usize==s{d[k]=e.p}}let g=cr(sub(c[1],c[0]),sub(c[2],c[0]));let k=cr(sub(d[1],d[0]),sub(d[2],d[0]));let(lg,lk)=(dot(g,g).sqrt(),dot(k,k).sqrt());
    if lg>1e-10&&dot(g,k)<0.25*lg*lk||lk<1e-10{ok=false;break}}if !ok{break}}
  if !ok{continue}
  na.sort();na.dedup();nb.sort();nb.dedup();if na.iter().filter(|x|nb.binary_search(x).is_ok()).count()>2{continue}
  p[a]=e.p;let qb=q[b];for m in 0..10{q[a][m]+=qb[m]}dead[b]=true;ver[a]+=1;let ib=std::mem::take(&mut inc[b]);
  for i in ib{let j=i as usize;if !al[j]{continue}if t[j].contains(&(a as u32)){al[j]=false;n-=1}else{for k in 0..3{if t[j][k] as usize==b{t[j][k]=a as u32}}inc[a].push(i)}}
  let al2=&al;inc[a].retain(|&i|al2[i as usize]);let mut nn:Vec<u32>=inc[a].iter().flat_map(|&i|t[i as usize]).filter(|&k|k as usize!=a).collect();nn.sort();nn.dedup();for k in nn{h.push(mk(a as u32,k,&q,&p,&ver))}}
 let mut m=0;for i in 0..nf{if al[i]{for k in 0..3{fs[3*m+k]=t[i][k]}m+=1}}for i in 0..nv{for k in 0..3{vs[3*i+k]=p[i][k]}}m}
