// neon.js — kanalın yeni animasyon dili (İNSAN · AJAN tasarımından, 26 Ekim): neon halkalar, buzlu dolgular,
// Inter ExtraBold beyaz yazı (sağ-alta uzun gölge), yumuşak kamera. Her şey ekran uzayında çizilir; kamera = ölçek + kaydırma.
// Sayfa: <script src="neon/ikonlar.js"></script><script src="neon/neon.js"></script>, sonra window.kur / window.ciz.
const W=1920,H=1080;
const kol=(x)=>x<0?0:x>1?1:x;
function bez(x1,y1,x2,y2,p){p=kol(p);let t=p;for(let i=0;i<12;i++){const x=3*(1-t)**2*t*x1+3*(1-t)*t*t*x2+t**3-p;const dx=3*(1-t)**2*x1+6*(1-t)*t*(x2-x1)+3*t*t*(1-x2);t=Math.min(1,Math.max(0,t-x/Math.max(dx,1e-6)));}return 3*(1-t)**2*t*y1+3*(1-t)*t*t*y2+t**3;}
const imza=(p)=>bez(.45,0,.1,1,p);     // kanalın imza eğrisi
const kolay=(p)=>bez(.65,0,.35,1,p);    // kamera
const cizE=(p)=>bez(.3,.55,.25,1,p);    // çizgi çizimi (kesmeyle başlayınca yavaş başlamaz)
const cik=(p)=>1-Math.pow(1-kol(p),3);
const ara=(t,a,d)=>kol((t-a)/d);
const lerp=(a,b,u)=>a+(b-a)*u;
const rgba=(c,a)=>`rgba(${c[0]},${c[1]},${c[2]},${(+a).toFixed(4)})`;
const karis=(c,k)=>[Math.round(255+(c[0]-255)*k),Math.round(255+(c[1]-255)*k),Math.round(255+(c[2]-255)*k)];

// ------------------------------------------------------------------ renkler (tasarımdan ölçüldü)
// sıcak = insan / sen (turuncu, pembe vurgular 130° ve 320°), serin = ajan (nane, camgöbeği vurgular)
const SICAK=[[0,[255,180,110]],[20/360,[255,193,133]],[40/360,[255,210,155]],[60/360,[255,197,140]],[80/360,[255,180,108]],[100/360,[255,160,113]],[120/360,[255,138,138]],[140/360,[255,128,141]],[160/360,[255,156,119]],[180/360,[255,182,112]],[200/360,[255,199,140]],[220/360,[255,210,162]],[240/360,[255,206,159]],[260/360,[255,192,135]],[280/360,[255,177,120]],[300/360,[255,150,140]],[320/360,[255,130,155]],[340/360,[255,155,140]],[1,[255,180,110]]];
const SERIN=[[0,[118,255,206]],[20/360,[139,255,202]],[40/360,[150,255,212]],[60/360,[150,255,210]],[80/360,[128,255,196]],[100/360,[113,255,225]],[120/360,[91,240,255]],[140/360,[101,237,255]],[160/360,[114,255,227]],[180/360,[118,255,206]],[260/360,[118,255,206]],[280/360,[116,255,208]],[300/360,[99,255,250]],[320/360,[78,215,255]],[340/360,[105,255,247]],[1,[118,255,206]]];
const R={nane:[118,255,206],camgobegi:[78,215,255],turuncu:[255,180,110],seftali:[255,206,159],pembe:[255,128,141],altin:[255,212,120],beyaz:[255,255,255],kirmizi:[255,92,112],gri:[200,206,212]};
const SICAK_DOLGU=[255,200,165], SERIN_DOLGU=[110,225,215];

