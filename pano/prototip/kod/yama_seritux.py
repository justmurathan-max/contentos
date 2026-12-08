"""Shorts bölümünün uzun video şeridi, kullanım iyileştirmesi (23 Kas; Murathan panodan: "bu barı daha ux olarak iyileştir").
Sıra: yama_shorts.py, yama_pgyukle.py, yama_shortlong.py, bu dosya, sonra kur.py. Prototip klasöründe çalışır, ../sablon.html'i değiştirir.
- Bölümler şeritte bant: sırayla açık ve koyu, adı bandın üstünde; üzerine gelince bant ve adı aydınlanır.
- Adayın üzerine gelince kart: numara, başlık, ilk cümle, aralık, süre, bölüm, durum, tarz önerisi (klavyeyle odakta da).
- Boş yerde imleç: zaman ve bölüm. Boş yere tıklayınca küçük pencere: "Buradan aralık seç" Yeni kesit ekranını o anda açar (script oraya kayar).
- Üst üste binen aralıklar alt şeride iner (en çok üç). Dar ekranda şerit dakikada en az 34 px, yana kayar; seçili aday görünür yere gelir.
- Oklar, Home ve End adaylar arasında gezdirir. Açıklamada durumların sayısı ve ipucu.
"""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
s = open('sablon.html', encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)

