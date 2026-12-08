#!/usr/bin/env python3
"""22 Kas akşam yaması, 2. kısım: JS (yeni durak düzeni, shortlar, Claude'a gidecek, genel not, yeni video, hızlı seçim)."""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(K, 'sablon.html')
s = open(P, encoding='utf-8').read()

def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:90])
    s = s.replace(old, new)

def rep_arasi(bas, son, new):
    """bas'tan (dahil) son'a (hariç) kadar olan bölümü değiştirir."""
    global s
    assert s.count(bas) == 1, ('bas', bas[:80])
    i = s.index(bas); j = s.index(son, i)
    s = s[:i] + new + s[j:]

# ---------- sabitler ----------
rep("""const DURAK = [['kesim', 'Kesim'], ['harita', 'Harita'], ['kareler', 'Kareler'], ['onizleme', 'Önizleme'], ['video', 'Video'], ['ses', 'Ses'], ['yayin', 'Yayın']];
const DAD = Object.fromEntries(DURAK.concat([['short', 'Short']]));""",
r"""const DURAK_L = [['ham', 'Ham'], ['kesim', 'Kesim'], ['harita', 'Harita'], ['kareler', 'Kareler'], ['onizleme', 'Önizleme'], ['video', 'Video'], ['ses', 'Ses'], ['yayin', 'Yayın']];
const DURAK_S = [['kesit', 'Kesit'], ['tarz', 'Tarz'], ['pilot', 'Pilot'], ['short', 'Short']];
const ESKI7 = ['kesim', 'harita', 'kareler', 'onizleme', 'video', 'ses', 'yayin'];
const DAD = Object.fromEntries(DURAK_L.concat(DURAK_S));
const durakSira = x => x && x.dikey ? DURAK_S : DURAK_L;
const akisK = x => x.akis == null ? null : (typeof x.akis === 'number' ? ESKI7[x.akis] : x.akis);
// her durakta kim ne yapar (ContentOS hat sırası ve kilitler)
const BILGI = {
  ham: { o: 'Ham dosyalar ve kayıt', c: 'Kare hızını, çözünürlüğü ve süreyi dosyadan ölçer, mikrofonu kamerayla eşler, videonun kaydını açar.', s: 'Ham çekimin yerini, ayrı mikrofon kaydını ve scripti verirsin; renk ayarını kimin yaptığını söylersin.' },
  kesim: { o: 'Tekrarlar gider, gerekirse kısaltma önerisi', c: 'Tekrarları, takılmaları ve uzun boşlukları atar, kelime zamanlarını çıkarır. Video uzunsa script üstünde kısaltma önerisi getirir.', s: 'Önerideki kesimleri seçer, onaylarsın.' },
  harita: { o: 'Kurgu haritası ve malzeme listesi', c: 'Kurgu haritasını çıkarır: siyah ekranlar, alt ve yan metinler, haberler, animasyonlar, ekran kaydı yerleri ve malzeme listesi.', s: 'Türleri tek tek onaylarsın.', k: 'Harita onaylanmadan çizim başlamaz.' },
  kareler: { o: 'Yeni öğe tiplerinin duran karesi', c: 'Yeni öğe tiplerinin duran karesini editörün bir karesiyle yan yana gösterir.', s: 'Tasarım yönünü onaylarsın.', k: 'Kare onaylanmadan o tipin hareketi çizilmez.' },
  onizleme: { o: 'Açılış dahil ilk dakikalar', c: 'Açılış dahil ilk dakikaları çizer.', s: 'Not bırakır, onaylarsın.', k: 'Önizleme onaylanmadan bütün video çizilmez.' },
  video: { o: 'Bütün video ve revizyon turları', c: 'Bütün videoyu 1080p çizer, notlarınla revizyon turlarını yapar.', s: 'Zaman kodlu not bırakır, onaylarsın.' },
  ses: { o: 'Efektler ve müzik, tek tur', c: 'Ses efektlerini ve müziği hazır sözlükle tek turda kurar.', s: 'Seçer, onaylarsın.' },
  yayin: { o: '4K son sürüm ve künye', c: '1080p onaylandıktan sonra 4K son sürümü ve künyeyi hazırlar.', s: 'Videoyu yayınlarsın.', k: '4K, 1080p onaylanmadan çizilmez.' },
  kesit: { o: 'Tek fikir, 30–60 saniye', c: 'Uzun videodan tek fikri baştan sona taşıyan 30–60 saniyelik kesitler önerir.', s: 'Kesitleri seçersin.' },
  tarz: { o: 'Üç tarzdan biri', c: 'Kesite üç tarzdan birini önerir; art arda aynı tarzı önermez.', s: 'Tarzı onaylarsın.', k: 'Tarz tabloya yazılmadan kurgu başlamaz.' },
  pilot: { o: 'İlk 10–20 saniye', c: 'Shortun ilk 10–20 saniyesini sesli çizer.', s: 'Onaylarsın.' },
  short: { o: 'Tam short', c: 'Tam shortu çizer; ölü alanları, altyazıyı ve sesi denetler.', s: 'Not bırakır, onaylarsın.' },
};
const DURUM_AD = { sende: 'Sende', onay: 'Onaylandı', simdi: "Claude'da", gecti: 'Geçti', sirada: 'Sırada' };
const BAR = { sende: 'n', onay: 'g', gecti: 'g', simdi: 'g', sirada: '' };
const ARTI = '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M8 3v10M3 8h10"/></svg>';""")

# ---------- taban ve birleştirme ----------
rep_arasi("const TABAN = {}; VERI.videolar.forEach", "let cur = VIDEOS[0]",
r"""const TABAN = {}; VERI.videolar.forEach(x => { TABAN[x.id] = x; });
const sirala = l => l.slice().sort((a, b) => (a.sira == null ? 99 : a.sira) - (b.sira == null ? 99 : b.sira));
let VIDEOS_DB = sirala(VERI.videolar), VIDEOS = VIDEOS_DB, MARKA_DB = [], KONTROL = null, kontrolGeldi = false;
// db iç içe dizi tutmaz: aralıklar nesne olarak gelir, burada diziye döner
function duzVideo(x) {
  const y = Object.assign({}, x);
  if (y.duraklar) { const d2 = {}; for (const [k, g] of Object.entries(y.duraklar)) { const h = Object.assign({}, g); if (Array.isArray(h.degisen)) h.degisen = h.degisen.map(q => Array.isArray(q) ? q : [q.a, q.b]); d2[k] = h; } y.duraklar = d2; }
  return y;
}
// db'deki durak tabandakinin üstüne alan alan yazılır
function birlestir(docs) {
  const m = new Map(VERI.videolar.map(x => [x.id, x]));
  for (const d of docs) {
    const t = TABAN[d.id] || {}, y = duzVideo(d), z = Object.assign({}, t, y);
    if (t.duraklar && y.duraklar) { z.duraklar = Object.assign({}, t.duraklar); for (const [k, g] of Object.entries(y.duraklar)) z.duraklar[k] = Object.assign({}, t.duraklar[k], g); }
    m.set(d.id, z);
  }
  return sirala(Array.from(m.values()));
}
// panodan açılan, Claude'un kaydını henüz açmadığı video
const taslak = (y, i) => ({ id: y.id, sira: 100 + i, ad: y.ad || 'Yeni video', taslak: true, thumb: null, akis: 'ham', sende: [], varsayilan: 'ham', duraklar: { ham: { tip: 'ham', surum: 'Claude bakacak', surumId: 'form' } } });
const temiz = o => { Object.keys(o).forEach(k => { if (o[k] === undefined) delete o[k]; }); return o; };

""")