// ------------------------------------------------------------------ ajan rengi seçenekleri: sayfa.html?palet=ad (ya da window.PALET_AD)
// Palet verilmezse hiçbir şey değişmez (nane). Verilirse ajanın her rengi OKLCH'de yeniden kurulur: ton H0'a döner, nanedeki ton
// farkları (camgöbeği vurgular) 'yay' katıyla açılır, doygunluk 'doy' katı, ışık doygunlukla orantılı 'kis' kadar iner; sRGB dışına
// taşan doygunluk kırpılır. Sayfalardaki açık ajan tonları AT([r,g,b]) ya da AT('#RRGGBB') ile sarılır.
const PALETLER={
  lavanta:{H0:296,yay:0.25,doy:1.0,kis:0.12},
  ultraviyole:{H0:306,yay:0.25,doy:1.4,kis:0.24},
  gumus:{H0:255,yay:0,doy:0.06,kis:0},
  limon:{H0:128,yay:0.35,doy:1.3,kis:0.01},
  zumrut:{H0:150,yay:0,doy:1.35,kis:0.05},
  indigo:{H0:282,yay:0.25,doy:1.35,kis:0.26},
  fusya:{H0:340,yay:0.15,doy:1.45,kis:0.2},
  holografik:{H0:300,yay:0,doy:1.1,kis:0.13,konik:(o)=>308+40*Math.sin(o*4*Math.PI)},
  neonsari:{H0:104,yay:-0.25,doy:1.3,kis:-0.03},
  limonsari:{H0:113,yay:0.25,doy:1.3,kis:-0.02},
  kehribar:{H0:80,yay:-0.2,doy:1.2,kis:0.07},
  sampanya:{H0:92,yay:0,doy:0.38,kis:-0.03},
  kirmizi:{H0:22,yay:-0.25,doy:1.35,kis:0.25},
  // roller yer değiştirir: ajan sıcak turuncu (insanın eski paleti), insan beyaz
  turuncu:{H0:62,yay:-0.9,doy:0.95,kis:0.09,ajanSicak:true,insanBeyaz:true},
  gokkusagi:{H0:300,yay:0,doy:1.0,kis:0.1,tekDoy:0.3,duraklar:()=>Array.from({length:25},(_,i)=>{const o=i/24; return [o,_lch(0.86,0.165,(o*360+30)%360)];})},
  // krom: nötr, halka boyunca parlak / koyu yansıma bantları
  krom:{H0:250,yay:0,doy:0.05,kis:0,duraklar:()=>Array.from({length:37},(_,i)=>{const o=i/36, v=0.5+0.5*Math.cos(o*2*Math.PI*3+0.7), p=Math.pow(v,2.2), b=Math.round(92+163*p); return [o,[b,Math.min(255,b+3),Math.min(255,b+8)]];})},
  // beyaz neon, vurgular (eski camgöbeği yerleri) altın
  beyazaltin:{harita:(L,C,dh)=>(dh>25&&C>0.05)?_lch(L-0.05,0.14,86):_lch(Math.min(0.99,L+0.02),C*0.05,250)},
  kobalt:{H0:264,yay:0.3,doy:1.45,kis:0.3},
  okyanus:{H0:275,yay:0,doy:1.35,kis:0.25,konik:(o)=>275+25*Math.sin(o*4*Math.PI)},
  bordo:{H0:2,yay:-0.2,doy:1.35,kis:0.33},
  bakir:{H0:50,yay:-0.3,doy:0.9,kis:0.15,duraklar:()=>Array.from({length:37},(_,i)=>{const o=i/36, p=Math.pow(0.5+0.5*Math.cos(o*2*Math.PI*3+0.7),2.2); return [o,_lch(0.52+0.32*p,0.1+0.035*p,52)];})},
  gunbatimi:{H0:30,yay:0,doy:1.1,kis:0.1,tekDoy:0.45,konik:(o)=>40+45*Math.sin(o*4*Math.PI)},
  moraltin:{harita:(L,C,dh)=>(dh>25&&C>0.05)?_lch(L-0.05,0.14,86):_lch(L-0.2*(C/0.15),C*1.3,300)},
  altinajan:{H0:88,yay:-0.3,doy:1.1,kis:0.03,insanBeyaz:true},
  beyazmor:{harita:(L,C,dh)=>(dh>25&&C>0.05)?_lch(L-0.15,0.17,300):_lch(Math.min(0.99,L+0.02),C*0.05,250)},
  terminal:{H0:145,yay:0,doy:1.7,kis:0.05},
  adacayi:{H0:140,yay:0,doy:0.42,kis:0.07},
  leylak:{H0:322,yay:0,doy:0.45,kis:0.09},
  zumrutaltin:{harita:(L,C,dh)=>(dh>25&&C>0.05)?_lch(L-0.05,0.14,86):_lch(L-0.05*(C/0.15),C*1.35,150)},
  // iki tonlu ışık: içi pembe, dış hale mor
  plazma:{H0:350,yay:0,doy:1.3,kis:0.1,katman:(c,ki)=>{ if(ki!==0&&ki!==1) return c; const [L,a,b]=_lab(c); return _lch(L-0.1,Math.hypot(a,b)*1.15,292); }},
  // iki tonlu ışık: içi sarı, dış hale turuncu-kırmızı
  ates:{H0:98,yay:0,doy:1.25,kis:-0.02,dolgu:[255,203,138],katman:(c,ki)=>{ if(ki!==0&&ki!==1) return c; const [L,a,b]=_lab(c), C=Math.hypot(a,b); return ki===0?_lch(L-0.22,C*1.1+0.04,35):_lch(L-0.1,C*1.05+0.02,58); }},
  terrakota:{H0:42,yay:-0.3,doy:1.0,kis:0.21,insanBeyaz:true},
  // sedef: beyaz, halka boyunca soluk gökkuşağı yanardönerliği
  sedef:{H0:300,yay:0,doy:0.4,kis:-0.04,tekDoy:0.1,konik:(o)=>(o*720+40)%360},
};
// 26 Ekim kararı: ajan Sedef, insan Ateş. Eski nane / turuncu için: ?palet=nane&insan=eski
const VARSAYILAN_PALET={palet:'sedef',insan:'ates'};
const _PQ=(()=>{ try{ return new URLSearchParams(location.search); }catch(e){ return null; } })();
const PALET=(()=>{ const a=(_PQ&&_PQ.get('palet'))||window.PALET_AD||VARSAYILAN_PALET.palet; return a&&PALETLER[a]?{ad:a,...PALETLER[a]}:null; })();
const _lin=(u)=>{u/=255; return u<=0.04045?u/12.92:((u+0.055)/1.055)**2.4;};
const _gam=(u)=>(u<=0.0031308?12.92*u:1.055*u**(1/2.4)-0.055)*255;
function _lab(c){ const r=_lin(c[0]),g=_lin(c[1]),b=_lin(c[2]);
  const l=Math.cbrt(0.4122214708*r+0.5363325363*g+0.0514459929*b), m=Math.cbrt(0.2119034982*r+0.6806995451*g+0.1073969566*b), s=Math.cbrt(0.0883024619*r+0.2817188376*g+0.6299787005*b);
  return [0.2104542553*l+0.7936177850*m-0.0040720468*s, 1.9779984951*l-2.4285922050*m+0.4505937099*s, 0.0259040371*l+0.7827717662*m-0.8086757660*s]; }