# ---------- CSS ----------
i = s.index('.sh-serit{padding:22px 0 0}')
son_satir = '.sh-lej i.d-secili{background:var(--kirD);border-color:var(--kir)}'
j = s.index(son_satir, i) + len(son_satir)
assert s.count('.sh-serit{padding:22px 0 0}') == 1 and s[j] == '\n' and j - i < 4000
s = s[:i] + r'''.sh-serit{position:relative;padding:0}
.sh-kay{overflow-x:auto;overflow-y:hidden;padding:24px 0;scrollbar-width:thin}
.sh-cub{position:relative;border-radius:8px;background:var(--yuz2)}
.sh-cub.sec{cursor:crosshair}
.sh-bnd{position:absolute;top:0;bottom:0;border-left:1px solid var(--c3);transition:background .15s}
.sh-bnd.ilk{border-left:0;border-radius:8px 0 0 8px}.sh-bnd.son{border-radius:0 8px 8px 0}.sh-bnd.ilk.son{border-radius:8px}
.sh-bnd.cift{background:rgba(255,255,255,.028)}
.sh-bnd.ust{background:rgba(255,255,255,.065)}
.sh-bnd .ad{position:absolute;top:-21px;left:6px;max-width:calc(100% - 10px);font-size:12px;line-height:14px;color:var(--ink2);opacity:.72;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;pointer-events:none;transition:color .15s}
.sh-bnd.ilk .ad{left:2px}
.sh-bnd.ust .ad{color:var(--ink);opacity:1}
.sh-dalga{position:absolute;left:0;top:7px;width:100%;height:calc(100% - 14px);pointer-events:none}
.sh-dalga path{fill:rgba(255,255,255,.085)}
.sh-secbant{position:absolute;top:0;bottom:0;background:rgba(224,5,0,.13);border-left:1px solid rgba(253,45,45,.55);border-right:1px solid rgba(253,45,45,.55);pointer-events:none}
.sh-blok{position:absolute;height:34px;min-width:24px;padding:0 2px;margin-left:1px;border:1.5px solid rgba(255,255,255,.5);border-radius:7px;background:rgba(20,19,17,.82);display:grid;place-items:center;overflow:hidden;font-size:12px;font-weight:700;color:var(--ink);cursor:pointer;z-index:1;transition:background .15s,border-color .15s,transform .15s,opacity .15s}
.sh-blok:hover,.sh-blok:focus-visible{border-color:var(--ink);color:var(--ink);transform:translateY(-2px);outline:none;z-index:4}
.sh-blok.d-sonra{border-style:dashed}
.sh-blok.d-onay{background:var(--ink2);border-color:var(--ink2);color:#111}
.sh-blok.d-short{background:var(--c4);border-color:var(--c4);color:var(--ink)}
.sh-blok.d-ele{opacity:.3}.sh-blok.d-ele:hover,.sh-blok.d-ele:focus-visible{opacity:.75}
.sh-blok.d-secili{background:var(--kirD);border-color:var(--kir);color:#fff;opacity:1;z-index:3;box-shadow:0 0 0 3px rgba(224,5,0,.28)}
.sh-cub .oynb{position:absolute;top:-3px;bottom:-3px;width:2px;margin-left:-1px;background:var(--ink);pointer-events:none;z-index:5}
.sh-imlec,.sh-pin{position:absolute;top:-4px;bottom:-4px;width:1px;background:var(--ink2);pointer-events:none;z-index:5}
.sh-pin{width:2px;margin-left:-1px;background:var(--kir)}
.sh-ket{position:absolute;bottom:-18px;font-size:10px;color:var(--sis);transform:translateX(-50%);white-space:nowrap;pointer-events:none}
.sh-ket.ilk{transform:none}.sh-ket.son{transform:translateX(-100%)}
.sh-ipucu{position:absolute;z-index:20;width:max-content;max-width:300px;padding:10px 12px;border:1px solid var(--c3);border-radius:8px;background:var(--sec);box-shadow:0 8px 24px rgba(0,0,0,.55);transform:translate(-50%,-100%);pointer-events:none;display:flex;flex-direction:column;gap:4px}
.sh-ipucu.alt{transform:translate(-50%,0)}
.sh-ipucu .ust{display:flex;align-items:center;gap:8px}
.sh-ipucu .no{flex:none;min-width:22px;height:22px;padding:0 5px;border-radius:11px;display:grid;place-items:center;background:var(--c2);font-size:11px;font-weight:700;color:var(--ink2)}
.sh-ipucu b{font-size:13px;line-height:1.3;color:var(--ink)}
.sh-ipucu .ilk{font-size:12px;line-height:1.4;color:var(--sol);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.sh-ipucu .z{font-size:11px;color:var(--ink2)}
.sh-ipucu .soz{max-width:280px;font-size:12px;line-height:1.45;color:var(--sol)}.sh-ipucu .soz b{color:var(--ink);font-weight:600}
.sh-ipucu .alt{display:flex;gap:4px 10px;flex-wrap:wrap;font-size:11px;color:var(--sol)}
.sh-ipucu .dr{font-weight:600}.sh-ipucu .dr.d-bekliyor{color:var(--kir)}
.sh-pop{position:absolute;z-index:21;display:flex;align-items:center;gap:10px;padding:6px 6px 6px 12px;border:1px solid var(--c3);border-radius:8px;background:var(--sec);box-shadow:0 8px 24px rgba(0,0,0,.55);transform:translateX(-50%);white-space:nowrap}
.sh-pop .z{font-size:12px;color:var(--ink2)}.sh-pop .z b{color:var(--ink)}
.sh-pop .kapat{width:28px;height:28px;border:0;border-radius:6px;background:none;color:var(--sol);font-size:18px;line-height:1;cursor:pointer}
.sh-pop .kapat:hover{background:var(--c2);color:var(--ink)}
.sh-lej{display:flex;align-items:center;gap:6px 16px;flex-wrap:wrap;margin-top:2px;font-size:11px;color:var(--sol)}
.sh-lej span{display:inline-flex;align-items:center;gap:6px}
.sh-lej span b{font-weight:600;color:var(--ink2)}
.sh-lej i{display:inline-block;width:16px;height:10px;border-radius:2px;border:1.5px solid var(--sol)}
.sh-lej i.d-sonra{border-style:dashed}.sh-lej i.d-onay{background:var(--ink2);border-color:var(--ink2)}.sh-lej i.d-short{background:var(--c4);border-color:var(--c4)}.sh-lej i.d-ele{opacity:.3}.sh-lej i.d-secili{background:var(--kirD);border-color:var(--kir)}
.sh-lej .ipc{margin-left:auto;color:var(--sis)}
.kst-metin .kw.isik{background:rgba(253,45,45,.28);border-radius:3px;box-shadow:0 0 0 2px rgba(253,45,45,.28)}''' + s[j:]
rep('.sh-oyn{height:62vh}.sh-bol span{display:none}', '.sh-oyn{height:62vh}')

