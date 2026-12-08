#!/usr/bin/env python3
"""23 Kas yaması 7: zaman çizgisi (şerit) ve bütün video.
Murathan, 22 Kas gece, Claude'un dört önerisine: "hepsi olsun". Öneri 2: "Önizleme ve Video ekranında oynatıcının altına videonun
katmanları gelir: Berk planları, tam ekran sahneler, alt metin, siyah ekran, zoom, müzik ve efekt. Ritmi ve yoğunluğu bir bakışta
görürsün. Bir sahneye tıklayınca Kareler'de açılır; müziği ve efekti ayrı ayrı açıp kapatarak dinleyebilirsin."

- Oynatıcının videosu artık sanal: `duraklar.<durak>.parcalar` (180 sn'lik parçalar) varsa bütün video parça parça oynar; zaman, süre,
  arama ve "Yalnız değişenler" bütün videonun zamanıyla çalışır. `dinle` varsa ses ayrı dosyadan gelir (Tam, Müziksiz, Konuşma).
- `duraklar.<durak>.serit` varsa oynatıcının altında katmanlar: öğe (blok) ve işaret (efekt, kaynakta kesim). Bloğa tıklayınca o ana
  gider, altında adı ve süresi; Kareler'de karesi varsa "Kareler'de aç". Katmanın adına tıklayınca yalnız o katman oynar (eski
  "Türe göre izle" gibi). Uzun videoda "Yakından": iki dakikalık pencere oynatıcıyı izler. Şerit varken eski tür şeritleri gizlenir.
"""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(K, 'sablon.html')
s = open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:90])
    s = s.replace(old, new)


# ---------- CSS ----------
rep(".har .bas{position:absolute;top:-4px;width:2px;margin-left:-1px;background:var(--ink);pointer-events:none}",
    """.har .bas{position:absolute;top:-4px;width:2px;margin-left:-1px;background:var(--ink);pointer-events:none}
.serit{margin-top:16px;flex:none}
.serit .ic{display:flex}
.serit .lab{width:124px;flex:none;display:flex;flex-direction:column;gap:6px}
.serit .lb{height:14px;display:flex;align-items:center;gap:6px;padding:0;border:0;background:none;color:var(--sol);font-size:11px;line-height:14px;white-space:nowrap;text-align:left}
.serit .lb small{color:var(--sis);font-size:10px}
.serit .lb:not([disabled]):hover{color:var(--ink)}
.serit .lb[aria-pressed=true]{color:var(--ink);font-weight:600}.serit .lb[aria-pressed=true] small{color:var(--kir)}
.serit .lb[disabled]{cursor:default}
.serit .trk{flex:1;position:relative;display:flex;flex-direction:column;gap:6px}
.serit .sat{position:relative;height:14px;border-radius:2px;background:var(--yuz2);overflow:hidden}
.serit .bl{position:absolute;top:0;bottom:0;border-radius:1px;background:var(--ink2);cursor:pointer;min-width:2px}
.serit .bl.t-b{background:var(--c3)}.serit .bl.t-s{background:#0b0b0b;box-shadow:inset 0 0 0 1px var(--sol)}.serit .bl.t-h{background:var(--sol)}
.serit .bl.t-y{background:var(--ink2);opacity:.72}.serit .bl.t-p{background:var(--ink)}.serit .bl.t-k{background:var(--sis)}.serit .bl.t-z{background:var(--c4);box-shadow:inset 0 0 0 1px var(--ink2)}
.serit .bl:hover{filter:brightness(1.25)}
.serit .bl.secili{background:var(--kir);box-shadow:none;opacity:1}
.serit .sat.on{box-shadow:inset 0 0 0 1px var(--kir)}
.serit .ik{position:absolute;top:2px;bottom:2px;width:1px;margin-left:-.5px;background:var(--sol);cursor:pointer}
.serit .ik::after{content:'';position:absolute;inset:-2px -3px}
.serit .ik:hover,.serit .ik.secili{background:var(--kir);width:2px;margin-left:-1px}
.serit .bas{position:absolute;top:-4px;bottom:-4px;width:2px;margin-left:-1px;background:var(--ink);pointer-events:none}
.serit .pen{margin-top:2px;align-self:flex-start;padding:2px 8px;border:1px solid var(--c3);border-radius:999px;background:none;color:var(--sol);font-size:11px}
.serit .pen:hover{color:var(--ink);border-color:var(--sol)}
.serit .pen[aria-pressed=true]{color:var(--ink);border-color:var(--ink2)}
.srt-bilgi{min-height:20px;margin:10px 0 0 124px;display:flex;align-items:center;gap:10px;flex-wrap:wrap;font-size:12px;color:var(--sol)}
.srt-bilgi b{color:var(--ink);font-weight:600}
.srt-bilgi .d2{padding:3px 10px;font-size:12px}
.dinle{display:inline-flex;border:1px solid var(--c3);border-radius:999px;overflow:hidden;margin-right:8px}
.dinle button{padding:4px 10px;border:0;background:none;color:var(--sol);font-size:12px}
.dinle button+button{border-left:1px solid var(--c3)}
.dinle button[aria-pressed=true]{background:var(--c2);color:var(--ink)}
.dinle button:hover{color:var(--ink)}""")

