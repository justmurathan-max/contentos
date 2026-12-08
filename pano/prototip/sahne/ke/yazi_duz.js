// yazi_duz.js — bu videonun yazı kuralı (Murathan, 21 Kasım 2026: «şu yazılardaki gradient ai slop duruyor bide fontlar»):
// yazıda gradyan yok, düz renk; yazı tipi role göre ayardan gelir. Işıma ve sağ alta uzun gölge aynı.
// neon.js'teki yazi ve etiketK'nin yerine geçer (neon.js Ajan'ın dosyası, ona dokunulmaz); sayfada anim.js'ten sonra yüklenir.
// Roller: sayi   büyük sayı (%99, %3; 100 px ve üstü)
//         dev    tek büyük kelime (100 px ve üstü)
//         baslik sahnenin başlığı ya da vurucu cümlesi (sahnede rol:'baslik' ile işaretlenir)
//         vurgu  büyük harfli ad ve etiket, 44–99 px
//         kucuk  büyük harfli küçük etiket, 44 px altı
//         etiket harf aralıklı renkli etiket (etiketK)
//         satir  büyük harfli cümle (dört kelime ve üstü)
//         cumle  küçük harfli cümle ve not
// Ayar: {rol: {aile, agirlik, olcek, harf, cap, dy, kern}}; verilmeyen rol Inter ExtraBold kalır.
// Aileler sayfadaki @font-face adları: IEB (Inter), ANY (Anybody 150/900), ANE (Anybody 125/900), ARC (Archivo 125/850),
//          MON (Mona Sans Expanded Black), BEB (Bebas Neue).
// Hangi ayar: sahnenin ayar dosyasındaki "yazi"; yoksa videonun seçilmiş düzeni (yazi_ayar.js, window.YAZI_VARSAYILAN); o da yoksa Inter.
// "yazi": {} Inter'i zorlar; "yazi": "eski" eski (gradyanlı) çizimi kullanır (yalnız önce ve sonra karşılaştırması için).
const _yaziEski=yazi, _etiketKEski=etiketK;
let YAZI=null; const _ROL0={aile:'IEB',agirlik:800,olcek:1,harf:0,cap:0.727,dy:0,kern:'none'};
window.yaziAyar=async(a)=>{ YAZI=(a===undefined||a===null)?(window.YAZI_VARSAYILAN||null):a; if(!YAZI||YAZI==='eski') return;
  const s=new Set(); for(const k in YAZI) s.add(`${YAZI[k].agirlik||800} 40px ${YAZI[k].aile||'IEB'}`);
  for(const f of s) await document.fonts.load(f,'ÇĞİÖŞÜÂ ABC çğıöşü 0123456789 %·'); };
function rolBul(metin,ops){ if(ops.rol) return ops.rol; const fs=ops.fs||83;
  if(fs>=100) return /^[%\d]/.test(metin)?'sayi':'dev';
  if(metin!==metin.toLocaleUpperCase('tr')) return 'cumle';
  if(metin.trim().split(/\s+/).length>=4) return 'satir';
  return fs>=44?'vurgu':'kucuk'; }
// etkin rol ayarı ve yazı tipi dizgisi (ekran pikseliyle; kamera ölçeği içinde)
function _yaziKur(metin,ops){ const A=Object.assign({},_ROL0,(YAZI&&YAZI!=='eski'&&YAZI[rolBul(metin,ops)])||{});
  const fs=(ops.fs||83)*A.olcek*KAM.s, agirlik=(A.aile==='IEB'&&ops.agirlik)?ops.agirlik:A.agirlik, hr=(ops.harf||0)+A.harf;
  return {A,fs,font:`${agirlik} ${fs.toFixed(2)}px ${A.aile}`,ls:hr?`${(hr*fs).toFixed(2)}px`:'0px'}; }