rep("""let kalem = false, cizgiler = [], aktif = null, gosterilen = null, notT = null;""",
    """let kalem = false, cizgiler = [], aktif = null, gosterilen = null, notT = null, genelNot = false;""")
rep("""let sesFiltre = 'hepsi', calan = null, kesimCizili = null;
const KOL = ['notlar', 'kararlar', 'malzeme', 'onaylar', 'harita', 'kesim', 'ses', 'referanslar'];""",
"""let sesFiltre = 'hepsi', calan = null, kesimCizili = null;
let hizli = null, hsJeton = 0, hamDuzenle = false, hamForm = null;
const KOL = ['notlar', 'kararlar', 'malzeme', 'onaylar', 'harita', 'kesim', 'ses', 'referanslar', 'tarz', 'yeni'];""")

# ---------- yenile ----------
rep_arasi("function yenile(kol) {", "// ---------- inceleme: video ve durak ----------",
r"""function yenile(kol) {
  if (kol === 'notlar') notlar();
  else if (kol === 'onaylar') { onay(); akis(); liste(); baslikYaz(); if (G && G.tip === 'kesim') kesimDurum(); if (G && G.tip === 'ses') sesCiz(); if (G && G.tip === 'tarz') tarzCiz(); gorunumYenile(); }
  else if (kol === 'kararlar' || kol === 'malzeme') eksik();
  else if (kol === 'harita') haritaSag();
  else if (kol === 'kesim') { if (G && G.tip === 'kesim') kesimDurum(); }
  else if (kol === 'ses') { if (G && G.tip === 'ses') sesCiz(); }
  else if (kol === 'referanslar') refCiz();
  else if (kol === 'tarz') { if (G && G.tip === 'tarz') tarzCiz(); }
  else if (kol === 'yeni') videolariYenile();
  kutuCiz();
}

""")

# ---------- liste, sec, canlı, akış ----------
rep_arasi("function liste() {", "function durdur() {",
r"""function durakDurum(x, d) {
  if (x.yerel) return d === 'ham' ? 'sende' : 'sirada';
  const sira = durakSira(x).map(([k]) => k), i = sira.indexOf(d), a = akisK(x), n = a ? sira.indexOf(a) : -1;
  const g = x.duraklar && x.duraklar[d], onayli = !!(g && g.onay && var_('onaylar', g.onay));
  if ((x.sende || []).includes(d) && !onayli) return 'sende';
  if (onayli) return 'onay';
  if (i < n || (i === n && x.bitti)) return 'gecti';
  if (i === n) return 'simdi';
  return 'sirada';
}
function altYazi(x) {
  if (x.yerel) return ['sende', 'Formu doldur'];
  const s = durakSira(x).filter(([d]) => durakDurum(x, d) === 'sende').map(([, a]) => a);
  if (s.length) return ['sende', 'Sende: ' + s.join(', ')];
  if (x.bitti) return ['', 'Bitti'];
  if (x.taslak) return ['', 'Claude bakacak'];
  const a = akisK(x); return ['', a ? "Claude'da: " + (DAD[a] || a) : ''];
}
function liste() {
  const vid = x => {
    const [k, a] = altYazi(x);
    const th = x.thumb ? `<span class="k${x.dikey ? ' dikey' : ''}" style="background-image:url('${esc(x.thumb)}')"></span>` : `<span class="k no">${esc(x.no || String(x.ad || '?').slice(0, 1).toLocaleUpperCase('tr'))}</span>`;
    return `<button class="vid" data-id="${esc(x.id)}" aria-current="${!!cur && x.id === cur.id}">${th}<span><b>${esc(x.dikey && x.alt ? x.no + ' ' + x.alt : x.ad)}</b><span class="${k}">${esc(a)}</span></span></button>`;
  };
  const uzun = VIDEOS.filter(x => !x.dikey), sh = VIDEOS.filter(x => x.dikey);
  $('#liste').innerHTML = `<button class="yenib" id="yeniBtn" aria-current="${!!(cur && cur.yerel)}">${ARTI}Yeni video</button><p class="lg">Videolar</p>${uzun.map(vid).join('')}${sh.length ? `<p class="lg">Shortlar</p>${sh.map(vid).join('')}` : ''}`;
}

""")

rep("""  if (!v.paused) v.pause(); if (!au.paused) au.pause();
  kalemKapat();
}""", """  if (!v.paused) v.pause(); if (!au.paused) au.pause();
  $$('#gTarz video').forEach(x => { if (!x.paused) x.pause(); });
  kalemKapat();
}""")

rep_arasi("function sec(x, durak) {", "function oynaticiKur() {",
r"""function sec(x, durak) {
  if (!x) return;
  durdur(); if (hizli) hsKapat();
  const sira = durakSira(x).map(([d]) => d), a = akisK(x);
  let d = durak && sira.includes(durak) ? durak : null;
  if (!d) d = x.duraklar && x.duraklar[x.varsayilan] ? x.varsayilan : (a && sira.includes(a) ? a : sira[0]);
  cur = x; gor = d; G = (x.duraklar && x.duraklar[d]) || { tip: 'bilgi', surumId: '-' };
  mod = null; cizgiler = []; gosterilen = null; notT = null; hamDuzenle = false;
  const t = G.tip;
  genelNot = !(t === 'oynatici' || t === 'kesim');
  [['#gOyn', 'oynatici'], ['#gKesim', 'kesim'], ['#gSes', 'ses'], ['#gTarz', 'tarz'], ['#gBilgi', 'bilgi'], ['#gHam', 'ham']].forEach(([q, tt]) => $(q).classList.toggle('gizli', t !== tt));
  $('#gBos').classList.add('gizli');
  $('#orta').classList.toggle('dolu', t === 'kesim' || t === 'ses');
  $('#sKesim').classList.toggle('gizli', t !== 'kesim');
  $('#sSes').classList.toggle('gizli', t !== 'ses');
  $('#sTarz').classList.toggle('gizli', t !== 'tarz');
  $('#sBilgi').classList.toggle('gizli', t !== 'ham');
  $('#kalem').classList.toggle('gizli', t !== 'oynatici');
  $('#notKutu').classList.toggle('gizli', !!x.yerel); $('#notlar').classList.toggle('gizli', !!x.yerel);
  baslikYaz();
  if (t === 'oynatici') oynaticiKur();
  else if (t === 'kesim') kesimKur();
  else if (t === 'ses') sesKur();
  else if (t === 'tarz') tarzCiz();
  else if (t === 'ham') hamCiz();
  else bilgiCiz();
  liste(); akis(); eksik(); haritaSag(); notlar(); onay(); notAnCiz(); ciz(); guncelle();
}
function baslikYaz() {
  if (!G) return;
  $('#durak').textContent = DAD[gor] || gor;
  const s = G.tip === 'bilgi' ? DURUM_AD[durakDurum(cur, gor)] : (G.surum || '');
  $('#surum').textContent = s; $('#surum').classList.toggle('gizli', !s);
  $('#ek').textContent = G.ek || ''; $('#ek').classList.toggle('gizli', !G.ek);
  if (G.tip === 'ham') $('#sBilgi').innerHTML = `<dl class="kim dar"><dt>Claude</dt><dd>${esc(BILGI.ham.c)}</dd><dt>Sen</dt><dd>${esc(BILGI.ham.s)}</dd></dl>`;
}

""")