# ---------- Yeni kesit ekranı: şeritten gelen anda açılır ----------
rep('let kst = null, kstTut = null;', 'let kst = null, kstTut = null, kstIlkT = null;   // kstIlkT: Shorts şeridinden "Buradan aralık seç" (23 Kas)')
rep('''  kv.currentTime = kst.yeni ? 0 : kst.bas;
  kstSagCiz();
}''', '''  const ilkT = kst.yeni && kstIlkT != null ? kstIlkT : null; kstIlkT = null;
  kv.currentTime = kst.yeni ? (ilkT || 0) : kst.bas;
  kstSagCiz();
  if (ilkT != null) {   // bölüm hash değişince açılır: kelime görünür olunca oraya kaydır
    const i = ana.dokum.findIndex(w => w[1] >= ilkT - 0.05); let n = 0;
    const kay = () => { const e = i >= 0 ? $(`#kstMetin [data-kw="${i}"]`) : null; if (!e) return; if (!e.offsetParent && n++ < 20) { setTimeout(kay, 50); return; } e.scrollIntoView({ block: 'center' }); e.classList.add('isik'); setTimeout(() => e.classList.remove('isik'), 2400); };
    kay();
  }
}''')

# ---------- Şerit ----------
i = s.index('function shSeritCiz(x, A) {')
j = s.index('\n}\nfunction shAdayCiz(A) {', i) + 3
s = s[:i] + r'''// uzun video şeridi (23 Kas, kullanım iyileştirmesi): bölüm bantları, aday kartı, boş yerde zaman ve "Buradan aralık seç", şeritler, dar ekranda kayma, oklar
const SH_PXDK = 34;   // dakika başına en az genişlik (px); dar ekranda şerit yana kayar, bloklar üst üste binmez
let shT = 0, shKaySec = null, shOdak = false, shUcB = null, shRzT = null;
const shDad = a => a.durum === 'short' ? shShortDurum(a.v) : a.durum === 'acildi' ? 'Short ' + shNo(a.k.short) + ' açıldı' : SH_DAD[a.durum];
function shBolI(x, t) { const B = (x && x.shBolum) || []; let i = -1; B.forEach((b, j) => { if (b.t <= t + 0.01) i = j; }); return i; }
const shBolAd = (x, t) => { const i = shBolI(x, t); return i >= 0 ? x.shBolum[i].ad : ''; };
function shSeritCiz(x, A) {
  const T = shSure(x) || Math.max(60, ...A.map(a => a.son)), p = t => (t / T * 100).toFixed(3) + '%';
  const kap = $('#shSerit'), eski = $('#shKay'), sl = eski ? eski.scrollLeft : 0;
  const Wm = Math.round(T / 60 * SH_PXDK), W = Math.max((kap && kap.clientWidth) || 0, Wm);
  const B = x.shBolum || [], secilir = !!(x.dokum && x.vekil916);
  let h = '';
  B.forEach((b, i) => {
    const e = i + 1 < B.length ? B[i + 1].t : T;
    h += `<div class="sh-bnd${i % 2 ? ' cift' : ''}${i === 0 && b.t < 1 ? ' ilk' : ''}${i === B.length - 1 ? ' son' : ''}" data-shbol="${i}" style="left:${p(b.t)};width:${((e - b.t) / T * 100).toFixed(3)}%"><span class="ad">${esc(b.ad)}</span></div>`;
  });
  const adim = T > 1200 ? 300 : T > 300 ? 120 : 30;
  h += '<span class="sh-ket ilk" style="left:0">0:00</span>';
  for (let t = adim; t < T - adim / 2; t += adim) h += `<span class="sh-ket" style="left:${p(t)}">${kisa(t)}</span>`;
  // üst üste binen aralık alt şeride iner (en çok üç şerit)
  const BH = 34, ARA = 6, PAD = 12, MINW = 24, ss = [];
  const yer = A.map(a => { const x0 = a.bas / T * W, x1 = Math.max(x0 + MINW, a.son / T * W); let k = ss.findIndex(e => e <= x0 + 0.5); if (k < 0) k = Math.min(ss.length, 2); ss[k] = Math.max(ss[k] || 0, x1); return k; });
  const N = Math.max(1, ss.length), H = PAD * 2 + N * BH + (N - 1) * ARA;
  const odak = A.some(a => a.id === shSec) ? shSec : (A[0] && A[0].id);
  h += shDalgaSvg(x, T, W);   // ses dalgası (vekilin sesinden)
  const sa = A.find(a => a.id === shSec); if (sa) h += `<span class="sh-secbant" id="shSecBant" style="left:${p(sa.bas)};width:${((sa.son - sa.bas) / T * 100).toFixed(3)}%"></span>`;
  A.forEach((a, i) => {
    const d = a.durum === 'acildi' || a.durum === 'senin' ? 'onay' : a.durum;
    h += `<button class="sh-blok d-${d}${a.id === shSec ? ' d-secili' : ''}" data-shsec="${esc(a.id)}" tabindex="${a.id === odak ? 0 : -1}" style="left:${p(a.bas)};width:calc(${((a.son - a.bas) / T * 100).toFixed(3)}% - 2px);top:${PAD + yer[i] * (BH + ARA)}px" aria-label="${esc((a.no ? a.no + '. ' : '') + a.baslik + ', ' + kisa(a.bas) + '–' + kisa(a.son) + ', ' + shDad(a))}">${esc(a.no)}</button>`;
  });
  h += '<span class="oynb gizli" id="shOynb"></span><span class="sh-imlec gizli" id="shImlec"></span>';
  const say = {}; A.forEach(a => { const d = a.durum === 'acildi' || a.durum === 'senin' ? 'onay' : a.durum; say[d] = (say[d] || 0) + 1; });
  const lej = [['bekliyor', 'Seni bekliyor'], ['sonra', 'Sonra bak'], ['onay', 'Onaylı'], ['short', 'Short'], ['ele', 'Elendi']].filter(([d]) => say[d]).map(([d, ad]) => `<span><i class="d-${d}"></i>${ad} <b>${say[d]}</b></span>`).join('');
  kap.innerHTML = `<div class="sh-kay" id="shKay"><div class="sh-cub${secilir ? ' sec' : ''}" id="shUzun" role="group" aria-label="Bütün video: kesit adayları zaman sırasıyla; oklarla gezilir" style="min-width:${Wm}px;height:${H}px">${h}</div></div>` +
    `<div class="sh-ipucu gizli" id="shIpucu" role="tooltip"></div><div class="sh-pop gizli" id="shPop" role="dialog" aria-label="Bu anda"></div>` +
    `<div class="sh-lej">${lej}${A.some(a => a.id === shSec) ? '<span><i class="d-secili"></i>Seçili</span>' : ''}${secilir ? '<span class="ipc">Boş bir yere tıkla: oradan kendi aralığını seç</span>' : ''}</div>`;
  shT = T; shUcB = null;
  const kay = $('#shKay'); kay.scrollLeft = sl;
  if (shSec && shSec !== shKaySec && kay.scrollWidth > kay.clientWidth + 2) { const a = A.find(q => q.id === shSec); if (a) kay.scrollLeft = Math.max(0, (a.bas + a.son) / 2 / T * W - kay.clientWidth / 2); }
  shKaySec = shSec;
  if (shOdak) { shOdak = false; const b = kap.querySelector('.sh-blok.d-secili'); if (b) { b.focus({ preventScroll: true }); shKartGoster(b); } }
}
function shKartGoster(b) {
  const x = vbul(shVid), kart = $('#shIpucu'), kap = $('#shSerit'); if (!x || !kart || !b) return;
  const a = shA(x).find(q => q.id === b.dataset.shsec); if (!a) return;
  const tz = a.tur === 'oneri' && SH_TARZ[a.o.tarz] ? SH_TARZ[a.o.tarz].split(' · ')[0] + ' önerisi' : '', bol = shBolAd(x, a.bas);
  kart.innerHTML = `<span class="ust"><span class="no">${esc(a.no || '·')}</span><b>${esc(a.baslik)}</b></span>${a.ilk ? `<span class="ilk">“${esc(a.ilk)}”</span>` : ''}` +
    `<span class="z">${kisa(a.bas)} – ${kisa(a.son)} · ${shSn(a.son - a.bas)} sn${bol ? ' · ' + esc(bol) : ''}</span><span class="alt"><span class="dr d-${a.durum}">${esc(shDad(a))}</span>${tz ? `<span>${tz}</span>` : ''}</span>`;
  kart.classList.remove('gizli', 'soz-k');
  const q = b.getBoundingClientRect();
  shKartYerles(kart, q.left + q.width / 2);
  shUcB = a.id;
}
// kart hep şeridin altında, imlecin (ya da bloğun) hizasında: şeridi ve başlığı kapatmaz, yeri değişmez
function shKartYerles(kart, cx) {
  const kap = $('#shSerit'), r = kap.getBoundingClientRect(), c = $('#shUzun').getBoundingClientRect(), w = kart.offsetWidth;
  kart.classList.add('alt');
  kart.style.left = Math.max(w / 2 + 2, Math.min(r.width - w / 2 - 2, cx - r.left)) + 'px';
  kart.style.top = (c.bottom - r.top + 8) + 'px';
}
// boş yerde: o anın zamanı, bölümü ve o an söylenen (dökümden)
function shSozGoster(x, t, cx) {
  const kart = $('#shIpucu'), c = $('#shUzun'); if (!kart || !c || !x) return;
  const bol = shBolAd(x, t), d = x.dokum;
  let soz = '';
  if (d && d.length) {
    let lo = 0, hi = d.length - 1; while (lo < hi) { const m = (lo + hi) >> 1; if (d[m][2] < t) lo = m + 1; else hi = m; }
    const a = Math.max(0, lo - 6), z = Math.min(d.length, lo + 10), su = d[lo] && d[lo][1] <= t + 0.3;
    soz = (a > 0 ? '… ' : '') + d.slice(a, z).map((w, j) => a + j === lo && su ? `<b>${esc(w[0])}</b>` : esc(w[0])).join(' ') + (z < d.length ? ' …' : '');
  }
  kart.innerHTML = `<span class="z"><b>${kisa(t)}</b>${bol ? ' · ' + esc(bol) : ''}</span>${soz ? `<span class="soz">${soz}</span>` : ''}${x.dokum && x.vekil916 ? '<span class="alt"><span>Tıkla: buradan aralık seç</span></span>' : ''}`;
  kart.classList.remove('gizli'); kart.classList.add('soz-k');
  shKartYerles(kart, cx);
  shUcB = null;
}
const shDalgaBellek = {};
function shDalgaSvg(x, T, W) {   // 0,5 sn'lik ses düzeyleri şerit genişliğine indirilir (ortalama), ortadan yukarı ve aşağı
  const d = x.dalga; if (!d || !d.v || !d.v.length || !T) return '';
  const N = Math.max(80, Math.min(700, Math.round(W / 2.5))), k = x.id + '/' + N + '/' + Math.round(T);
  if (shDalgaBellek[k]) return shDalgaBellek[k];
  const v = d.v, ad = d.adim || 0.5, top = new Array(N).fill(0), say = new Array(N).fill(0);
  for (let i = 0; i < v.length; i++) { const j = Math.min(N - 1, Math.floor(i * ad / T * N)); top[j] += v[i]; say[j]++; }
  const s = top.map((q, j) => say[j] ? q / say[j] : 0);
  let yol = 'M0 50';
  for (let j = 0; j < N; j++) yol += `L${j + 0.5} ${(50 - s[j] * 0.48).toFixed(1)}`;
  yol += `L${N} 50`;
  for (let j = N - 1; j >= 0; j--) yol += `L${j + 0.5} ${(50 + s[j] * 0.48).toFixed(1)}`;
  return (shDalgaBellek[k] = `<svg class="sh-dalga" viewBox="0 0 ${N} 100" preserveAspectRatio="none" aria-hidden="true"><path d="${yol}Z"/></svg>`);
}
function shKartGizle() { const k = $('#shIpucu'); if (k) k.classList.add('gizli'); shUcB = null; }
function shBantIsik(i) { document.querySelectorAll('#shUzun .sh-bnd').forEach(el => el.classList.toggle('ust', +el.dataset.shbol === i)); }
function shAnT(e) { const c = $('#shUzun'); if (!c || !shT) return null; const r = c.getBoundingClientRect(); return Math.max(0, Math.min(shT, (e.clientX - r.left) / r.width * shT)); }
function shImlecGoster(e) {
  const im = $('#shImlec'), t = shAnT(e), x = vbul(shVid); if (!im || t == null) return;
  im.style.left = (t / shT * 100) + '%'; im.classList.remove('gizli');
  shBantIsik(shBolI(x, t));
  shSozGoster(x, t, e.clientX);
}
function shImlecGizle() { const im = $('#shImlec'); if (im) im.classList.add('gizli'); shBantIsik(-1); const k = $('#shIpucu'); if (k && k.classList.contains('soz-k')) { k.classList.add('gizli'); k.classList.remove('soz-k'); } }
const shPopAcik = () => { const p = $('#shPop'); return !!p && !p.classList.contains('gizli'); };
function shPopAc(x, t) {
  const pop = $('#shPop'), kap = $('#shSerit'), c = $('#shUzun'); if (!pop || !c) return;
  shKartGizle(); shImlecGizle();
  const bol = shBolAd(x, t);
  pop.innerHTML = `<span class="z"><b>${kisa(t)}</b>${bol ? ' · ' + esc(bol) : ''}</span><button class="d2 kucuk birincil" data-shyeni="${t.toFixed(2)}">${ARTI}Buradan aralık seç</button><button class="kapat" data-shpopkapat aria-label="Kapat">×</button>`;
  pop.classList.remove('gizli');
  let pin = $('#shPin'); if (!pin) { pin = document.createElement('span'); pin.className = 'sh-pin'; pin.id = 'shPin'; c.appendChild(pin); }
  pin.style.left = (t / shT * 100) + '%';
  const r = kap.getBoundingClientRect(), q = c.getBoundingClientRect(), w = pop.offsetWidth;
  pop.style.left = Math.max(w / 2 + 2, Math.min(r.width - w / 2 - 2, q.left - r.left + t / shT * q.width)) + 'px';
  pop.style.top = (q.bottom - r.top + 6) + 'px';
  const bt = pop.querySelector('[data-shyeni]'); if (bt) bt.focus({ preventScroll: true });
}
function shPopKapat() { const p = $('#shPop'); if (p) p.classList.add('gizli'); const pin = $('#shPin'); if (pin) pin.remove(); }
$('#shSerit').addEventListener('pointermove', e => {
  if (e.pointerType === 'touch') return;
  const b = e.target.closest('.sh-blok');
  if (b) { shImlecGizle(); if (shUcB !== b.dataset.shsec) shKartGoster(b); return; }
  if (shUcB) shKartGizle();
  if (e.target.closest('#shUzun') && !shPopAcik()) shImlecGoster(e); else shImlecGizle();
});
$('#shSerit').addEventListener('pointerleave', () => { shKartGizle(); shImlecGizle(); });
$('#shSerit').addEventListener('click', e => {
  const y = e.target.closest('[data-shyeni]');
  if (y) { const x = vbul(shVid); if (x) { kstIlkT = +y.dataset.shyeni; shPopKapat(); if (!shv.paused) shv.pause(); git('inceleme'); sec(x, 'kesitler'); } return; }
  if (e.target.closest('[data-shpopkapat]')) { shPopKapat(); return; }
  if (e.target.closest('.sh-blok')) { shPopKapat(); return; }   // seçim #ek-shorts'ta
  if (!e.target.closest('#shUzun')) return;
  const x = vbul(shVid), t = shAnT(e); if (!x || !x.dokum || !x.vekil916 || t == null) return;
  shPopAc(x, t);
});
$('#shSerit').addEventListener('keydown', e => {
  const b = e.target.closest('.sh-blok'); if (!b) return;
  const yon = { ArrowLeft: -1, ArrowRight: 1 }[e.key];
  if (yon == null && e.key !== 'Home' && e.key !== 'End') return;
  e.preventDefault();
  const x = vbul(shVid); if (!x) return;
  const A = shA(x), i = A.findIndex(a => a.id === b.dataset.shsec);
  const j = e.key === 'Home' ? 0 : e.key === 'End' ? A.length - 1 : Math.max(0, Math.min(A.length - 1, i + yon));
  if (j === i || !A[j]) return;
  shOdak = true; shSecim(A[j].id); shOdak = false;
});
$('#shSerit').addEventListener('focusin', e => { const b = e.target.closest('.sh-blok'); if (b && b.matches(':focus-visible')) shKartGoster(b); });
$('#shSerit').addEventListener('focusout', e => { if (e.target.closest('.sh-blok')) shKartGizle(); });
document.addEventListener('pointerdown', e => { if (shPopAcik() && !e.target.closest('#shPop') && !e.target.closest('#shUzun')) shPopKapat(); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && (shPopAcik() || shUcB)) { shPopKapat(); shKartGizle(); } });
window.addEventListener('resize', () => { clearTimeout(shRzT); shRzT = setTimeout(() => { if (!shAcik() || !shVid) return; const x = vbul(shVid); if (x) shSeritCiz(x, shA(x)); }, 150); });
''' + s[j:]

open('sablon.html', 'w', encoding='utf-8').write(s)
print('yama_seritux tamam', len(s))