function _labLin(L,a,b){ const l=(L+0.3963377774*a+0.2158037573*b)**3, m=(L-0.1055613458*a-0.0638541728*b)**3, s=(L-0.0894841775*a-1.2914855480*b)**3;
  return [4.0767416621*l-3.3077115913*m+0.2309699292*s, -1.2684380046*l+2.6097574011*m-0.3413193965*s, -0.0041960863*l-0.7034186147*m+1.7076147010*s]; }
function _lch(L,C,h){ const hr=h*Math.PI/180, ic=(c)=>_labLin(L,c*Math.cos(hr),c*Math.sin(hr)).every(u=>u>=-1e-4&&u<=1+1e-4);
  if(!ic(C)){ let lo=0,hi=C; for(let i=0;i<24;i++){ const md=(lo+hi)/2; if(ic(md)) lo=md; else hi=md; } C=lo; }
  return _labLin(L,C*Math.cos(hr),C*Math.sin(hr)).map(u=>Math.round(Math.min(255,Math.max(0,_gam(Math.min(1,Math.max(0,u))))))); }
const _NANE=(()=>{ const [L,a,b]=_lab([118,255,206]); return {h:Math.atan2(b,a)*180/Math.PI,C:Math.hypot(a,b)}; })();
// o: konik durağının açısı (0–1); paletin 'konik' tonu varsa halka boyunca ton ona göre döner (çok renkli palet)
function _ajanRenk(c,o){ const [L,a,b]=_lab(c), C=Math.hypot(a,b); if(C<1e-4) return c.slice();
  let dh=Math.atan2(b,a)*180/Math.PI-_NANE.h; while(dh>180) dh-=360; while(dh<-180) dh+=360;
  if(PALET.harita) return PALET.harita(L,C,dh,o);
  const h0=(o!=null&&PALET.konik)?PALET.konik(o):PALET.H0, d=(o==null&&PALET.tekDoy!=null)?PALET.tekDoy:PALET.doy;
  return _lch(L-PALET.kis*(C/_NANE.C), C*d, h0+dh*PALET.yay); }
const _notr=(c)=>{ const [L,a,b]=_lab(c); return _lch(Math.min(0.99,L+0.03),Math.hypot(a,b)*0.05,250); };
const AT=(c)=>{ if(!PALET) return c;
  if(typeof c==='string'){ const v=_ajanRenk([1,3,5].map(i=>parseInt(c.slice(i,i+2),16))); return '#'+v.map(u=>u.toString(16).padStart(2,'0')).join('').toUpperCase(); }
  const v=_ajanRenk(c); v.ajan=true; return v; };