rep_arasi("// durum yenilendiğinde aynı yerde kal", "// ---------- oynatıcı görünümü ----------",
r"""// durum yenilendiğinde aynı yerde kal
function canliVideolar(docs) {
  if (!docs.length) return;
  VIDEOS_DB = birlestir(docs); videolariYenile();
}
function videolariYenile() {
  const tas = veri.yeni.filter(y => !VIDEOS_DB.some(x => x.id === y.id)).sort((a, b) => String(a.zaman || '').localeCompare(String(b.zaman || ''))).map(taslak);
  VIDEOS = VIDEOS_DB.concat(tas);
  if (!cur || cur.yerel) { liste(); return; }
  const y = vbul(cur.id);
  if (!y) { sec(VIDEOS[0]); return; }
  const eskiSrc = G ? G.src : null, eskiTip = G ? G.tip : null;
  cur = y; G = (y.duraklar && y.duraklar[gor]) || { tip: 'bilgi', surumId: '-' };
  if (G.tip !== eskiTip || (G.tip === 'oynatici' && G.src !== eskiSrc)) { sec(y, gor); return; }
  baslikYaz(); liste(); akis(); eksik(); onay();
  if (G.tip === 'tarz') tarzCiz(); else gorunumYenile();
}
function gorunumYenile() {
  if (!G) return;
  if (G.tip === 'bilgi') bilgiCiz();
  else if (G.tip === 'ham' && !hamDuzenle && !cur.yerel) hamCiz();
}

function akis() {
  const el = $('#akis'), sira = durakSira(cur);
  if (cur.akis == null && !cur.yerel) { el.classList.add('gizli'); return; }
  el.classList.remove('gizli'); el.style.setProperty('--n', sira.length);
  const c = d => BAR[durakDurum(cur, d)];
  $('#akisS').innerHTML = sira.map(([d]) => `<span class="${c(d)}${d === gor ? ' gor' : ''}"></span>`).join('');
  $('#akisL').innerHTML = sira.map(([d, ad]) => `<button class="${c(d)}" data-gor="${d}" aria-current="${d === gor ? 'step' : 'false'}">${ad}</button>`).join('');
}

""")

rep("  const l = G && G.tip === 'oynatici' ? (G.eksik || []) : [];",
    "  const l = G && (G.tip === 'oynatici' || G.tip === 'ham') ? (G.eksik || []) : [];")

# ---------- notlar ----------
rep_arasi("function notDurum(n) {", "function notlarEski() {",
r"""function notDurum(n) {
  const h = (n.konusma || []).map(k => `<span class="nd">Sordum: ${esc(k.soru)}</span><span class="nd cevap">Cevabın: ${esc(k.yanit)}</span>`).join('');
  if (n.durum === 'soru' && n.yanit) return h + `<span class="nd">Sordum: ${esc(n.cevap || '')}</span><span class="nd cevap">Cevabın: ${esc(n.yanit)}</span>`;
  if (!n.durum) return h;
  if (n.durum === 'yapildi') return h + `<span class="nd">Yapıldı${n.yeni && n.yeni.t != null ? ', ' + (n.yeni.surum ? esc(n.yeni.surum) + ' ' : '') + kisa(n.yeni.t) : ''}</span>`;
  if (n.durum === 'soru') return h + `<span class="nd sende">Sorum var${n.cevap ? ': ' + esc(n.cevap) : ''}</span>`;
  if (n.durum === 'yapilmadi') return h + `<span class="nd">Yapılmadı${n.cevap ? ': ' + esc(n.cevap) : ''}</span>`;
  if (n.durum === 'alindi') return h + '<span class="nd">Claude\'da</span>';
  return h;
}
const YANIT = id => `<form class="yanit" data-yanit="${esc(id)}"><input placeholder="Cevabın" aria-label="Cevabın" autocomplete="off"><button class="d2 kucuk">Gönder</button></form>`;
function notSatir(n) {
  const ciz = n.cizim ? ' <svg width="12" height="12" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-label="çizimli"><path d="M10.5 2.5l3 3L6 13H3v-3z"/></svg>' : '';
  const t = n.surum !== G.surumId && n.yeni && n.yeni.t != null ? n.yeni.t : n.t;
  const chip = n.genel || t == null ? '<span class="chip gri">Genel</span>' : `<span class="chip">${kisa(t)}</span>`;
  return `<li><button class="git" data-not="${esc(n.id)}">${chip}<span>${esc(n.metin || '')}${ciz}${notDurum(n)}</span></button>${n.surum === G.surumId && !n.durum ? `<button class="sil" data-sil="${esc(n.id)}" aria-label="Notu sil">${CARPI}</button>` : ''}${n.durum === 'soru' && !n.yanit ? YANIT(n.id) : ''}</li>`;
}
const notSira = n => n.genel || n.t == null ? -1 : n.t;
function notlarBu() { return veri.notlar.filter(n => n.video === cur.id && (n.durak || gor) === gor && n.surum === G.surumId).sort((a, b) => notSira(a) - notSira(b)); }
""")

rep("const o = bul('onaylar', G.onay), ad = G.tip === 'kesim' ? 'Kesimleri onayla' : G.tip === 'ses' ? 'Seçimleri onayla' : 'Onayla';",
    "const o = bul('onaylar', G.onay), ad = G.tip === 'kesim' ? 'Kesimleri onayla' : G.tip === 'ses' ? 'Seçimleri onayla' : G.tip === 'tarz' ? 'Tarzı onayla' : 'Onayla';")
rep("  h += notlarBu().map(n => `<span class=\"nt\" style=\"left:${n.t / d * 100}%\"></span>`).join('');",
    "  h += notlarBu().filter(n => !n.genel && n.t != null).map(n => `<span class=\"nt\" style=\"left:${n.t / d * 100}%\"></span>`).join('');")

# ---------- ses: hızlı seçim ----------
rep("""function sesCiz() {
  const S = cur.ses, kilit = !!bul('onaylar', G.onay);
  $('#sFiltre').innerHTML = [['hepsi', 'Hepsi']].concat(Object.entries(S.gruplar)).map(([k, a]) => `<button class="d2 kucuk" data-filtre="${k}" aria-pressed="${sesFiltre === k}">${esc(a)}</button>`).join('');""",
r"""function sesCiz() {
  const S = cur.ses, kilit = !!bul('onaylar', G.onay);
  const hb = `<button class="d2 kucuk hsb" data-hs="${hizli ? 'bitir' : 'basla'}" ${kilit && !hizli ? 'disabled' : ''}>${hizli ? 'Listeye dön' : 'Hızlı seçim'}</button>`;
  $('#sFiltre').innerHTML = (hizli ? '' : [['hepsi', 'Hepsi']].concat(Object.entries(S.gruplar)).map(([k, a]) => `<button class="d2 kucuk" data-filtre="${k}" aria-pressed="${sesFiltre === k}">${esc(a)}</button>`).join('')) + hb;
  $('#sGruplar').classList.toggle('gizli', !!hizli); $('#sHizli').classList.toggle('gizli', !hizli);
  if (hizli) hsCiz(); else sesGruplar(S, kilit);
  const say = S.turler.filter(t => { const d = sesDoc(t.k); return d && d.secim; }).length;
  $('#sSay').textContent = say; $('#sToplam').textContent = `/ ${S.turler.length} tür seçildi`;
  kesCalDurum();
}
function sesGruplar(S, kilit) {""")
rep("""    return `<section class="sgrup"><div class="sgb"><h3>${esc(t.ad)}</h3><span>${t.n} yerde</span></div><p class="syer">${esc(t.yer)}</p>${pk}${mev}${adaylar}${d && d.not ? `<input class="snot" data-snot="${esc(t.k)}" value="${esc(d.not)}" placeholder="Not" aria-label="${esc(t.ad)} notu" ${kilit ? 'disabled' : ''}>` : (kilit ? '' : `<button class="notekle" data-notac="${esc(t.k)}">Not ekle</button>`)}</section>`;
  }).join('');
  const say = S.turler.filter(t => { const d = sesDoc(t.k); return d && d.secim; }).length;
  $('#sSay').textContent = say; $('#sToplam').textContent = `/ ${S.turler.length} tür seçildi`;
  kesCalDurum();
}""",
"""    return `<section class="sgrup"><div class="sgb"><h3>${esc(t.ad)}</h3><span>${t.n} yerde</span></div><p class="syer">${esc(t.yer)}</p>${pk}${mev}${adaylar}${d && d.not ? `<input class="snot" data-snot="${esc(t.k)}" value="${esc(d.not)}" placeholder="Not" aria-label="${esc(t.ad)} notu" ${kilit ? 'disabled' : ''}>` : (kilit ? '' : `<button class="notekle" data-notac="${esc(t.k)}">Not ekle</button>`)}</section>`;
  }).join('');
}""")