# ---------- HTML ----------
rep('<span class="sag-uc">\n<button class="anah" id="degisen"',
    '<span class="sag-uc">\n<span class="dinle gizli" id="dinle" role="group" aria-label="Ses"><button data-dinle="tam" aria-pressed="true">Tam</button><button data-dinle="muziksiz" aria-pressed="false">Müziksiz</button><button data-dinle="konusma" aria-pressed="false">Konuşma</button></span>\n<button class="anah" id="degisen"')
rep('<div class="har" id="har" role="group" aria-label="Türe göre izle"><div class="lab" id="harLab"></div><div class="trk" id="harTrk"></div></div>',
    '<div class="har" id="har" role="group" aria-label="Türe göre izle"><div class="lab" id="harLab"></div><div class="trk" id="harTrk"></div></div>\n'
    '<div class="serit gizli" id="serit" role="group" aria-label="Zaman çizgisi"><div class="ic"><div class="lab" id="srtLab"></div><div class="trk" id="srtTrk"></div></div><div class="srt-bilgi" id="srtBilgi" aria-live="polite"></div></div>')

# ---------- JS: sanal video ----------
rep("const v = $('#v'), v2 = $('#v2'),",
    r"""// Oynatıcının videosu (23 Kas): tek dosya ya da 180 sn'lik parçalar; ses isteğe bağlı ayrı dosyadan (Tam, Müziksiz, Konuşma).
// Eski kod v'yi video öğesi gibi kullanır (currentTime, duration, paused, play, pause, olaylar); sanal nesne bunları bütün videonun zamanıyla verir.
function sanalVideo(el) {
  const S = { liste: null, uz: 180, top: 0, i: 0, hedef: null, gecis: false, dinle: null, mod: 'tam', anahtar: '' };
  const au2 = new Audio(); au2.preload = 'auto';
  const taban = () => (S.liste ? S.i * S.uz : 0);
  const sesVar = () => !!(S.dinle && S.dinle[S.mod]);
  const sonParca = () => !S.liste || S.i >= S.liste.length - 1;
  function sesAyarla(t) { if (sesVar()) { try { au2.currentTime = Math.max(0, t); } catch (e) {} } }
  function parcaAc(i, t, oyna) {
    S.i = i; S.hedef = t; S.gecis = !!oyna;
    el.src = S.liste[i]; el.load();
  }
  el.addEventListener('loadedmetadata', () => {
    if (S.hedef != null) { const t = S.hedef - taban(); try { el.currentTime = Math.max(0, Math.min(t, (el.duration || S.uz) - 0.04)); } catch (e) {} }
  });
  el.addEventListener('seeked', () => { S.hedef = null; });
  el.addEventListener('canplay', () => { if (S.gecis) { S.gecis = false; el.play().catch(() => {}); } });
  el.addEventListener('ended', () => {
    if (!sonParca()) parcaAc(S.i + 1, (S.i + 1) * S.uz, true);
    else if (sesVar()) au2.pause();
  });
  el.addEventListener('playing', () => {
    if (!sesVar()) return;
    const d = (au2.currentTime || 0) - o.currentTime;
    if (!au2.paused && d > 0 && d < 1.5) { try { el.currentTime = el.currentTime + d; } catch (e) {} }   // parça geçişinde görüntü sese yetişir
    else sesAyarla(o.currentTime);
    au2.play().catch(() => {});
  });
  el.addEventListener('pause', () => { if (sesVar() && !S.gecis && !(el.ended && !sonParca())) au2.pause(); });
  setInterval(() => { if (sesVar() && !el.paused && !S.gecis && Math.abs((au2.currentTime || 0) - o.currentTime) > 0.3) sesAyarla(o.currentTime); }, 700);
  const o = {
    el,
    get currentTime() { return S.hedef != null ? S.hedef : taban() + (el.currentTime || 0); },
    set currentTime(t) {
      t = Math.max(0, +t || 0);
      if (S.liste) {
        const i = Math.min(S.liste.length - 1, Math.floor(t / S.uz));
        if (i !== S.i) parcaAc(i, t, !el.paused || S.gecis);
        else { S.hedef = t; try { el.currentTime = t - taban(); } catch (e) {} }
      } else el.currentTime = t;
      sesAyarla(t);
    },
    get duration() { return S.liste ? S.top : el.duration; },
    get paused() { return el.paused && !S.gecis; },
    get ended() { return el.ended && sonParca(); },
    get readyState() { return el.readyState; },
    get videoWidth() { return el.videoWidth; },
    get videoHeight() { return el.videoHeight; },
    get src() { return S.anahtar || el.src; },
    set src(u) { o.kaynak({ src: u }); },
    load() {},
    play() { return el.play(); },
    pause() { S.gecis = false; el.pause(); if (sesVar()) au2.pause(); },
    addEventListener(e, f, x) { el.addEventListener(e, f, x); },
    get sesModu() { return S.mod; },
    kaynak(g) {
      const anahtar = (g.parcalar ? g.parcalar.join('|') : g.src) || '';
      if (anahtar === S.anahtar && anahtar) { o.currentTime = 0; return; }
      el.pause(); au2.pause();
      S.anahtar = anahtar; S.liste = g.parcalar || null; S.uz = g.parcaUz || 180; S.top = g.toplam || 0; S.i = 0; S.hedef = null; S.gecis = false;
      S.dinle = g.dinle || null; S.mod = 'tam';
      el.muted = !!S.dinle;
      if (S.dinle) { au2.src = S.dinle.tam; au2.load(); } else au2.removeAttribute('src');
      el.src = S.liste ? S.liste[0] : g.src; el.load();
    },
    dinleSec(m) {
      if (!S.dinle || !S.dinle[m] || m === S.mod) return;
      const t = o.currentTime, oyn_ = !el.paused;
      S.mod = m; au2.src = S.dinle[m]; au2.load();
      au2.addEventListener('loadedmetadata', () => { sesAyarla(o.currentTime); if (oyn_ && !el.paused) au2.play().catch(() => {}); }, { once: true });
      sesAyarla(t);
    }
  };
  return o;
}
const vEl = $('#v'), v = sanalVideo(vEl), v2 = $('#v2'),""")

