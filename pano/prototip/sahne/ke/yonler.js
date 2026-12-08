// yonler.js — tasarım yönü denemeleri (B doğrudan, C mekanizma, D yalın) için ortak şekiller. Renk ve ışık neon/neon.js.
const daireP=(cx,cy,r)=>{ const p=new Path2D(); p.arc(cx,cy,r,0,2*Math.PI); return p; };
// dişli: bölüm dairesi rp, n diş, diş boyu h, rot: bir dişin baktığı açı
function disliP(cx,cy,rp,n,h,rot=0){ const r=rp+h/2, ri=rp-h/2, d=2*Math.PI/n, p=new Path2D(), q=(rr,aa)=>[cx+rr*Math.cos(aa),cy+rr*Math.sin(aa)];
  for(let i=0;i<n;i++){ const a=rot+i*d, A=q(ri,a-d*0.30), B=q(r,a-d*0.17), C=q(r,a+d*0.17), D=q(ri,a+d*0.30);
    i?p.lineTo(...A):p.moveTo(...A); p.lineTo(...B); p.lineTo(...C); p.lineTo(...D); p.arc(cx,cy,ri,a+d*0.30,a+d-d*0.30); }
  p.closePath(); return p; }
// noktalardan geçen yumuşak yol (Catmull-Rom)
function yumusakD(P){ let d=`M ${P[0][0]} ${P[0][1]}`;
  for(let i=0;i<P.length-1;i++){ const a=P[Math.max(0,i-1)], b=P[i], c=P[i+1], e=P[Math.min(P.length-1,i+2)];
    d+=` C ${b[0]+(c[0]-a[0])/6} ${b[1]+(c[1]-a[1])/6}, ${c[0]-(e[0]-b[0])/6} ${c[1]-(e[1]-b[1])/6}, ${c[0]} ${c[1]}`; }
  return d; }
const yayP=(cx,cy,r,a0,a1)=>{ const p=new Path2D(); p.arc(cx,cy,r,a0,a1); return p; };