rep_arasi("// ---------- olaylar: inceleme ----------", "async function notGonder() {",
r"""// hızlı seçim: seçilmemiş türleri sırayla çalar; rakamla seçilir, R tekrar çalar, G geçer
function hsSecilmemis(k) { const d = sesDoc(k); return !(d && d.secim); }
function hsSonraki(k) {
  const l = cur.ses.turler.map(t => t.k), i = l.indexOf(k);
  for (let j = 1; j <= l.length; j++) { const x = l[(i + j) % l.length]; if (x !== k && hsSecilmemis(x) && !hizli.gecilen.has(x)) return x; }
  return null;
}
function hsSecenekler(t) {
  return [{ id: 'mevcut', ad: 'Videodaki', alt: t.mevcut.map(o => o.ad).join(', '), dosyalar: t.mevcut.map(o => o.dosya).filter(Boolean) }]
    .concat(t.aday.map((o, i) => ({ id: 'a' + i, ad: o.ad, alt: [o.kaynak, o.benzerlik, o.not].filter(Boolean).join(', '), dosyalar: o.dosya ? [o.dosya] : [] })));
}
function hsBasla() {
  if (!G || G.tip !== 'ses' || bul('onaylar', G.onay)) return;
  const ilk = cur.ses.turler.map(t => t.k).find(hsSecilmemis);
  hizli = { k: ilk || null, gecilen: new Set(), calanI: -1 };
  sesCiz(); if (hizli.k) hsCal();
}
function hsKapat() { hsDur(); hizli = null; }
function hsBitir() { hsKapat(); sesCiz(); }
function hsCiz() {
  const el = $('#sHizli'), t = cur.ses.turler.find(x => x.k === hizli.k);
  const kalan = cur.ses.turler.filter(x => hsSecilmemis(x.k)).length;
  if (!t) { el.innerHTML = `<div class="hsbos"><h3>${kalan ? 'Geçtiğin türler kaldı' : 'Seçilmemiş tür kalmadı'}</h3><p class="hsyer">${kalan ? kalan + ' türü geçtin; listeden de seçebilirsin.' : 'Seçimlerini sağdaki düğmeyle onaylayabilirsin.'}</p><button class="d2 kucuk" data-hs="bitir">Listeye dön</button></div>`; return; }
  const d = sesDoc(t.k), sc = d ? d.secim : null, ops = hsSecenekler(t), calmaz = ops.some(o => !o.dosyalar.length);
  el.innerHTML = `<div class="hsust"><h3>${esc(t.ad)}</h3><span>${kalan} tür kaldı</span></div><p class="hsyer">${esc(t.yer)}, ${t.n} yerde</p>` +
    (calmaz ? `<p class="snot2">Editör paketinin sesleri burada çalınmaz. <a href="${esc(cur.ses.eskiSayfa)}" target="_blank" rel="noopener noreferrer">Eski sayfada dinle</a></p>` : '') +
    ops.map((o, i) => `<button class="hsop${sc === o.id ? ' secili' : ''}${hizli.calanI === i ? ' calan' : ''}" data-hssec="${o.id}"><kbd>${i + 1}</kbd><span class="sad"><b>${esc(o.ad)}</b><small>${esc(o.alt)}</small></span><span class="setk">${o.dosyalar.length ? '' : 'Burada çalınmaz'}</span></button>`).join('') +
    `<div class="hsalt"><button class="d2 kucuk" data-hs="tekrar">${UC}Tekrar çal</button><button class="d2 kucuk" data-hs="gec">Geç</button></div><p class="hsipucu">Rakamla seç; R tekrar çalar, G geçer, Esc listeye döner.</p>`;
}
const bekle = ms => new Promise(r => setTimeout(r, ms));
function hsIsik(i) { if (hizli) hizli.calanI = i; $$('#sHizli .hsop').forEach((b, j) => b.classList.toggle('calan', j === i)); }
function hsDur() { hsJeton++; hsIsik(-1); if (!au.paused) au.pause(); }
function hsTek(src, jeton) {
  return new Promise(res => {
    let bitti = false, z = null;
    const son = () => { if (bitti) return; bitti = true; clearTimeout(z); ['ended', 'error', 'pause'].forEach(e => au.removeEventListener(e, son)); res(); };
    calan = { tur: 'hs', anah: src }; au.src = src;
    const p = au.play();
    ['ended', 'error', 'pause'].forEach(e => au.addEventListener(e, son));
    z = setTimeout(() => { if (jeton === hsJeton && !au.paused) au.pause(); son(); }, 4000);
    if (p && p.catch) p.catch(son);
  });
}
async function hsCal() {
  if (!hizli || !hizli.k) return;
  hsDur(); const jeton = hsJeton;
  const t = cur.ses.turler.find(x => x.k === hizli.k); if (!t) return;
  const ops = hsSecenekler(t);
  for (let i = 0; i < ops.length; i++) {
    if (!ops[i].dosyalar.length) continue;
    for (const f of ops[i].dosyalar) {
      if (jeton !== hsJeton) return;
      hsIsik(i); await hsTek(f, jeton);
      if (jeton !== hsJeton) return;
      await bekle(200);
    }
    await bekle(300);
  }
  if (jeton === hsJeton) hsIsik(-1);
}
async function hsSec(id) {
  if (!hizli || !hizli.k) return;
  const k = hizli.k; hsDur();
  await sesYaz(k, { secim: id });
  if (!hizli) return;
  hizli.k = hsSonraki(k); sesCiz(); if (hizli.k) hsCal();
}
function hsGec() { if (!hizli || !hizli.k) return; hsDur(); hizli.gecilen.add(hizli.k); hizli.k = hsSonraki(hizli.k); sesCiz(); if (hizli.k) hsCal(); }

// ---------- tarz durağı (shortlar) ----------
const tarzBul = id => VERI.tarzlar.find(x => x.id === id);
function tarzSecili() { const d = bul('tarz', cur.id); return G.secili || (d && d.tarz) || null; }
function tarzKilit() { return !!G.secili || !!(G.onay && bul('onaylar', G.onay)); }
function tarzCiz() {
  const sc = tarzSecili(), kilit = tarzKilit();
  const ust = [cur.sure, cur.kaynak ? cur.kaynak + ' videosundan' : ''].filter(Boolean).join(', ');
  $('#gTarz').innerHTML = `<div class="tust"><h2>${esc(cur.alt || cur.ad)}</h2><p>${esc(cur.ad)}${ust ? ', ' + esc(ust) : ''}</p></div><div class="tarzlar">` + VERI.tarzlar.map(t => {
    const on = sc === t.id, tOnay = t.onay ? bul('onaylar', t.onay) : null;
    const durum = t.onay ? (tOnay ? '<small>Önizleme onaylandı</small>' : '<small class="bek2">Önizleme onay bekliyor</small>') : '';
    return `<div class="tz${on ? ' on' : ''}"><div class="tzv"><video playsinline preload="none" poster="${esc(t.poster)}" src="${esc(t.ornek)}"></video><button class="tzo" aria-label="${esc(t.ad)} örneğini oynat ya da durdur">${UC}</button></div>` +
      `<div class="tzb"><b>${esc(t.ad)}, ${esc(t.alt)}</b>${G.oneri === t.id ? '<span class="chip">Önerim</span>' : ''}</div><p>${esc(t.satir)}</p><small>Örnek: ${esc(t.ornekAd)}</small>${durum}` +
      (t.onay ? `<button class="d2 kucuk" data-tarzonay="${t.id}" aria-pressed="${!!tOnay}">${tOnay ? 'Önizleme onayını geri al' : 'Önizlemeyi onayla'}</button>` : '') +
      `<button class="d2${on ? '' : ' birincil'}" data-tarz="${t.id}" aria-pressed="${on}" ${kilit ? 'disabled' : ''}>${on ? 'Seçildi' : 'Bu tarzla yap'}</button></div>`;
  }).join('') + '</div>';
  const o = tarzBul(G.oneri), s = tarzBul(sc);
  $('#sTarz').innerHTML = G.secili ? `<p class="tsag">Bu short ${esc(s ? s.ad + ', ' + s.alt : '')} ile yapıldı${G.tarih ? ', ' + esc(G.tarih) : ''}.</p>`
    : `${o ? `<div class="tsag"><span class="chip">Önerim</span><b>${esc(o.ad)}, ${esc(o.alt)}</b><p>${esc(G.neden || '')}</p></div>` : ''}<p class="tsag2">${s ? 'Seçimin: <b>' + esc(s.ad + ', ' + s.alt) + '</b>' : 'Seçmezsen önerimle onaylanır.'}</p>`;
}
function tarzSec(id) {
  if (tarzKilit()) return;
  const d = bul('tarz', cur.id);
  if (d && d.tarz === id) sil('tarz', cur.id); else yaz('tarz', cur.id, { short: cur.id, tarz: id, zaman: simdiISO() });
}

// ---------- durak bilgisi ve yol ----------
function yolHtml() {
  const li = ([d, ad], i) => {
    const s = durakDurum(cur, d), ic = `<span class="n">${i + 1}</span><span><b>${ad}</b><small>${esc(BILGI[d].o)}</small></span><span class="d ${s}">${DURUM_AD[s]}</span>`;
    return `<li class="${d === gor ? 'bu' : ''}">${cur.yerel ? `<div class="ys">${ic}</div>` : `<button class="ys" data-gor="${d}">${ic}</button>`}</li>`;
  };
  return `<h3 class="yolb">${cur.dikey ? 'Bu shortun yolu' : 'Bu videonun yolu'}</h3><ol class="yol">${durakSira(cur).map(li).join('')}</ol>${cur.dikey ? '' : '<p class="yolalt">Shortlar bu yolun yanında ayrı yürür: Kesit, Tarz, Pilot, Short.</p>'}`;
}
function bilgiCiz() {
  const b = BILGI[gor] || {}, s = durakDurum(cur, gor);
  const ek = gor === 'kesit' && cur.alt ? `<p class="bek">«${esc(cur.alt)}»${cur.sure ? ', ' + esc(cur.sure) : ''}${cur.kaynak ? ', ' + esc(cur.kaynak) + ' videosundan' : ''}</p>` : '';
  $('#gBilgi').innerHTML = `<div class="bilgi"><span class="bdur ${s}">${DURUM_AD[s]}</span><h2>${esc(DAD[gor] || gor)}</h2>${ek}<dl class="kim"><dt>Claude</dt><dd>${esc(b.c || '')}</dd><dt>Sen</dt><dd>${esc(b.s || '')}</dd>${b.k ? `<dt>Kilit</dt><dd>${esc(b.k)}</dd>` : ''}</dl></div>${yolHtml()}`;
}

// ---------- yeni video: ham durağı ----------
const MIK = [['var', 'Var'], ['yok', 'Yok'], ['bilinmiyor', 'Bilmiyorum']];
const SCR = [['yapistir', 'Yapıştır'], ['dosya', 'Dosya yükle'], ['klasorde', 'Klasörde'], ['yok', 'Yok']];
const RENK = [['yapildi', 'Yapıldı'], ['yapilmadi', 'Yapılmadı'], ['bilinmiyor', 'Bilmiyorum']];
const adBul = (l, k) => (l.find(([a]) => a === k) || [null, 'Bilmiyorum'])[1];
function yeniId(ad) {
  const tr = { 'ç': 'c', 'ğ': 'g', 'ı': 'i', 'ö': 'o', 'ş': 's', 'ü': 'u', 'â': 'a', 'î': 'i', 'û': 'u' };
  const kok = String(ad).toLocaleLowerCase('tr').replace(/[çğıöşüâîû]/g, c => tr[c]).normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40).replace(/-+$/, '') || 'video';
  const var2 = i => VIDEOS.some(x => x.id === i) || veri.yeni.some(x => x.id === i);
  let id = kok, n = 2; while (var2(id)) id = kok + '-' + n++;
  return id;
}
function yeniAc() {
  git('inceleme');
  sec({ id: '__yeni', ad: 'Yeni video', yerel: true, akis: 'ham', sende: ['ham'], varsayilan: 'ham', duraklar: { ham: { tip: 'ham', surum: 'Form', surumId: 'form' } } }, 'ham');
  const a = $('#fAd'); if (a) a.focus();
}
function hamCiz() {
  const y = cur.yerel ? null : bul('yeni', cur.id);
  if (cur.yerel || (hamDuzenle && y)) hamFormCiz(y); else hamOzetCiz(y);
}
function hamFormCiz(y) {
  const sc = y && y.script || {};
  hamForm = { mikrofon: y ? y.mikrofon : null, scriptTur: sc.tur || null, scriptMetin: sc.metin || '', dosya: sc.dosya || null, renk: y ? y.renk : null, renkNot: y ? y.renkNot || '' : '' };
  const seg = (alan, l) => `<div class="secim" role="group">${l.map(([k, a]) => `<button type="button" class="d2 kucuk" data-alan="${alan}" data-deger="${k}" aria-pressed="${hamForm[alan] === k}">${a}</button>`).join('')}</div>`;
  $('#gHam').innerHTML = `<form class="form" id="hamForm" autocomplete="off" novalidate>
<div><h2 class="fb">${y ? 'Yeni videoyu düzenle' : 'Yeni video'}</h2><p class="fa">Önce ham dosyalar; sonra video duraklardan sırayla geçer.</p></div>
<div class="alan"><label for="fAd">Videonun adı</label><input id="fAd" value="${esc(y ? y.ad : '')}" placeholder="Örn. Claude ile içerik ajansı"></div>
<div class="alan"><label for="fYer">Ham dosyalar nerede</label><input id="fYer" value="${esc(y ? y.yer || '' : '')}" placeholder="Örn. Masaüstü, 28 Kasım çekim klasörü"><small>Boş bırakırsan ContentOS'ta videonun kaynak klasörünü açarım, dosyaları oraya koyarsın. Dosyalar taşınmaz, yerinde okunur.</small></div>
<div class="alan"><span class="lb2">Ayrı mikrofon kaydı</span>${seg('mikrofon', MIK)}</div>
<div class="alan"><span class="lb2">Script</span>${seg('scriptTur', SCR)}<div id="fScriptAlan"></div></div>
<div class="alan"><span class="lb2">Renk ayarı</span>${seg('renk', RENK)}<div id="fRenkAlan"></div></div>
<div class="alan"><label for="fHedef">Hedef süre</label><input id="fHedef" value="${esc(y ? y.hedef || '' : '')}" placeholder="Örn. 20 dk"></div>
<div class="alan"><label for="fNot">Not</label><textarea id="fNot" rows="3" placeholder="Claude'un bilmesi gereken başka bir şey">${esc(y ? y.not || '' : '')}</textarea></div>
<p class="uyari" id="fUyari" role="status"></p>
<div class="fdug"><button type="submit" class="d2 birincil">${y ? 'Kaydet' : 'Videoyu aç'}</button>${y ? '<button type="button" class="d2" data-ham="vazgec">Vazgeç</button>' : ''}</div>
</form>${yolHtml()}`;
  hamAlt('scriptTur'); hamAlt('renk');
}
function hamAlt(alan) {
  if (alan === 'scriptTur') {
    const st = hamForm.scriptTur, el = $('#fScriptAlan'); if (!el) return;
    el.innerHTML = st === 'yapistir' ? `<textarea id="fScript" rows="6" placeholder="Scripti buraya yapıştır" aria-label="Script">${esc(hamForm.scriptMetin)}</textarea>`
      : st === 'dosya' ? `<div class="fdosya"><button type="button" class="d2 kucuk" data-ham="dosya">${DROP}Dosya seç</button><span id="fDosyaAd">${hamForm.dosya ? esc(hamForm.dosya.ad) : 'Seçilmedi'}</span></div>`
      : st === 'klasorde' ? '<small>Script ham dosyaların yanında; oradan okurum.</small>' : '';
  } else if (alan === 'renk') {
    const el = $('#fRenkAlan'); if (!el) return;
    el.innerHTML = hamForm.renk === 'yapildi' ? `<input id="fRenkNot" value="${esc(hamForm.renkNot)}" placeholder="Kim, neyle? Örn. Berk, DaVinci" aria-label="Renk ayarını kim, neyle yaptı">` : '';
  }
}
async function hamGonder(e) {
  e.preventDefault();
  const ad = $('#fAd').value.trim();
  if (!ad) { $('#fUyari').textContent = 'Videonun adını yaz.'; $('#fAd').focus(); return; }
  const y = cur.yerel ? null : bul('yeni', cur.id), id = y ? y.id : yeniId(ad);
  const script = { tur: hamForm.scriptTur || 'bilinmiyor' };
  if (script.tur === 'yapistir') script.metin = hamForm.scriptMetin.trim();
  if (script.tur === 'dosya' && hamForm.dosya) script.dosya = hamForm.dosya;
  const govde = temiz({ ad, yer: $('#fYer').value.trim(), mikrofon: hamForm.mikrofon || 'bilinmiyor', script, renk: hamForm.renk || 'bilinmiyor',
    renkNot: hamForm.renk === 'yapildi' ? hamForm.renkNot.trim() : '', hedef: $('#fHedef').value.trim(), not: $('#fNot').value.trim(), zaman: simdiISO() });
  hamDuzenle = false; hamForm = null;
  await yaz('yeni', id, govde);
  sec(vbul(id), 'ham');
}
async function hamDosyaAl(f) {
  if (!f || !hamForm) return;
  const u = $('#fUyari');
  if (f.size > 20 * 1024 * 1024) { u.textContent = 'Dosya 20 MB’tan büyük; klasöre koyup Klasörde’yi seç.'; return; }
  if (!assets) { u.textContent = 'Yükleme şu an çalışmıyor; scripti yapıştır ya da klasöre koy.'; return; }
  $('#fDosyaAd').textContent = 'Yükleniyor…';
  try { const a = await assets.upload(f); hamForm.dosya = { url: a.url, id: a.id, ad: f.name }; $('#fDosyaAd').textContent = f.name; u.textContent = ''; }
  catch (err) { $('#fDosyaAd').textContent = 'Yüklenemedi'; }
}
const scriptYazi = s => !s ? 'Bilmiyorum' : s.tur === 'yapistir' ? `Yapıştırıldı, ${String(s.metin || '').split(/\s+/).filter(Boolean).length} kelime` : s.tur === 'dosya' ? (s.dosya ? 'Dosya: ' + s.dosya.ad : 'Dosya seçilmedi') : s.tur === 'klasorde' ? 'Ham dosyaların yanında' : s.tur === 'yok' ? 'Yok' : 'Bilmiyorum';
function hamOzetCiz(y) {
  const h = G || {}, islendi = !cur.taslak;
  let html = `<div class="bilgi"><span class="bdur ${islendi ? 'gecti' : 'simdi'}">${islendi ? 'Claude baktı' : 'Claude bakacak'}</span><h2>${esc(cur.ad)}</h2>`;
  if (!islendi) html += `<p class="bek">Sohbete devam yazınca dosyalara bakarım, kaydı açarım ve ham kesime geçerim.</p>`;
  if (h.mesaj) html += `<p class="bek">${esc(h.mesaj)}</p>`;
  if (h.dosyalar && h.dosyalar.length) html += `<ul class="dosyalar">${h.dosyalar.map(f => `<li><span class="chip gri">${esc(f.tur || '')}</span><span><b>${esc(f.ad || '')}</b>${f.bilgi ? `<small>${esc(f.bilgi)}</small>` : ''}</span></li>`).join('')}</ul>`;
  if (y) {
    const satir = [['Ham dosyalar', y.yer || `ContentOS, videolar, ${cur.id}, kaynak (ben açarım)`], ['Mikrofon', adBul(MIK, y.mikrofon)], ['Script', scriptYazi(y.script)],
      ['Renk ayarı', adBul(RENK, y.renk) + (y.renkNot ? ', ' + y.renkNot : '')], ['Hedef süre', y.hedef || 'Yazılmadı'], ['Not', y.not || 'Yok']];
    html += `<dl class="kim genis">${satir.map(([a, b]) => `<dt>${a}</dt><dd>${esc(b)}</dd>`).join('')}</dl>`;
    if (!islendi) html += `<div class="fdug" style="margin-top:20px"><button class="d2" data-ham="duzenle">Düzenle</button><button class="d2" data-ham="sil">Sil</button></div>`;
  }
  $('#gHam').innerHTML = html + '</div>' + yolHtml();
}

// ---------- Claude'a gidecek ----------
const KUTU_KOL = ['notlar', 'onaylar', 'kararlar', 'malzeme', 'harita', 'kesim', 'ses', 'tarz', 'yeni', 'referanslar'];
const KOL_AD = { notlar: 'not', onaylar: 'onay', kararlar: 'karar', malzeme: 'malzeme', harita: 'harita onayı', kesim: 'kesim seçimi', ses: 'ses seçimi', tarz: 'tarz seçimi', yeni: 'yeni video', referanslar: 'referans' };
const KOL_DURAK = { tarz: 'tarz', ses: 'ses', kesim: 'kesim', harita: 'harita', yeni: 'ham' };
const zd = s => { const n = Date.parse(s || ''); return isFinite(n) ? n : 0; };
function gidecekler() {
  const son = KONTROL && KONTROL.son ? zd(KONTROL.son) : 0, l = [];
  for (const kol of KUTU_KOL) for (const d of veri[kol]) {
    const z = Math.max(zd(d.zaman), zd(d.yanitZaman), zd(d.tarih), zd(d.kararZaman));
    if (z > son) l.push({ kol, d, cevap: kol === 'notlar' && zd(d.yanitZaman) > son && zd(d.zaman) <= son });
  }
  return l;
}
function sorular() { return veri.notlar.filter(n => n.durum === 'soru' && !n.yanit); }
function kutuHedef(it) {
  const d = it.d;
  if (it.kol === 'referanslar') return 'marka';
  if (it.kol === 'yeni') return d.id;
  if (it.kol === 'tarz') return d.short;
  return d.video || '?';
}
function hedefAd(h) {
  if (h === 'marka') return 'Marka';
  if (h === 'tarz2') return 'Shortlar, Tarz 2 önizlemesi';
  const x = vbul(h); if (x) return x.dikey && x.alt ? x.no + ' ' + x.alt : x.ad;
  const y = bul('yeni', h); return y ? y.ad : h;
}
const tarihYaz = s => { const d = new Date(s); return isNaN(d) ? String(s) : d.toLocaleString('tr-TR', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' }); };
function kutuCiz() {
  const b = $('#kutuBtn'); if (!b) return;
  const g = kontrolGeldi ? gidecekler() : [], s = sorular();
  b.classList.toggle('dolu', g.length > 0);
  $('#kutuSay').textContent = kontrolGeldi ? g.length : '';
  $('#kutuSay').classList.toggle('gizli', !kontrolGeldi);
  $('#kutuSoru').textContent = s.length + ' soru'; $('#kutuSoru').classList.toggle('gizli', !s.length);
  b.setAttribute('aria-label', `Claude'a gidecek: ${g.length}${s.length ? `, ${s.length} sorum var` : ''}`);
  if (!$('#kpop').classList.contains('gizli')) kpopCiz();
}
function kpopCiz() {
  const g = kontrolGeldi ? gidecekler() : [], s = sorular(), grup = new Map();
  for (const it of g) {
    const h = kutuHedef(it); if (!grup.has(h)) grup.set(h, { say: new Map(), durak: it.d.durak || KOL_DURAK[it.kol] || '' });
    const r = grup.get(h), ad = it.cevap ? 'cevap' : KOL_AD[it.kol]; r.say.set(ad, (r.say.get(ad) || 0) + 1);
  }
  let h = '';
  if (s.length) h += `<section><h3>Sana sorum var</h3><ul>${s.map(n => `<li class="ksoru"><button class="ne" data-kutugit="${esc(n.video)}" data-durak="${esc(n.durak || '')}">${esc(hedefAd(n.video))}, ${esc(DAD[n.durak] || n.durak || '')}${n.genel || n.t == null ? '' : ', ' + kisa(n.t)}</button><span class="not">Notun: ${esc(n.metin || '')}</span><span class="q">${esc(n.cevap || '')}</span>${YANIT(n.id)}</li>`).join('')}</ul></section>`;
  h += `<section><h3>Claude'a gidecek</h3>`;
  h += grup.size
    ? `<ul>${Array.from(grup.entries()).map(([k, r]) => `<li><button class="kgrup" data-kutugit="${esc(k)}" data-durak="${esc(r.durak)}"><b>${esc(hedefAd(k))}</b><span>${Array.from(r.say.entries()).map(([a, n]) => n + ' ' + a).join(', ')}</span></button></li>`).join('')}</ul><p>Hazır olunca sohbete devam yaz; hepsine birlikte bakarım.</p>`
    : `<p>${kontrolGeldi ? 'Yeni bir şey yok. Not, seçim ya da onay bıraktığında burada görünür.' : 'Pano kaydı yükleniyor.'}</p>`;
  h += '</section>';
  if (KONTROL && KONTROL.son) h += `<section><p class="son">Son bakışım: ${esc(tarihYaz(KONTROL.son))}</p>${KONTROL.ozet ? `<p>${esc(KONTROL.ozet)}</p>` : ''}</section>`;
  $('#kpop').innerHTML = h;
}
function kpopAc(ac) { $('#kpop').classList.toggle('gizli', !ac); $('#kutuBtn').setAttribute('aria-expanded', String(ac)); if (ac) kpopCiz(); }
function kutuGit(h, durak) {
  kpopAc(false);
  if (h === 'marka') { git('marka'); return; }
  git('inceleme');
  if (h === 'tarz2') { const x = vbul('short-04') || VIDEOS.find(v => v.dikey && v.duraklar && v.duraklar.tarz && v.duraklar.tarz.oneri); if (x) sec(x, 'tarz'); return; }
  const x = vbul(h); if (x) sec(x, durak || undefined);
}
async function yanitGonder(id, metin) {
  const n = bul('notlar', id), m = String(metin || '').trim(); if (!n || !m) return;
  const { id: _i, ...g } = n;
  await yaz('notlar', id, Object.assign(g, { yanit: m, yanitZaman: simdiISO() }));
}

// ---------- not: bu ana ya da genel ----------
function notAnCiz() {
  const zamanli = G && (G.tip === 'oynatici' || G.tip === 'kesim');
  if (!zamanli) genelNot = true;
  $('#notTc').classList.toggle('gizli', !zamanli);
  $('#notTc').setAttribute('aria-pressed', String(!genelNot)); $('#notGenel').setAttribute('aria-pressed', String(genelNot));
  $('#notMetin').placeholder = genelNot ? 'Genel not yaz' : 'Bu ana not yaz';
}

// ---------- olaylar: inceleme ----------
""")