// metnin ilerleme genişliği (ekran pikseli): sayaç ve elle yerleşim için
function yaziOlc(metin,ops={}){ const k=_yaziKur(metin,ops), mc=_YT[1].getContext('2d'); mc.font=k.font; mc.fontKerning=k.A.kern; mc.letterSpacing=k.ls; return mc.measureText(metin).width; }
// çok satırlı etikette satır aralığı: sahnede Inter'e göre yazılmış aralığı etkin yazı tipinin boyuna taşır
function yaziAra(ara,rol='kucuk'){ const A=(YAZI&&YAZI!=='eski'&&YAZI[rol])||null; if(!A) return ara;
  return ara*Math.max(1,Math.min(1.35,0.95*(A.olcek||1)*(A.cap||0.727)/0.727)); }
// düz renk: verilmemişse beyaz; iki renk verilmişse doygun olan (ikinci); nötr gride ikisinin ortası
function duzRenk(r){ if(!r) return '#FFFFFF'; const on=/^#[0-9a-f]{6}$/i, h=(s)=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16));
  if(on.test(r[0])&&on.test(r[1])){ const b=h(r[1]); if(Math.max(...b)-Math.min(...b)<14){ const a=h(r[0]); return '#'+b.map((v,i)=>Math.round((v+a[i])/2).toString(16).padStart(2,'0')).join(''); } }
  return r[1]; }