if(PALET){
  const sicak0=SICAK.map(s=>[s[0],s[1].slice()]), sd0=SICAK_DOLGU.slice(), tur0=R.turuncu, pem0=R.pembe;
  if(PALET.ajanSicak){ SERIN.splice(0,SERIN.length,...sicak0); SERIN_DOLGU.splice(0,3,...sd0); R.nane=tur0.slice(); R.camgobegi=pem0.slice(); }
  else { if(PALET.duraklar) SERIN.splice(0,SERIN.length,...PALET.duraklar()); else SERIN.forEach(s=>{ s[1]=_ajanRenk(s[1],s[0]); });
    SERIN_DOLGU.splice(0,3,..._ajanRenk(SERIN_DOLGU)); R.nane=_ajanRenk(R.nane); R.camgobegi=_ajanRenk(R.camgobegi); }
  R.nane.ajan=true; R.camgobegi.ajan=true;
  if(PALET.insanBeyaz){ SICAK.forEach(s=>{ s[1]=_notr(s[1]); }); SICAK_DOLGU.splice(0,3,..._notr(SICAK_DOLGU)); R.turuncu=_notr(R.turuncu); R.seftali=_notr(R.seftali); }
}
// insan (sen) tarafının paleti: sayfa.html?insan=ad — aynı PALETLER; kaynak turuncu ana renge göre ölçeklenir, pembe vurgular
// nanedeki camgöbeği vurguların yerine geçer (aynı palet iki tarafta aynı görünür)
const INSAN=(()=>{ const a=(_PQ&&_PQ.get('insan'))||window.INSAN_AD||VARSAYILAN_PALET.insan; return a&&PALETLER[a]?{ad:a,...PALETLER[a]}:null; })();
const _TUR=(()=>{ const [L,a,b]=_lab([255,180,110]); return {L,h:Math.atan2(b,a)*180/Math.PI,C:Math.hypot(a,b)}; })(), _NANE_L=_lab([118,255,206])[0];
function _insanRenk(c,o){ const [L,a,b]=_lab(c), C=Math.hypot(a,b); if(C<1e-4) return c.slice();
  let dh=Math.atan2(b,a)*180/Math.PI-_TUR.h; while(dh>180) dh-=360; while(dh<-180) dh+=360; dh=-dh;
  const k=Math.min(1,C/_TUR.C), Ln=Math.min(0.99,L+(_NANE_L-_TUR.L)*k), Cn=C*(_NANE.C/_TUR.C), P=INSAN;
  if(P.harita) return P.harita(Ln,Cn,dh,o);
  const h0=(o!=null&&P.konik)?P.konik(o):P.H0, d=(o==null&&P.tekDoy!=null)?P.tekDoy:P.doy;
  return _lch(Ln-P.kis*(Cn/_NANE.C), Cn*d, h0+dh*P.yay); }
if(INSAN){
  if(INSAN.duraklar) SICAK.splice(0,SICAK.length,...INSAN.duraklar()); else SICAK.forEach(s=>{ s[1]=_insanRenk(s[1],s[0]); });
  SICAK_DOLGU.splice(0,3,...(INSAN.dolgu||_insanRenk(SICAK_DOLGU))); R.turuncu=_insanRenk(R.turuncu); R.seftali=_insanRenk(R.seftali); R.turuncu.insan=true; }
// sayfalardaki açık insan tonları (sıcak beyazlar) IT([r,g,b]) ile sarılır
const IT=(c)=>{ if(!INSAN) return c;
  if(typeof c==='string'){ const v=_insanRenk([1,3,5].map(i=>parseInt(c.slice(i,i+2),16))); return '#'+v.map(u=>u.toString(16).padStart(2,'0')).join('').toUpperCase(); }
  const v=_insanRenk(c); v.insan=true; return v; };