rep("let mod = null, karsilastir = false, bolme = 50;",
    "let mod = null, karsilastir = false, bolme = 50, srtPen = false, srtSecili = null, srtAB = [0, 1];\n"
    "const SRT_RENK = { berk: 'b', animasyon: 'a', siyah: 's', haber: 'h', yan: 'y', alt: 'y', yapi: 'p', kayit: 'k', zoom: 'z' };\n"
    "const SRT_TUR = { berk: 'Berk', animasyon: 'Animasyon', siyah: 'Siyah ekran', haber: 'Haber', yan: 'Yan metin', alt: 'Alt metin', yapi: 'Yapı', kayit: 'Ekran kaydı ya da görüntü', zoom: 'Anlık zoom' };")
rep("  if (!v.src.endsWith(G.src)) { v.src = G.src; v.load(); } else v.currentTime = 0;",
    "  v.kaynak(G); dinleCiz(); srtSecili = null; srtPen = false;")
rep("  oyn.style.width = cur.dikey ? 'auto' : '100%'; oyn.style.height = cur.dikey ? 'min(56vh, 620px)' : '';",
    "  oyn.style.width = cur.dikey ? 'auto' : G.serit ? 'min(100%, calc((100vh - 410px) * 16 / 9))' : '100%'; oyn.style.height = cur.dikey ? 'min(56vh, 620px)' : '';")