// ops.olcu: hizalama başka bir metnin (ör. sayacın son değeri) yerleşimine göre yapılır. ops.x0px: kalem konumu ekran pikseliyle verilir.
yazi=function(ctx,metin,xw,yw,g,ops={}){
  if(YAZI==='eski') return _yaziEski(ctx,metin,xw,yw,g,ops);
  if(g<=0.001) return;
  const {A,fs,font,ls}=_yaziKur(metin,ops), hiza=ops.hiza||'orta', s=KAM.s;
  const bz=(1-g)*10*(ops.bulanik??1), dy=(1-g)*12*(ops.yuksel??1);
  let [x,y]=P(xw,yw+dy+A.dy);
  const mc=_YT[1].getContext('2d'); mc.font=font; mc.fontKerning=A.kern; mc.letterSpacing=ls;
  const m=mc.measureText(metin), mh=ops.olcu?mc.measureText(ops.olcu):m; const gen=mh.actualBoundingBoxRight+mh.actualBoundingBoxLeft;
  let x0; if(ops.x0px!=null) x0=ops.x0px; else if(ops.kalem) x0=x; else if(hiza==='orta') x0=x-gen/2+mh.actualBoundingBoxLeft; else if(hiza==='sol') x0=x+mh.actualBoundingBoxLeft; else x0=x-mh.actualBoundingBoxRight;
  const cap=A.cap*fs, k83=fs/83, bzp=bz*s;
  const golge=ops.golge??1, op=g*(ops.opak??1);
  const pad=Math.ceil(50*k83+3*bzp+6), sag=golge>0?Math.ceil(26+15*k83+42*k83):0;
  const asc=Math.max(m.actualBoundingBoxAscent,cap), desc=Math.max(0,m.actualBoundingBoxDescent);
  const rx0=Math.floor(x0-m.actualBoundingBoxLeft-pad), ry0=Math.floor(y-asc-pad);
  const bw=m.actualBoundingBoxLeft+Math.max(m.width,m.actualBoundingBoxRight)+2*pad+sag, bh=asc+desc+2*pad+sag;
  const lx=x0-rx0, ly=y-ry0;
  const ek=bzp>0.05?` blur(${bzp.toFixed(2)}px)`:'';
  const bas=(i)=>{ const c=_yt(i,bw,bh); c.font=font; c.fontKerning=A.kern; c.letterSpacing=ls; c.textBaseline='alphabetic'; c.textAlign='left'; return c; };
  const koy=(kip,alfa)=>{ ctx.save(); ctx.globalCompositeOperation=kip; ctx.globalAlpha=alfa;
    if(ops.aci){ ctx.translate(x,y); ctx.rotate(ops.aci); ctx.drawImage(_YT[0],0,0,bw,bh,rx0-x,ry0-y,bw,bh); }
    else ctx.drawImage(_YT[0],0,0,bw,bh,rx0,ry0,bw,bh);
    ctx.restore(); };
  // 1) gölgeler
  if(golge>0){
    const c=bas(0);
    c.filter=`blur(${(14*k83).toFixed(2)}px)`+ek; c.fillStyle=`rgba(0,0,0,${0.30*golge})`; c.fillText(metin,lx+12*k83,ly+15*k83);
    const gc=bas(1); const adim=Math.max(1,Math.round(24*k83));
    gc.fillStyle='#000';
    for(let k=1;k<=adim;k++){ gc.globalAlpha=0.085*24/adim; gc.fillText(metin,lx+k*0.95,ly+k); }
    c.filter=`blur(${(2.6*k83).toFixed(2)}px)`+ek; c.globalAlpha=0.82*golge; c.drawImage(_YT[1],0,0,bw,bh,0,0,bw,bh); c.globalAlpha=1;
    koy('source-over',op);
  }
  // 2) ışıma
  { const c=bas(0); c.globalCompositeOperation='lighter';
    const ic=ops.isilti||R.beyaz, ia=ops.isiltiA??1;
    c.filter=`blur(${(4.5*k83).toFixed(2)}px)`+ek; c.fillStyle=rgba(ic,Math.min(1,0.30*ia)); c.fillText(metin,lx,ly);
    c.filter=`blur(${(16*k83).toFixed(2)}px)`+ek; c.fillStyle=rgba(ic,Math.min(1,0.10*ia)); c.fillText(metin,lx,ly);
    koy('lighter',op); }
  // 3) gövde: düz renk (gradyan yok)
  { const c=bas(0); c.filter=ek?ek.trim():'none'; c.fillStyle=duzRenk(ops.renk); c.fillText(metin,lx,ly);
    koy('source-over',op); }
  return {x0,gen,cap,adv:m.width/s};
};
// harf aralıklı renkli etiket: düz renk (eski açıktan doyguna geçişin ortası)
etiketK=function(ctx,metin,xw,yw,g,renk,ops={}){
  if(YAZI==='eski') return _etiketKEski(ctx,metin,xw,yw,g,renk,ops);
  const r=rgba(karis(renk,0.72),1);
  return yazi(ctx,metin,xw,yw,g,{fs:ops.fs||34,hiza:ops.hiza||'orta',harf:ops.harf??0.14,golge:0.55,renk:[r,r],isilti:renk,isiltiA:1.2,agirlik:ops.agirlik||800,yuksel:ops.yuksel,bulanik:ops.bulanik,opak:ops.opak,rol:'etiket'});
};
// sayaç: ön ek (%) son metnin yerleşiminde durur; rakamlar son değerin rakamlarının yerindeki sabit hücrelere, hücrede ortalanarak yazılır.
// Böylece sayı değişirken yazı sağa sola oynamaz (Archivo'nun rakamları eşit genişlikte değil: 1 ve 7 dar).
function sayac(ctx,onEk,deger,son,xw,yw,g,ops={}){
  const sn=String(son), d=String(deger);
  if(YAZI==='eski') return _yaziEski(ctx,onEk+d,xw,yw,g,ops);
  const r=yazi(ctx,onEk,xw,yw,g,Object.assign({},ops,{olcu:onEk+sn})); if(!r) return;
  for(let i=0;i<d.length;i++){ const hucre=sn[i]||sn[sn.length-1], x=r.x0+yaziOlc(onEk+sn.slice(0,i),ops), w=yaziOlc(hucre,ops), wd=yaziOlc(d[i],ops);
    yazi(ctx,d[i],xw,yw,g,Object.assign({},ops,{x0px:x+(w-wd)/2})); }
  return r;
}