// ------------------------------------------------------------------ kamera
let KAM={x:960,y:540,s:1};
const P=(x,y)=>[(x-KAM.x)*KAM.s+W/2,(y-KAM.y)*KAM.s+H/2];
const SC=(v)=>v*KAM.s;
// anahtarlar arası imza/kolay geçiş; {t,x,y,s}
function kamYol(k,egri=kolay){
  return (t)=>{ if(t<=k[0].t) return {...k[0]};
    for(let i=0;i<k.length-1;i++){const a=k[i],b=k[i+1]; if(t<=b.t){const u=egri((t-a.t)/Math.max(1e-6,b.t-a.t)); return {x:lerp(a.x,b.x,u),y:lerp(a.y,b.y,u),s:lerp(a.s,b.s,u)};}}
    return {...k[k.length-1]}; };
}
// monoton kübik (Fritsch–Carlson): hızı yumuşak değişen tek yönlü hareket (ör. halkada dolaşan ışık)
function monoton(xs,ys){
  const n=xs.length, d=[], m=new Array(n).fill(0);
  for(let i=0;i<n-1;i++) d.push((ys[i+1]-ys[i])/(xs[i+1]-xs[i]));
  m[0]=d[0]; m[n-1]=d[n-2];
  for(let i=1;i<n-1;i++){ if(d[i-1]*d[i]<=0) m[i]=0; else { const w1=2*(xs[i+1]-xs[i])+(xs[i]-xs[i-1]), w2=(xs[i+1]-xs[i])+2*(xs[i]-xs[i-1]); m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i]); } }
  return (x)=>{ if(x<=xs[0]) return ys[0]; if(x>=xs[n-1]) return ys[n-1]+m[n-1]*(x-xs[n-1]);
    let i=0; while(x>xs[i+1]) i++; const h=xs[i+1]-xs[i], t=(x-xs[i])/h;
    const h00=2*t**3-3*t*t+1,h10=t**3-2*t*t+t,h01=-2*t**3+3*t*t,h11=t**3-t*t;
    return h00*ys[i]+h10*h*m[i]+h01*ys[i+1]+h11*h*m[i+1]; };
}
const tuval=()=>{const c=document.createElement('canvas'); c.width=W; c.height=H; return c;};
const temizle=(cv)=>{const x=cv.getContext('2d'); x.setTransform(1,0,0,1,0,0); x.globalCompositeOperation='source-over'; x.globalAlpha=1; x.filter='none'; x.clearRect(0,0,W,H); return x;};

// ------------------------------------------------------------------ boyalar
// konik (halka renkleri merkezden açıya göre), tek renk, iki renk arası doğrusal
// ki: ışık katmanı (0 en dış … 3, -1 çekirdek). Palet 'katman' verirse ajan boyalarında katmana göre renk değişir (iki tonlu ışık).
const _kat=(c,f,ki)=>{ if(ki==null) return c; if(PALET&&PALET.katman&&f.ajan) return PALET.katman(c,ki); if(INSAN&&INSAN.katman&&f.insan) return INSAN.katman(c,ki); return c; };
const konik=(cx,cy,stops)=>{ const f=(x,a,bz,ki)=>{const g=x.createConicGradient(0,cx,cy); for(const [o,c] of stops) g.addColorStop(o,rgba(_kat(bz?karis(c,bz):c,f,ki),a)); return g;}; f.ajan=(stops===SERIN); f.insan=(stops===SICAK); return f; };
const tek=(c)=>{ const f=(x,a,bz,ki)=>rgba(_kat(bz?karis(c,bz):c,f,ki),a); f.ajan=!!c.ajan; f.insan=!!c.insan; return f; };
const dogru=(x0,y0,x1,y1,c0,c1)=>(x,a,bz)=>{const g=x.createLinearGradient(x0,y0,x1,y1); g.addColorStop(0,rgba(bz?karis(c0,bz):c0,a)); g.addColorStop(1,rgba(bz?karis(c1,bz):c1,a)); return g;};