rep_arasi("async function notGonder() {", "async function dosyaAl(eksikId, f) {",
r"""async function notGonder() {
  const metin = $('#notMetin').value.trim();
  if (!metin && !cizgiler.length) { $('#notMetin').focus(); return; }
  if (dikte && dikteAcik) { try { await dikte.stop(); } catch (e) {} }
  const govde = { video: cur.id, surum: G.surumId || '-', durak: gor, metin, zaman: simdiISO() };
  if (genelNot) govde.genel = true;
  else {
    govde.t = +(notT != null ? notT : simdi()).toFixed(2);
    if (cizgiler.length) govde.cizim = cizgiler.map(st => st.filter((_, i) => i % 2 === 0 || i === st.length - 1)).map(st => st.map(p => p.join(','))).map(st => st.join(' '));
  }
  const id = 'n' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
  $('#notMetin').value = ''; taban = ''; cizgiler = []; notT = null; kalemKapat(); ciz(); guncelle();
  await yaz('notlar', id, govde);
}
""")

# ---------- olay bağları ----------
rep("$('#liste').addEventListener('click', e => { const b = e.target.closest('.vid'); if (b) sec(vbul(b.dataset.id)); });",
    "$('#liste').addEventListener('click', e => { if (e.target.closest('#yeniBtn')) { yeniAc(); return; } const b = e.target.closest('.vid'); if (b) sec(vbul(b.dataset.id)); });")
