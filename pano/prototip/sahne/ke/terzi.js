// terzi.js — Kendini Eğit videosunun nesneleri: toplu iğne, iplik, dikiş, düğme, makara, fermuar.
// Renk ve ışık Ajan'daki neon dilden gelir (neon/neon.js: Ateş, Sedef, beyaz neon, uzun gölgeli Inter ExtraBold);
// nesneler ve sahneler bu videoya özgüdür. Sayfa: neon/neon.js, sonra terzi.js, sonra sahne.
const cv=document.getElementById('c'), ctx=cv.getContext('2d');
const ISIK_MINI=[[8,0.05],[5,0.5],[2.4,0.45],[1.2,0.25]];
// boyalar: Ateş = sen / kendi yolu, Sedef = yapay zekâ, kırmızı = sorun, gri = sönük (dayatılan, bekleyen)
const ATES=tek(R.turuncu), SEDEF=tek(R.nane), BEYAZ=tek(R.beyaz), GRI=tek(R.gri), KIRMIZI=tek(R.kirmizi), ALTIN=tek(R.altin);
const atesK=(cx,cy)=>konik(cx,cy,SICAK), sedefK=(cx,cy)=>konik(cx,cy,SERIN);
const ATES_YAZI=['#FFF3B0','#FBD24F'], ATES_ISIK=[255,170,60];

// zemin: Ajan'daki neon sahnelerin zemini (siyah ekran kitinin 'Gradient Background B&W' karesi)
function zeminYukle(src){ return new Promise((ok,hata)=>{ const im=new Image(); im.onload=()=>ok(im); im.onerror=hata; im.src=src; }); }
async function hazirla(zemin='zemin0.png'){ const [im]=await Promise.all([zeminYukle(zemin),fontHazir()]); ctx.drawImage(im,0,0,W,H); }