// ------------------------------------------------------------------ neon katmanı
// İNSAN·AJAN halkasının kesitine uydurulmuş ışık: σ 26/16/6/3 px (tepe ≈ 6/112/73/41), üstte beyaza yakın çekirdek.
// Aynı katmana çizilen her şey tek seferde parlar; katman sahneye "screen" ile biner (kesişimde patlamaz).
const ISIK_BUYUK=[[26,0.05],[16,0.64],[6,0.42],[3,0.236]];
const ISIK_KUCUK=[[14,0.05],[9,0.55],[4,0.45],[2,0.25]];
class Neon{
  constructor(isik=ISIK_BUYUK,cekirdek=2.4,beyaz=0.16){ this.isik=isik; this.cekirdek=cekirdek; this.beyaz=beyaz; this.kaynak=isik.map(()=>tuval()); this.cek=tuval(); this.top=tuval(); this.dolu=false; }
  bas(){ this.kaynak.forEach(temizle); temizle(this.cek); this.dolu=false; return this; }
  // yol(x): ekran uzayında yolu kurar (beginPath dahil). k: ışık gücü, kal: kalınlık çarpanı, cek: çekirdek kalınlığı (px, kamera ölçeğiyle)
  ciz(yol,boya,k=1,kal=1,dash=null,cek=null){
    if(k<=0.001) return; this.dolu=true;
    this.kaynak.forEach((cv,i)=>{ const x=cv.getContext('2d'); const [sg,a]=this.isik[i];
      x.lineCap='round'; x.lineJoin='round'; x.lineWidth=2*sg*KAM.s*kal; x.strokeStyle=boya(x,Math.min(1,a*k),0,i);
      x.setLineDash(dash?dash:[]); yol(x); x.stroke(); });
    const x=this.cek.getContext('2d'); x.lineCap='round'; x.lineJoin='round'; x.lineWidth=(cek??this.cekirdek)*KAM.s;
    x.strokeStyle=boya(x,0.92*Math.min(1,k),this.beyaz,-1); x.setLineDash(dash?dash:[]); yol(x); x.stroke();
  }
  // dünya koordinatlı SVG yolu (d): p çizim oranı (kesik çizgiyle), uç: başlangıç ofseti
  cizD(d,boya,p=1,k=1,kal=1,cek=null){
    if(k<=0.001||p<=0.001) return; this.dolu=true;
    const M=new DOMMatrix([KAM.s,0,0,KAM.s,W/2-KAM.x*KAM.s,H/2-KAM.y*KAM.s]); const yol=new Path2D(); yol.addPath(new Path2D(d),M);
    const L=yolUzunluk(d)*KAM.s, dash=p<0.999?[L*p,L*2]:[];
    this.kaynak.forEach((cv,i)=>{ const x=cv.getContext('2d'); const [sg,a]=this.isik[i];
      x.lineCap='round'; x.lineJoin='round'; x.lineWidth=2*sg*KAM.s*kal; x.strokeStyle=boya(x,Math.min(1,a*k),0,i); x.setLineDash(dash); x.stroke(yol); });
    const x=this.cek.getContext('2d'); x.lineCap='round'; x.lineJoin='round'; x.lineWidth=(cek??this.cekirdek)*KAM.s;
    x.strokeStyle=boya(x,0.92*Math.min(1,k),this.beyaz,-1); x.setLineDash(dash); x.stroke(yol);
  }
  // sıcak nokta (ışığın ucu, düğüm parlaması)
  nokta(px,py,r,c,a=1){
    if(a<=0.001) return; this.dolu=true;
    this.kaynak.forEach((cv,i)=>{ const x=cv.getContext('2d'); const [sg,aa]=this.isik[i]; x.fillStyle=rgba(c,Math.min(1,aa*a*1.4)); x.beginPath(); x.arc(px,py,(r+sg)*KAM.s,0,2*Math.PI); x.fill(); });
    const x=this.cek.getContext('2d'); x.fillStyle=rgba(karis(c,0.2),Math.min(1,a)); x.beginPath(); x.arc(px,py,r*KAM.s,0,2*Math.PI); x.fill();
  }
  bitir(ctx,genel=1){
    if(!this.dolu) return; const g=temizle(this.top); g.globalCompositeOperation='lighter';
    this.kaynak.forEach((cv,i)=>{ g.filter=`blur(${(this.isik[i][0]*KAM.s).toFixed(2)}px)`; g.drawImage(cv,0,0); });
    g.filter='none'; g.drawImage(this.cek,0,0);
    ctx.save(); ctx.globalCompositeOperation='screen'; ctx.globalAlpha=genel; ctx.drawImage(this.top,0,0); ctx.restore();
  }
}
// halka yolu: dünya merkezi, yarıçap; p: çizilen oran, a0: başlangıç açısı, yon: ±1
const halkaYol=(cxw,cyw,rw,p=1,a0=-Math.PI/2,yon=1)=>(x)=>{const [cx,cy]=P(cxw,cyw), r=SC(rw); x.beginPath(); if(p<=0.001) return;
  if(p>=0.9999) x.arc(cx,cy,r,0,2*Math.PI); else x.arc(cx,cy,r,a0,a0+yon*2*Math.PI*Math.max(0.0001,p),yon<0);};
const halkaUc=(cxw,cyw,rw,p,a0=-Math.PI/2,yon=1)=>{const a=a0+yon*2*Math.PI*p; return [cxw+rw*Math.cos(a),cyw+rw*Math.sin(a)];};
// yuvarlak köşeli dikdörtgen yolu (dünya)
function kutuYol(xw,yw,ww,hw,rw){ return (x)=>{const [a,b]=P(xw,yw), w=SC(ww), h=SC(hw), r=SC(rw); x.beginPath(); x.roundRect(a,b,w,h,r);}; }
// Path2D yolunun uzunluğu (önbellekli, SVG ölçümü)
const _uz={};
function yolUzunluk(d){ if(_uz[d]!==undefined) return _uz[d]; const p=document.createElementNS('http://www.w3.org/2000/svg','path'); p.setAttribute('d',d); return (_uz[d]=p.getTotalLength()); }
// ikon: Lucide 24×24; (xw,yw) merkez, boy (dünya px). p: çizim oranı (kesik çizgiyle), k: ışık
function ikon(neon,ad,xw,yw,boy,boya,p=1,k=1,kal=1){
  const ds=IKON[ad]; if(!ds) throw new Error('ikon yok: '+ad);
  const [cx,cy]=P(xw,yw), sc=SC(boy)/24, ox=cx-12*sc, oy=cy-12*sc;
  const M=new DOMMatrix([sc,0,0,sc,ox,oy]);
  for(const d of ds){
    const yol=new Path2D(); yol.addPath(new Path2D(d),M);
    const L=yolUzunluk(d)*sc;
    if(k<=0.001||p<=0.001) continue;
    neon.dolu=true;
    neon.kaynak.forEach((cv,i)=>{ const x=cv.getContext('2d'); const [sg,a]=neon.isik[i]; x.lineCap='round'; x.lineJoin='round';
      x.lineWidth=Math.max(2*sg*KAM.s*kal*0.6, 2*sc); x.strokeStyle=boya(x,Math.min(1,a*k),0,i); x.setLineDash(p<0.999?[L*p,L*2]:[]); x.stroke(yol); });
    const x=neon.cek.getContext('2d'); x.lineCap='round'; x.lineJoin='round'; x.lineWidth=2*sc*kal; x.strokeStyle=boya(x,0.95*Math.min(1,k),0.25,-1);
    x.setLineDash(p<0.999?[L*p,L*2]:[]); x.stroke(yol);
  }
}