rep("if (kalem) { v.pause(); if (notT == null) notT = v.currentTime; gosterilen = null; ciz(); guncelle(); } });",
    "if (kalem) { genelNot = false; notAnCiz(); v.pause(); if (notT == null) notT = v.currentTime; gosterilen = null; ciz(); guncelle(); } });")
rep("metin.addEventListener('focus', () => { if (notT == null) { notT = simdi(); if (oynatici()) v.pause(); guncelle(); } });",
    "metin.addEventListener('focus', () => { if (!genelNot && notT == null) { notT = simdi(); if (oynatici()) v.pause(); guncelle(); } });")
rep("  if (notT == null) { notT = simdi(); if (oynatici()) v.pause(); }\n  dikte.start()",
    "  if (!genelNot && notT == null) { notT = simdi(); if (oynatici()) v.pause(); }\n  dikte.start()")
rep("  const n = bul('notlar', g.dataset.not); if (!n) return;\n",
    "  const n = bul('notlar', g.dataset.not); if (!n || n.genel || n.t == null) return;\n")
rep("  if (G.tip === 'ses') govde.secim = Object.fromEntries(",
    "  if (G.tip === 'tarz') govde.secim = tarzSecili() || G.oneri;\n  if (G.tip === 'ses') govde.secim = Object.fromEntries(")