rep("  oyn.style.margin = cur.dikey ? '0 auto' : '';", "  oyn.style.margin = cur.dikey || G.serit ? '0 auto' : '';")

# tür şeritleri yerine şerit
rep("function harita() {\n  const h = G && G.turler ? cur.harita : null, el = $('#har');",
    "function harita() {\n  if (G && G.serit) { $('#har').classList.add('gizli'); seritCiz(); return; }\n  $('#serit').classList.add('gizli');\n  const h = G && G.turler ? cur.harita : null, el = $('#har');")

rep("  const hb = $('#harBas'); if (hb) hb.style.left = (t / (cur.haritaSure || d || 1) * 100) + '%';",
    "  const hb = $('#harBas'); if (hb) hb.style.left = (t / (cur.haritaSure || d || 1) * 100) + '%';\n  if (G && G.serit) seritBas(t);")

# ---------- JS: şerit ----------
rep("$('#onceki').addEventListener('click', () => karsilastir ? karsilastirKapat() : karsilastirAc());",
    r"""$('#onceki').addEventListener('click', () => karsilastir ? karsilastirKapat() : karsilastirAc());

// ---------- zaman çizgisi (şerit, 23 Kas) ----------
function srtSure() { return (G && G.serit && G.serit.sure) || sure() || 1; }
function srtAralik() {
  const T = srtSure();
  if (!srtPen || T <= 150) return [0, T];
  const W = 120; let a = Math.max(0, v.currentTime - W / 2); a = Math.min(a, Math.max(0, T - W));
  return [a, Math.min(T, a + W)];
}
function seritCiz() {
  const s = G && G.serit, el = $('#serit');
  el.classList.toggle('gizli', !s);
  if (!s) return;
  const [A, B] = srtAralik(), W = (B - A) || 1; srtAB = [A, B];
  const x = t => ((Math.max(A, Math.min(B, t)) - A) / W * 100).toFixed(3) + '%';
  const w = (a, b) => `calc(${((Math.min(b, B) - Math.max(a, A)) / W * 100).toFixed(3)}% - 1px)`;
  const L = s.katmanlar.filter(k => (k.ogeler || []).length || (k.isaretler || []).length);
  const uzun = srtSure() > 150;
  $('#srtLab').innerHTML = L.map(k => {
    const n = (k.ogeler || []).length || (k.isaretler || []).length, solo = (k.ogeler || []).length > 0;
    return `<button class="lb" ${solo ? `data-srtsolo="${esc(k.id)}" aria-pressed="${!!mod && mod.tur === 'serit:' + k.id}" title="Yalnız bu katmanı izle"` : 'disabled'}>${esc(k.ad)} <small>${n}</small></button>`;
  }).join('') + (uzun ? `<button class="pen" id="srtPen" aria-pressed="${srtPen}">${srtPen ? 'Bütün video' : 'Yakından'}</button>` : '');
  $('#srtTrk').innerHTML = L.map(k => `<div class="sat${mod && mod.tur === 'serit:' + k.id ? ' on' : ''}">` +
    (k.ogeler || []).map((o, i) => o.b > A && o.a < B ? `<span class="bl t-${SRT_RENK[o.tur] || 'a'}${srtSecili && srtSecili.k === k.id && srtSecili.i === i ? ' secili' : ''}" data-srt="${esc(k.id)}" data-i="${i}" title="${esc(o.ad)}, ${kisa(o.a)}–${kisa(o.b)}" style="left:${x(o.a)};width:${w(o.a, o.b)}"></span>` : '').join('') +
    (k.isaretler || []).map((m, i) => m.t >= A && m.t <= B ? `<span class="ik${srtSecili && srtSecili.k === k.id && srtSecili.ik === i ? ' secili' : ''}" data-srtik="${esc(k.id)}" data-i="${i}" title="${esc(m.ad)}${m.kat && m.kat !== m.ad ? ', ' + esc(m.kat) : ''}, ${kisa(m.t)}" style="left:${x(m.t)}"></span>` : '').join('') +
    '</div>').join('') + '<span class="bas" id="srtBas"></span>';
  seritBas(v.currentTime); srtBilgiCiz();
}
function seritBas(t) {
  const b = $('#srtBas'); if (!b) return;
  const [A, B] = srtAB;
  if (srtPen && srtSure() > 150 && (t < A || t > B - 8) && !(B >= srtSure() && t <= B)) { seritCiz(); return; }
  b.style.left = ((Math.max(A, Math.min(B, t)) - A) / ((B - A) || 1) * 100) + '%';
}
function srtKatman(id) { return G && G.serit ? G.serit.katmanlar.find(k => k.id === id) : null; }
function srtBilgiCiz() {
  const el = $('#srtBilgi'); if (!el) return;
  if (!srtSecili) { el.innerHTML = '<span>Bir bloğa tıklayınca o ana gider; katmanın adına tıklayınca yalnız o katman oynar.</span>'; return; }
  const k = srtKatman(srtSecili.k); if (!k) { el.innerHTML = ''; return; }
  if (srtSecili.ik != null) {
    const m = k.isaretler[srtSecili.ik];
    el.innerHTML = `<span>${esc(k.ad)}</span><b>${esc(m.ad)}</b>${m.kat && m.kat !== m.ad ? `<span>${esc(m.kat)}</span>` : ''}<span>${kisa(m.t)}</span>`; return;
  }
  const o = k.ogeler[srtSecili.i], kr = o.kare && cur.kareler ? cur.kareler.find(x => x.id === o.kare) : null;
  el.innerHTML = `<span>${esc(SRT_TUR[o.tur] || k.ad)}</span><b>${esc(o.ad)}</b><span>${kisa(o.a)} – ${kisa(o.b)}, ${String(Math.round((o.b - o.a) * 10) / 10).replace('.', ',')} sn</span>` +
    (kr ? `<button class="d2" data-hkare="${esc(kr.id)}">Kareler'de aç</button>` : '');
}
function dinleCiz() {
  const d = G && G.dinle, el = $('#dinle');
  el.classList.toggle('gizli', !d);
  if (!d) return;
  $$('#dinle button').forEach(b => { b.classList.toggle('gizli', !d[b.dataset.dinle]); b.setAttribute('aria-pressed', String(b.dataset.dinle === v.sesModu)); });
}
$('#serit').addEventListener('click', e => {
  const t = e.target;
  if (t.closest('#srtPen')) { srtPen = !srtPen; seritCiz(); return; }
  const hk = t.closest('[data-hkare]'); if (hk) { const id = hk.dataset.hkare; sec(cur, 'kareler'); kareSecili = id; kareCiz(); return; }
  const so = t.closest('[data-srtsolo]');
  if (so) {
    const k = srtKatman(so.dataset.srtsolo); if (!k) return;
    modAc(mod && mod.tur === 'serit:' + k.id ? null : { tur: 'serit:' + k.id, segs: k.ogeler.map(o => [o.a, o.b]).sort((p, q) => p[0] - q[0]) });
    return;
  }
  const b = t.closest('[data-srt]');
  if (b) { const k = srtKatman(b.dataset.srt), i = +b.dataset.i; srtSecili = { k: k.id, i }; v.currentTime = k.ogeler[i].a; seritCiz(); guncelle(); return; }
  const m = t.closest('[data-srtik]');
  if (m) { const k = srtKatman(m.dataset.srtik), i = +m.dataset.i; srtSecili = { k: k.id, ik: i }; v.currentTime = k.isaretler[i].t; seritCiz(); guncelle(); return; }
});
$('#dinle').addEventListener('click', e => { const b = e.target.closest('[data-dinle]'); if (!b) return; v.dinleSec(b.dataset.dinle); dinleCiz(); });""")

rep("window.__pano = { veri, yenile,", "window.__pano = { veri, yenile, oyn: () => ({ t: v.currentTime, d: v.duration, src: v.el.src.split('/').pop(), paused: v.paused, ses: v.sesModu }),")
open(P, 'w', encoding='utf-8').write(s)
print('şerit yaması uygulandı:', len(s), 'bayt')