// ------------------------------------------------------------------ dolgular ve ışık
// daire içi buzlu dolgu: üstte açık, altta koyu (kenar ışığı halkadan gelir)
function dolguDaire(ctx,cxw,cyw,rw,renk,a,ust=0.16,orta=0.10,alt=0.07){
  if(a<=0.001) return; const [cx,cy]=P(cxw,cyw), r=SC(rw);
  ctx.save(); ctx.beginPath(); ctx.arc(cx,cy,r,0,2*Math.PI); ctx.clip();
  const v=ctx.createLinearGradient(0,cy-r,0,cy+r);
  v.addColorStop(0,rgba(renk,ust*a)); v.addColorStop(0.22,rgba(renk,ust*a)); v.addColorStop(0.55,rgba(renk,orta*a)); v.addColorStop(1,rgba(renk,alt*a));
  ctx.fillStyle=v; ctx.fillRect(cx-r,cy-r,2*r,2*r); ctx.restore();
}
function dolguYol(ctx,yol,y0w,y1w,renk,a,ust=0.16,orta=0.10,alt=0.07){
  if(a<=0.001) return; const y0=P(0,y0w)[1], y1=P(0,y1w)[1];
  ctx.save(); yol(ctx); const v=ctx.createLinearGradient(0,y0,0,y1);
  v.addColorStop(0,rgba(renk,ust*a)); v.addColorStop(0.22,rgba(renk,ust*a)); v.addColorStop(0.55,rgba(renk,orta*a)); v.addColorStop(1,rgba(renk,alt*a));
  ctx.fillStyle=v; ctx.fill(); ctx.restore();
}
function ekranYol(d){ const M=new DOMMatrix([KAM.s,0,0,KAM.s,W/2-KAM.x*KAM.s,H/2-KAM.y*KAM.s]); const p=new Path2D(); p.addPath(new Path2D(d),M); return p; }
function dolguD(ctx,d,y0w,y1w,renk,a,ust=0.16,orta=0.10,alt=0.07){
  if(a<=0.001) return; const y0=P(0,y0w)[1], y1=P(0,y1w)[1];
  const v=ctx.createLinearGradient(0,y0,0,y1);
  v.addColorStop(0,rgba(renk,ust*a)); v.addColorStop(0.22,rgba(renk,ust*a)); v.addColorStop(0.55,rgba(renk,orta*a)); v.addColorStop(1,rgba(renk,alt*a));
  ctx.save(); ctx.fillStyle=v; ctx.fill(ekranYol(d)); ctx.restore();
}
// Gauss ışık (beyaz ya da renkli), dünya σ
function isik(ctx,xw,yw,sigw,amp,c=R.beyaz){
  if(amp<=0.001) return; const [x,y]=P(xw,yw), sg=SC(sigw);
  const g=ctx.createRadialGradient(x,y,0,x,y,sg*3);
  for(let i=0;i<=16;i++){const d=i/16*3; g.addColorStop(i/16,rgba(c,amp*Math.exp(-d*d/2)));}
  ctx.save(); ctx.globalCompositeOperation='lighter'; ctx.fillStyle=g; ctx.beginPath(); ctx.arc(x,y,sg*3,0,2*Math.PI); ctx.fill(); ctx.restore();
}

