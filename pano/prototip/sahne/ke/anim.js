// anim.js — hareketli sahneler: kamera duyarlı çizim (terzi.js'teki aynı adların yerine geçer), SVG dişli yolu, akıcı kamera.
const KM=()=>new DOMMatrix([KAM.s,0,0,KAM.s,W/2-KAM.x*KAM.s,H/2-KAM.y*KAM.s]);
function dny(yol){ if(typeof yol==='string') yol=new Path2D(yol); const p=new Path2D(); p.addPath(yol,KM()); return p; }
function cizP(neon,yol,boya,k=1,kal=1,dash=null,cek=null){
  if(k<=0.001) return; neon.dolu=true; yol=dny(yol); const ds=dash?dash.map(v=>v*KAM.s):[];
  neon.kaynak.forEach((c,i)=>{ const x=c.getContext('2d'); const [sg,a]=neon.isik[i]; x.lineCap='round'; x.lineJoin='round'; x.lineWidth=2*sg*KAM.s*kal; x.strokeStyle=boya(x,Math.min(1,a*k),0,i); x.setLineDash(ds); x.stroke(yol); });
  const x=neon.cek.getContext('2d'); x.lineCap='round'; x.lineJoin='round'; x.lineWidth=(cek??neon.cekirdek)*KAM.s; x.strokeStyle=boya(x,0.92*Math.min(1,k),neon.beyaz,-1); x.setLineDash(ds); x.stroke(yol);
}
function koyuP(ctx,yol,a=0.55){ if(a<=0.001) return; ctx.save(); ctx.fillStyle=`rgba(6,6,7,${a})`; ctx.fill(dny(yol)); ctx.restore(); }
function dolguP(ctx,yol,y0,y1,renk,a=1,ust=0.16,orta=0.10,alt=0.07){ if(a<=0.001) return;
  const v=ctx.createLinearGradient(0,P(0,y0)[1],0,P(0,y1)[1]);
  v.addColorStop(0,rgba(renk,ust*a)); v.addColorStop(0.22,rgba(renk,ust*a)); v.addColorStop(0.55,rgba(renk,orta*a)); v.addColorStop(1,rgba(renk,alt*a));
  ctx.save(); ctx.fillStyle=v; ctx.fill(dny(yol)); ctx.restore(); }
// dişli ve daire, SVG yolu olarak (Neon.cizD ile çizilerek belirir)
function disliD(cx,cy,rp,n,h,rot=0){ const r=rp+h/2, ri=rp-h/2, d=2*Math.PI/n, q=(rr,aa)=>`${(cx+rr*Math.cos(aa)).toFixed(2)} ${(cy+rr*Math.sin(aa)).toFixed(2)}`; let s='';
  for(let i=0;i<n;i++){ const a=rot+i*d; s+=(i?' L ':'M ')+q(ri,a-d*0.30)+' L '+q(r,a-d*0.17)+' L '+q(r,a+d*0.17)+' L '+q(ri,a+d*0.30)+` A ${ri.toFixed(2)} ${ri.toFixed(2)} 0 0 1 `+q(ri,a+d-d*0.30); }
  return s+' Z'; }
const daireD=(cx,cy,r)=>`M ${cx+r} ${cy} A ${r} ${r} 0 1 1 ${cx-r} ${cy} A ${r} ${r} 0 1 1 ${cx+r} ${cy} Z`;
// kamera: anahtarlardan geçen, durup kalkmayan eğri
function kamEgri(K){ const ts=K.map(k=>k.t), fx=monoton(ts,K.map(k=>k.x)), fy=monoton(ts,K.map(k=>k.y)), fs=monoton(ts,K.map(k=>k.s)); return (t)=>({x:fx(t),y:fy(t),s:fs(t)}); }
const atesW=(x,y)=>konik(...P(x,y),SICAK), sedefW=(x,y)=>konik(...P(x,y),SERIN);
function yaziG(ctx,satirlar,x,y,g,ops={}){ if(g<=0.001) return; const fs=ops.fs||40, ar=ops.ara||fs*1.12; satirlar.forEach((s,i)=>yazi(ctx,s,x,y+i*ar,g,ops)); }