rep("$('#sFiltre').addEventListener('click', e => { const b = e.target.closest('[data-filtre]'); if (b) { sesFiltre = b.dataset.filtre; sesCiz(); $('#sGruplar').scrollTop = 0; } });",
    "$('#sFiltre').addEventListener('click', e => { const h = e.target.closest('[data-hs]'); if (h) { if (h.dataset.hs === 'basla') hsBasla(); else hsBitir(); return; } const b = e.target.closest('[data-filtre]'); if (b) { sesFiltre = b.dataset.filtre; sesCiz(); $('#sGruplar').scrollTop = 0; } });")

rep_arasi("document.addEventListener('keydown', e => {", "// ---------- Marka ----------",
r"""document.addEventListener('keydown', e => {
  const t = e.target;
  if (e.key === 'Escape' && !$('#kpop').classList.contains('gizli')) { kpopAc(false); $('#kutuBtn').focus(); return; }
  if (t.matches('textarea, input')) return;
  if ($('#ek-inceleme').classList.contains('gizli')) return;
  if (hizli && G && G.tip === 'ses') {
    const tt = cur.ses.turler.find(x => x.k === hizli.k), k = e.key.toLocaleLowerCase('tr');
    if (/^[1-9]$/.test(e.key)) { const o = tt && hsSecenekler(tt)[+e.key - 1]; if (o) { e.preventDefault(); hsSec(o.id); } return; }
    if (k === 'r') { e.preventDefault(); hsCal(); return; }
    if (k === 'g') { e.preventDefault(); hsGec(); return; }
    if (e.key === 'Escape') { e.preventDefault(); hsBitir(); return; }
  }
  if (t.closest('button,[role=slider],[role=button]')) return;
  if (!oynatici()) return;
  if (e.key === ' ') { e.preventDefault(); oynatDurdur(); }
  else if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); v.currentTime = Math.max(0, v.currentTime + (e.key === 'ArrowRight' ? 5 : -5)); }
  else if (e.key === '.' || e.key === ',') { v.pause(); v.currentTime = Math.max(0, v.currentTime + (e.key === '.' ? 1 : -1) / FPS); }
});

// ---------- olaylar: Claude'a gidecek, genel not, tarz, yeni video, hızlı seçim ----------
$('#kutuBtn').addEventListener('click', e => { e.stopPropagation(); kpopAc($('#kpop').classList.contains('gizli')); });
document.addEventListener('click', e => { if (!$('#kpop').classList.contains('gizli') && !e.target.closest('#kpop, #kutuBtn')) kpopAc(false); });
$('#kpop').addEventListener('click', e => { const g = e.target.closest('[data-kutugit]'); if (g) kutuGit(g.dataset.kutugit, g.dataset.durak); });
document.addEventListener('submit', e => {
  const f = e.target.closest && e.target.closest('form.yanit'); if (!f) return;
  e.preventDefault(); const i = f.querySelector('input');
  if (i.value.trim()) yanitGonder(f.dataset.yanit, i.value); else i.focus();
});
$('#notTc').addEventListener('click', () => { genelNot = false; if (notT == null) { notT = simdi(); if (oynatici()) v.pause(); } notAnCiz(); guncelle(); });
$('#notGenel').addEventListener('click', () => { genelNot = true; notT = null; kalemKapat(); cizgiler = []; ciz(); notAnCiz(); guncelle(); });
$('#gTarz').addEventListener('click', e => {
  const s = e.target.closest('[data-tarz]'); if (s) { if (!s.disabled) tarzSec(s.dataset.tarz); return; }
  const o = e.target.closest('[data-tarzonay]');
  if (o) { const t = tarzBul(o.dataset.tarzonay); if (t && t.onay) { if (bul('onaylar', t.onay)) sil('onaylar', t.onay); else yaz('onaylar', t.onay, { video: 'tarz2', durak: 'onizleme', surum: t.onay.split('__').pop(), tarz: t.id, zaman: simdiISO() }); } return; }
  const z = e.target.closest('.tzv');
  if (z) { const vd = z.querySelector('video'); $$('#gTarz video').forEach(x => { if (x !== vd && !x.paused) x.pause(); }); if (vd.paused) { vd.muted = false; const p = vd.play(); if (p && p.catch) p.catch(() => {}); } else vd.pause(); }
});
$('#gTarz').addEventListener('play', e => { const z = e.target.closest && e.target.closest('.tzv'); if (z) z.classList.add('cal'); }, true);
$('#gTarz').addEventListener('pause', e => { const z = e.target.closest && e.target.closest('.tzv'); if (z) z.classList.remove('cal'); }, true);
['#gHam', '#gBilgi'].forEach(q => $(q).addEventListener('click', e => { const y = e.target.closest('button.ys[data-gor]'); if (y) sec(cur, y.dataset.gor); }));
$('#gHam').addEventListener('click', e => {
  const s = e.target.closest('[data-alan]');
  if (s && hamForm) { const al = s.dataset.alan, dg = s.dataset.deger; hamForm[al] = hamForm[al] === dg ? null : dg; $$(`#gHam [data-alan="${al}"]`).forEach(b => b.setAttribute('aria-pressed', String(b.dataset.deger === hamForm[al]))); hamAlt(al); return; }
  const h = e.target.closest('[data-ham]'); if (!h) return;
  const a = h.dataset.ham;
  if (a === 'dosya') { const i = $('#hamDosya'); i.value = ''; i.click(); }
  else if (a === 'duzenle') { hamDuzenle = true; hamCiz(); const f = $('#fAd'); if (f) f.focus(); }
  else if (a === 'vazgec') { hamDuzenle = false; hamForm = null; hamCiz(); }
  else if (a === 'sil') { if (h.dataset.emin) sil('yeni', cur.id); else { h.dataset.emin = '1'; h.textContent = 'Silmek için bir daha bas'; } }
});
$('#gHam').addEventListener('input', e => { if (!hamForm) return; if (e.target.id === 'fScript') hamForm.scriptMetin = e.target.value; else if (e.target.id === 'fRenkNot') hamForm.renkNot = e.target.value; });
$('#gHam').addEventListener('submit', e => { if (e.target.id === 'hamForm') hamGonder(e); });
$('#hamDosya').addEventListener('change', e => hamDosyaAl(e.target.files[0]));
$('#sHizli').addEventListener('click', e => {
  const s = e.target.closest('[data-hssec]'); if (s) { hsSec(s.dataset.hssec); return; }
  const h = e.target.closest('[data-hs]'); if (!h) return;
  if (h.dataset.hs === 'tekrar') hsCal(); else if (h.dataset.hs === 'gec') hsGec(); else if (h.dataset.hs === 'bitir') hsBitir();
});

""")

rep("  db.collection('marka').onSnapshot(s => { MARKA_DB = al(s); markaCiz(); }, () => {});",
    "  db.collection('marka').onSnapshot(s => { MARKA_DB = al(s); markaCiz(); }, () => {});\n  db.collection('pano').onSnapshot(s => { KONTROL = al(s).find(x => x.id === 'kontrol') || null; kontrolGeldi = true; kutuCiz(); }, () => {});")
rep("""window.__pano = { veri, yenile, durum: () => ({ video: cur.id, gor }), canli: canliVideolar };
sec(cur); markaCiz(); refCiz(); goster(location.hash.slice(1));""",
"""window.__pano = { veri, yenile, durum: () => ({ video: cur.id, gor, tip: G && G.tip }), canli: canliVideolar, kontrol: k => { KONTROL = k; kontrolGeldi = true; kutuCiz(); }, git: (id, d) => sec(vbul(id), d), hizli: () => hizli && { k: hizli.k } };
sec(cur); markaCiz(); refCiz(); kutuCiz(); goster(location.hash.slice(1));""")

open(P, 'w', encoding='utf-8').write(s)
print('js tamam', len(s))