// ------------------------------------------------------------------ yazı (Inter ExtraBold; tasarımdaki gibi beyaz → açık gri, beyaz ışıma, sağ-alta uzun gölge)
// Hız: bütün bulanıklıklar yalnız yazının kutusu kadar küçük bir tuvalde yapılır (tam ekran yerine), sonuç aynı sırayla ve aynı
// birleştirme kipleriyle sahneye biner: gölgeler (üstüne), ışıma (lighter), gövde (üstüne).
const GOLGE=tuval();
const _YT=[document.createElement('canvas'),document.createElement('canvas')];
function _yt(i,w,h){ const c=_YT[i]; if(c.width<w||c.height<h){ c.width=Math.max(c.width,Math.ceil(w)); c.height=Math.max(c.height,Math.ceil(h)); } const x=c.getContext('2d'); x.setTransform(1,0,0,1,0,0); x.globalCompositeOperation='source-over'; x.globalAlpha=1; x.filter='none'; x.clearRect(0,0,c.width,c.height); return x; }
// x,y dünya: hiza 'orta' ise mürekkep merkezi x, taban çizgisi y. g: görünme (0–1). ops: {fs, hiza, renk:[ust,alt], golge, isilti, harf (em), agirlik, kalem, aci}
function yazi(ctx,metin,xw,yw,g,ops={}){
  if(g<=0.001) return;
  const fs0=ops.fs||83, hiza=ops.hiza||'orta', s=KAM.s, fs=fs0*s;
  const bz=(1-g)*10*(ops.bulanik??1), dy=(1-g)*12*(ops.yuksel??1);
  let [x,y]=P(xw,yw+dy);
  const font=`${ops.agirlik||800} ${fs.toFixed(2)}px IEB`, ls=ops.harf?`${(ops.harf*fs).toFixed(2)}px`:'0px';
  const mc=_YT[1].getContext('2d'); mc.font=font; mc.fontKerning='none'; mc.letterSpacing=ls;
  const m=mc.measureText(metin); const gen=m.actualBoundingBoxRight+m.actualBoundingBoxLeft;
  let x0; if(ops.kalem) x0=x; else if(hiza==='orta') x0=x-gen/2+m.actualBoundingBoxLeft; else if(hiza==='sol') x0=x+m.actualBoundingBoxLeft; else x0=x-m.actualBoundingBoxRight;
  const cap=0.727*fs, k83=fs/83, bzp=bz*s;
  const golge=ops.golge??1, op=g*(ops.opak??1);
  // kutu: ışıma 3σ (16·k83), uzun gölge (24 px + yumuşak gölge 15+3·14), bulanık giriş
  const pad=Math.ceil(50*k83+3*bzp+6), sag=golge>0?Math.ceil(26+15*k83+42*k83):0;
  const asc=Math.max(m.actualBoundingBoxAscent,cap), desc=Math.max(0,m.actualBoundingBoxDescent);
  const rx0=Math.floor(x0-m.actualBoundingBoxLeft-pad), ry0=Math.floor(y-asc-pad);   // tam piksel: birleştirmede yeniden örnekleme yok
  const bw=m.actualBoundingBoxLeft+Math.max(m.width,m.actualBoundingBoxRight)+2*pad+sag, bh=asc+desc+2*pad+sag;
  const lx=x0-rx0, ly=y-ry0;      // kutu içindeki kalem noktası
  const ek=bzp>0.05?` blur(${bzp.toFixed(2)}px)`:'';
  const bas=(i)=>{ const c=_yt(i,bw,bh); c.font=font; c.fontKerning='none'; c.letterSpacing=ls; c.textBaseline='alphabetic'; c.textAlign='left'; return c; };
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
  // 3) gövde
  { const c=bas(0); const [cu,ca]=ops.renk||['#FFFFFF','#D5D5D9'];
    const gr=c.createLinearGradient(0,ly-cap,0,ly); gr.addColorStop(0,cu); gr.addColorStop(0.42,cu); gr.addColorStop(1,ca);
    c.filter=ek?ek.trim():'none'; c.fillStyle=gr; c.fillText(metin,lx,ly);
    koy('source-over',op); }
  return {x0,gen,cap,adv:m.width/s};
}
// küçük, harf aralıklı renkli etiket (ör. TOPLANTI): ince gölge, renkli ışıma
function etiketK(ctx,metin,xw,yw,g,renk,ops={}){
  return yazi(ctx,metin,xw,yw,g,{fs:ops.fs||34,hiza:ops.hiza||'orta',harf:ops.harf??0.14,golge:0.55,renk:[rgba(karis(renk,0.55),1),rgba(karis(renk,0.85),1)],isilti:renk,isiltiA:1.2,agirlik:ops.agirlik||800,yuksel:ops.yuksel,bulanik:ops.bulanik,opak:ops.opak});
}
function fontHazir(){ return document.fonts.load('800 40px IEB').then(()=>document.fonts.load('700 40px IEB')); }