// Path2D ile neon çizgi (kesik çizgi = dikiş)
function cizP(neon,yol,boya,k=1,kal=1,dash=null,cek=null){
  if(k<=0.001) return; neon.dolu=true; if(typeof yol==='string') yol=new Path2D(yol);
  neon.kaynak.forEach((c,i)=>{ const x=c.getContext('2d'); const [sg,a]=neon.isik[i];
    x.lineCap='round'; x.lineJoin='round'; x.lineWidth=2*sg*KAM.s*kal; x.strokeStyle=boya(x,Math.min(1,a*k),0,i); x.setLineDash(dash||[]); x.stroke(yol); });
  const x=neon.cek.getContext('2d'); x.lineCap='round'; x.lineJoin='round'; x.lineWidth=(cek??neon.cekirdek)*KAM.s;
  x.strokeStyle=boya(x,0.92*Math.min(1,k),neon.beyaz,-1); x.setLineDash(dash||[]); x.stroke(yol);
}
// dolu şekil (fermuar dişi, sürgü gövdesi): ışık katmanlarına dolgu, çekirdeğe açık dolgu
function dolP(neon,yol,boya,k=1){
  if(k<=0.001) return; neon.dolu=true; if(typeof yol==='string') yol=new Path2D(yol);
  neon.kaynak.forEach((c,i)=>{ const x=c.getContext('2d'); const [sg,a]=neon.isik[i]; x.fillStyle=boya(x,Math.min(1,a*k*1.3),0,i); x.lineJoin='round'; x.lineWidth=sg*0.9; x.strokeStyle=x.fillStyle; x.fill(yol); x.stroke(yol); });
  const x=neon.cek.getContext('2d'); x.fillStyle=boya(x,0.95*Math.min(1,k),0.35,-1); x.fill(yol);
}
// toplu iğne: (x,y) kumaşa girdiği uç; gövde 'egim' derece sağa yatık, baş üstte. dolu: başın içindeki sıcak nokta rengi
function igneN(neon,x,y,boya,k=1,o=1,dolu=null,egim=18){
  const r=7*o, h=38*o, a=egim*Math.PI/180, hx=x+h*Math.sin(a), hy=y-h*Math.cos(a), p=new Path2D();
  p.moveTo(x,y); p.lineTo(hx-r*Math.sin(a),hy+r*Math.cos(a)); p.moveTo(hx+r,hy); p.arc(hx,hy,r,0,2*Math.PI);
  cizP(neon,p,boya,k);
  if(dolu) neon.nokta(hx,hy,r*0.45,dolu,k);
  return [hx,hy];
}
// köşeleri yuvarlak, döndürülmüş kutu
function kutuP(cx,cy,w,h,r,aci=0){
  const a=aci*Math.PI/180, c=Math.cos(a), s=Math.sin(a), q=(dx,dy)=>[cx+dx*c-dy*s, cy+dx*s+dy*c], p=new Path2D();
  const K=[q(-w/2,-h/2),q(w/2,-h/2),q(w/2,h/2),q(-w/2,h/2)], m=q(0,-h/2);
  p.moveTo(m[0],m[1]); p.arcTo(K[1][0],K[1][1],K[2][0],K[2][1],r); p.arcTo(K[2][0],K[2][1],K[3][0],K[3][1],r);
  p.arcTo(K[3][0],K[3][1],K[0][0],K[0][1],r); p.arcTo(K[0][0],K[0][1],K[1][0],K[1][1],r); p.closePath(); return p;
}
// buzlu dolgu (Path2D): üstte açık, altta koyu
function dolguP(ctx,yol,y0,y1,renk,a=1,ust=0.16,orta=0.10,alt=0.07){
  const v=ctx.createLinearGradient(0,y0,0,y1);
  v.addColorStop(0,rgba(renk,ust*a)); v.addColorStop(0.22,rgba(renk,ust*a)); v.addColorStop(0.55,rgba(renk,orta*a)); v.addColorStop(1,rgba(renk,alt*a));
  ctx.save(); ctx.fillStyle=v; ctx.fill(yol); ctx.restore();
}
// koyu düz dolgu (ışığın arkasını kapatmak için)
function koyuP(ctx,yol,a=0.55){ ctx.save(); ctx.fillStyle=`rgba(6,6,7,${a})`; ctx.fill(yol); ctx.restore(); }
// çok satırlı yazı
function yaziS(ctx,satirlar,x,y,ops={}){ const fs=ops.fs||40, ara=ops.ara||fs*1.12; satirlar.forEach((s,i)=>yazi(ctx,s,x,y+i*ara,1,ops)); }
function etiketS(ctx,satirlar,x,y,renk,ops={}){ const fs=ops.fs||28, ara=ops.ara||fs*1.45; satirlar.forEach((s,i)=>etiketK(ctx,s,x,y+i*ara,1,renk,ops)); }
// makara (yandan, ekseni yatay): iki flanş, arada sarılı iplik. w: flanşlar arası, hF: flanş boyu, hI: sarılı ipliğin en kalın yeri.
// İplik flanşa yakın yerde flanşı aşmaz, ortada şişer (fazla sarılmış makara). Dolgular hemen ctx'e, ışıklar verilen
// katmanlara çizilir (NG: gövde, NI: sarım, NW: flanş); bas/bitir çağıranda.
function makaraN(ctx,NG,NI,NW,cx,cy,w,hF,hI,boya,k=1,o={}){
  const fw=18, xa=cx-w/2+fw/2, xb=cx+w/2-fw/2, he=Math.min(hI,hF-26), N=48;
  const yy=(t)=>(he+(hI-he)*Math.pow(4*t*(1-t),o.us??0.34))/2, g=new Path2D();
  for(let i=0;i<=N;i++){ const t=i/N, x=xa+(xb-xa)*t; i?g.lineTo(x,cy-yy(t)):g.moveTo(x,cy-yy(t)); }
  for(let i=N;i>=0;i--){ const t=i/N; g.lineTo(xa+(xb-xa)*t,cy+yy(t)); }
  g.closePath();
  koyuP(ctx,g,0.72); dolguP(ctx,g,cy-hI/2,cy+hI/2,o.dolgu||[255,255,255],1,0.16,0.09,0.05);
  const n=Math.max(3,Math.round((xb-xa)/(o.adim||12))), sar=new Path2D(), eg=o.egim??5;
  for(let i=1;i<n;i++){ const t=i/n, x=xa+(xb-xa)*t, h=yy(t)-3; sar.moveTo(x-eg,cy-h); sar.quadraticCurveTo(x+(t-0.5)*(o.bombe??0),cy,x+eg,cy+h); }
  cizP(NI,sar,boya,k*(o.sarimK??0.6));
  cizP(NG,g,boya,k);
  for(const x of [cx-w/2,cx+w/2]){ const f=kutuP(x,cy,fw,hF,7); koyuP(ctx,f,0.85); dolguP(ctx,f,cy-hF/2,cy+hF/2,[255,255,255],1,0.18,0.10,0.06); cizP(NW,f,BEYAZ,o.flansK??0.8); }
}
