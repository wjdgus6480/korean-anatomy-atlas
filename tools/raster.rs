// atlas.py용 z-buffer. 빌드: rustc -O --crate-type cdylib raster.rs
#[no_mangle]
pub unsafe extern "C" fn raster(x:*const f64,y:*const f64,z:*const f64,f:*const i32,nf:i32,w:i32,h:i32,zb:*mut f32,t:*mut i32,u:*mut f32,v:*mut f32){
  for i in 0..nf as usize{
    let (a,b,d)=(*f.add(3*i) as usize,*f.add(3*i+1) as usize,*f.add(3*i+2) as usize);
    let (xa,xb,xd,ya,yb,yd)=(*x.add(a),*x.add(b),*x.add(d),*y.add(a),*y.add(b),*y.add(d));
    let (za,zb0,zd)=(*z.add(a),*z.add(b),*z.add(d));
    let det=(yb-yd)*(xa-xd)+(xd-xb)*(ya-yd); if det.abs()<1e-9{continue;}
    let x0=(xa.min(xb).min(xd).floor() as i32).max(0); let x1=(xa.max(xb).max(xd).ceil() as i32+1).min(w);
    let y0=(ya.min(yb).min(yd).floor() as i32).max(0); let y1=(ya.max(yb).max(yd).ceil() as i32+1).min(h);
    let (lx,ly,mx,my)=((yb-yd)/det,(xd-xb)/det,(yd-ya)/det,(xa-xd)/det);
    for py in y0..y1{ let gy=py as f64+0.5-yd; for px in x0..x1{ let gx=px as f64+0.5-xd;
      let l=lx*gx+ly*gy; let m=mx*gx+my*gy; let q=1.0-l-m;
      if l< -1e-6||m< -1e-6||q< -1e-6{continue;}
      let zz=(l*za+m*zb0+q*zd) as f32; let k=py as usize*w as usize+px as usize;
      if zz>*zb.add(k){*zb.add(k)=zz;*t.add(k)=i as i32;*u.add(k)=l as f32;*v.add(k)=m as f32;} } } } }
