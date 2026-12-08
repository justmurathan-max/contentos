#!/usr/bin/env python3
"""23 Kas yaması 8: Kesit ekranı (shortların Kesit durağı) ve yeni kesit.
Murathan, 22 Kas gece, Claude'un dört önerisine: "hepsi olsun". Öneri 3: "Kesit durağı şu an kesiti yalnız oynatıyor. Bunun yerine
scriptin üstünde kesitin başını ve sonunu sürükler, 9:16 kadrajı ve süreyi o anda görürsün. Yeni kesitleri de oradan seçersin."

- Durak tipi `kesit` (`duraklar.kesit.bas`, `.son`: uzun videonun ham çekiminde saniye). Ekran: solda 9:16 önizleme (uzun videonun
  `vekil916` parçaları, kesit kliplerinin orta kırpımı), sağda kesitin çevresindeki script; kesitin içi beyaz, dışı soluk. Çubuktaki
  iki tutamak sürüklenir (kelime sınırına oturur), kelimeye tıklayınca en yakın uç oraya gelir. Süre o anda değişir.
- Kayıt `kesit/<short> {short, video, bas, son, not, zaman}`; Claude "devam"da kesiti ham çekimden yeniden keser.
- Yeni kesit: Shorts başlığındaki "Yeni kesit" bütün scripti açar (`gor = 'kesitler'`); iki kelimeye tıklayınca aralık seçilir,
  "Kesit olarak öner" `kesit/<id> {video, yeni: true, bas, son, ad, not, zaman}` yazar; Claude yeni shortu açar.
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
rep(".serit{margin-top:16px;flex:none}",
    """.kst{display:grid;grid-template-columns:auto minmax(0,1fr);gap:28px;align-items:start}
.kst-sol{display:flex;flex-direction:column;gap:10px;align-items:center}
.kst-oyn{height:min(62vh,600px);aspect-ratio:9/16;background:#000;border-radius:8px;overflow:hidden}
.kst-oyn video{width:100%;height:100%;object-fit:cover;display:block}
.kst-tas{display:flex;align-items:center;gap:10px;width:100%}
.kst-tas .tc{font-size:12px;color:var(--sol)}
.kst-sag{min-width:0;display:flex;flex-direction:column;gap:14px}
.kst-ust{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap}
.kst-ust h2{font-size:18px;font-weight:600;margin:0}
.kst-sure{font-size:13px;color:var(--sol)}.kst-sure b{color:var(--ink);font-weight:600;font-size:15px}
.kst-sure .fark{color:var(--kir)}
.kst-dug{display:flex;gap:8px;flex-wrap:wrap}
.kst-dug .d2{padding:5px 12px;font-size:12px}
.kst-cub{position:relative;height:34px;border-radius:4px;background:var(--yuz2);touch-action:none;user-select:none}
.kst-cub .ic{position:absolute;top:0;bottom:0;background:var(--c3);border-radius:2px}
.kst-cub .ilk{position:absolute;top:0;bottom:0;border:1px dashed var(--sis);border-radius:2px;pointer-events:none}
.kst-cub .tm{position:absolute;top:-3px;bottom:-3px;width:14px;margin-left:-7px;cursor:ew-resize;display:flex;justify-content:center}
.kst-cub .tm::before{content:'';width:4px;border-radius:2px;background:var(--ink)}
.kst-cub .tm:focus-visible::before,.kst-cub .tm.tut::before{background:var(--kir)}
.kst-cub .bas{position:absolute;top:0;bottom:0;width:2px;margin-left:-1px;background:var(--kir);pointer-events:none}
.kst-cub .ket{position:absolute;bottom:-18px;font-size:10px;color:var(--sis);transform:translateX(-50%);white-space:nowrap}
.kst-ince{display:flex;gap:16px;flex-wrap:wrap;font-size:12px;color:var(--sol);margin-top:26px}
.kst-ince span{display:inline-flex;align-items:center;gap:4px}
.kst-ince button{padding:1px 7px;border:1px solid var(--c3);border-radius:4px;background:none;color:var(--ink2);font-size:11px}
.kst-ince button:hover{border-color:var(--sol);color:var(--ink)}
.kst-metin{max-height:46vh;overflow:auto;padding:14px 16px;border-radius:8px;background:var(--yuz);font-size:15px;line-height:1.85;color:var(--sis)}
.kst-metin p{margin:0 0 10px}
.kst-metin .zc{display:inline-block;margin-right:6px;font-size:10px;color:var(--sis);vertical-align:1px;font-variant-numeric:tabular-nums}
.kst-metin .kw{cursor:pointer;border-radius:3px;padding:0 1px}
.kst-metin .kw:hover{background:var(--c2);color:var(--ink)}
.kst-metin .kw.ic{color:var(--ink)}
.kst-metin .kw.su{background:var(--kir);color:#fff}
.kst-metin .kw.ucA{box-shadow:inset 2px 0 0 var(--kir)}.kst-metin .kw.ucB{box-shadow:inset -2px 0 0 var(--kir)}
.kst-metin .kw.var{text-decoration:underline;text-decoration-color:var(--c4);text-underline-offset:4px}
.kst-metin .kno{display:inline-block;margin:0 4px;padding:0 5px;border-radius:3px;background:var(--c2);color:var(--sol);font-size:10px;line-height:16px;vertical-align:2px}
.kst-ara{display:flex;gap:8px}
.kst-ara input{flex:1;min-width:0;padding:6px 10px;border:1px solid var(--c3);border-radius:6px;background:var(--yuz);color:var(--ink);font:inherit;font-size:13px}
.kst-alt{display:flex;flex-direction:column;gap:8px}
.kst-alt textarea{width:100%;min-height:54px;padding:8px 10px;border:1px solid var(--c3);border-radius:6px;background:var(--yuz);color:var(--ink);font:inherit;font-size:13px;resize:vertical}
.kst-alt .sat{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.kst-durum{font-size:12px;color:var(--sol)}
.kst-durum.sende{color:var(--kir)}
.kst-oneri{display:flex;flex-direction:column;gap:6px}
.kst-oneri li{list-style:none;display:flex;align-items:center;gap:10px;font-size:13px;color:var(--ink2)}
.kst-oneri ul{margin:0;padding:0;display:flex;flex-direction:column;gap:6px}
.kst-oneri small{color:var(--sol)}
.kst-oneri button{padding:2px 8px;border:1px solid var(--c3);border-radius:4px;background:none;color:var(--sol);font-size:11px}
.kst-bos{padding:40px 0;color:var(--sol)}
@media (max-width:900px){.kst{grid-template-columns:1fr}.kst-oyn{height:52vh}}
.serit{margin-top:16px;flex:none}""")

# ---------- HTML ----------
rep('<div class="gor buyu gizli" id="gBilgi"></div>',
    '<div class="gor buyu gizli" id="gBilgi"></div>\n'
    '<div class="gor buyu gizli" id="gKst"><div class="kst"><div class="kst-sol"><div class="kst-oyn"><video id="kstV" playsinline preload="metadata"></video></div>'
    '<div class="kst-tas"><button class="oynat" id="kstOyn" aria-label="Kesiti oynat"><svg id="kstIkon" width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M3.5 1.8v10.4L12 7z" fill="#050505"/></svg></button><span class="tc" id="kstTc"></span></div></div>'
    '<div class="kst-sag" id="kstSag"></div></div></div>')

# ---------- ekran seçimi ----------
rep("['#gKare', 'kareler'], ['#gHarita', 'harita']].forEach(([q, tt]) => $(q).classList.toggle('gizli', t !== tt));\n  $('#gBos')",
    "['#gKare', 'kareler'], ['#gHarita', 'harita'], ['#gKst', 'kesit']].forEach(([q, tt]) => $(q).classList.toggle('gizli', t !== tt));\n  $('#gBos')")
rep("$('#orta').classList.toggle('dolu', ['kesim', 'ses', 'tarz', 'bilgi', 'ham', 'pipeline', 'kareler', 'harita'].includes(t));",
    "$('#orta').classList.toggle('dolu', ['kesim', 'ses', 'tarz', 'bilgi', 'ham', 'pipeline', 'kareler', 'harita', 'kesit'].includes(t));")
rep("  else if (t === 'harita') hCiz();\n  else bilgiCiz();",
    "  else if (t === 'harita') hCiz();\n  else if (t === 'kesit') kstKur();\n  else bilgiCiz();")
rep("  ['#gTarz', '#gBilgi', '#gHam', '#gPipe', '#gKare', '#gHarita'].forEach(q => { $(q).scrollTop = 0; });",
    "  ['#gTarz', '#gBilgi', '#gHam', '#gPipe', '#gKare', '#gHarita', '#gKst'].forEach(q => { $(q).scrollTop = 0; });")
rep("  let d = durak === 'pipeline' && pipeVar(x) ? 'pipeline' : (durak && sira.includes(durak) ? durak : null);",
    "  let d = durak === 'pipeline' && pipeVar(x) ? 'pipeline' : durak === 'kesitler' && x.dokum && x.vekil916 ? 'kesitler' : (durak && sira.includes(durak) ? durak : null);")
rep("const durakG = (x, d) => d === 'pipeline' ? { tip: 'pipeline', surumId: 'pipeline' } :",
    "const durakG = (x, d) => d === 'pipeline' ? { tip: 'pipeline', surumId: 'pipeline' } : d === 'kesitler' ? { tip: 'kesit', yeni: true, surumId: 'kesitler', surum: 'Bütün script' } :")
rep("  if (gor === 'pipeline' || (cur.akis == null && !cur.yerel)) { el.classList.add('gizli'); return; }",
    "  if (gor === 'pipeline' || gor === 'kesitler' || (cur.akis == null && !cur.yerel)) { el.classList.add('gizli'); return; }")
rep("  if (!v.paused) v.pause(); if (!au.paused) au.pause();",
    "  if (!v.paused) v.pause(); if (!au.paused) au.pause(); if (!kv.paused) kv.pause();")

# Shorts başlığında yeni kesit
rep("`<section class=\"bolum\" aria-label=\"Shorts\"><h3>Shorts${sh.length ? ` <small>${sh.length}</small>` : ''}${shS ? `<span class=\"spill\">${shS} sende</span>` : ''}</h3>` +",
    "`<section class=\"bolum\" aria-label=\"Shorts\"><h3>Shorts${sh.length ? ` <small>${sh.length}</small>` : ''}${shS ? `<span class=\"spill\">${shS} sende</span>` : ''}${x.dokum && x.vekil916 ? `<button class=\"d2 kucuk kst-yeni\" data-yenikesit=\"${esc(x.id)}\">${ARTI}Yeni kesit</button>` : ''}</h3>` +")

# veritabanı: kesit koleksiyonu
rep("const KOL = ['notlar', 'kararlar', 'malzeme', 'onaylar', 'harita', 'kesim', 'ses', 'referanslar', 'tarz', 'yeni', 'takvim', 'sahne', 'deneme', 'denemeNot', 'denemeSonuc'];",
    "const KOL = ['notlar', 'kararlar', 'malzeme', 'onaylar', 'harita', 'kesim', 'ses', 'referanslar', 'tarz', 'yeni', 'takvim', 'sahne', 'deneme', 'denemeNot', 'denemeSonuc', 'kesit'];")
rep("  else if (kol === 'sahne') {",
    "  else if (kol === 'kesit') { if (G && G.tip === 'kesit') kstSagCiz(); if (G && G.tip === 'pipeline') pipeCiz(); }\n  else if (kol === 'sahne') {")
rep("const KUTU_KOL = ['notlar', 'onaylar', 'kararlar', 'malzeme', 'harita', 'kesim', 'ses', 'tarz', 'yeni', 'referanslar', 'takvim', 'sahne', 'deneme', 'denemeNot'];",
    "const KUTU_KOL = ['notlar', 'onaylar', 'kararlar', 'malzeme', 'harita', 'kesim', 'ses', 'tarz', 'yeni', 'referanslar', 'takvim', 'sahne', 'deneme', 'denemeNot', 'kesit'];")
rep("sahne: 'sahne değişikliği', deneme: 'deneme', denemeNot: 'deneme notu' };",
    "sahne: 'sahne değişikliği', deneme: 'deneme', denemeNot: 'deneme notu', kesit: 'kesit' };")
rep("  if (it.kol === 'deneme' || it.kol === 'denemeNot') return 'playground';",
    "  if (it.kol === 'deneme' || it.kol === 'denemeNot') return 'playground';\n  if (it.kol === 'kesit') return d.short || d.video || '?';")

# ---------- JS ----------
rep("// ---------- zaman çizgisi (şerit, 23 Kas) ----------",
    r"""// ---------- kesit ekranı (23 Kas) ----------
const kv = sanalVideo($('#kstV'));
let kst = null, kstTut = null;
const KST_PAY = 30;
function kstAna() { return cur && cur.ana ? vbul(cur.ana) : cur; }
const kstSn = t => String(Math.round(t * 10) / 10).replace('.', ',');
function kstKelimeler() {
  const d = kst.ana.dokum;
  if (kst.yeni) return d.map((w, i) => i);
  const a = kst.pen[0], b = kst.pen[1], o = [];
  d.forEach((w, i) => { if (w[2] >= a && w[1] <= b) o.push(i); });
  return o;
}
function kstKur() {
  const ana = kstAna();
  if (!ana || !ana.dokum || !ana.vekil916) { kst = null; $('#kstSag').innerHTML = '<p class="kst-bos">Bu videonun scripti ve dikey önizlemesi panoda yok.</p>'; return; }
  const kayit = G.yeni ? null : bul('kesit', cur.id);
  kst = { ana, yeni: !!G.yeni, cB: G.bas, cS: G.son, bas: kayit ? kayit.bas : G.bas, son: kayit ? kayit.son : G.son,
          not: kayit ? kayit.not || '' : '', dur: null, A: null, ara: '' };
  if (kst.yeni) { kst.bas = null; kst.son = null; }
  else kst.pen = [Math.max(0, kst.bas - KST_PAY), kst.son + KST_PAY];
  kst.kayitli = kstSimdi();
  const vk = ana.vekil916;
  kv.kaynak({ parcalar: vk.parcalar, parcaUz: vk.uz, toplam: vk.sure });
  kv.currentTime = kst.yeni ? 0 : kst.bas;
  kstSagCiz();
}
function kstSimdi() { return JSON.stringify([kst.bas, kst.son, (kst.not || '').trim()]); }
function kstSagCiz() {
  if (!kst) return;
  const el = $('#kstSag');
  if (kst.yeni) { kstYeniCiz(); return; }
  const L = kst.son - kst.bas, L0 = kst.cS - kst.cB, d = Math.round((L - L0) * 10) / 10;
  el.innerHTML = `<div class="kst-ust"><h2>Kesit</h2><span class="kst-sure">Süre <b>${kstSn(L)} sn</b>${Math.abs(d) >= 0.1 ? ` <span class="fark">(${d > 0 ? '+' : ''}${kstSn(d)} sn)</span>` : ''}${cur.sure ? ` · short hedefi ${esc(cur.sure)}` : ''}</span></div>` +
    `<div class="kst-dug"><button class="d2" data-kst="oyna">Kesiti oynat</button><button class="d2" data-kst="bas">Başını dinle</button><button class="d2" data-kst="son">Sonunu dinle</button></div>` +
    `<div><div class="kst-cub" id="kstCub" aria-label="Kesit aralığı"></div><div class="kst-ince"><span>Başı ${kz(kst.bas)} <button data-kin="bas:-0.2" aria-label="Başı 0,2 sn önce">−</button><button data-kin="bas:0.2" aria-label="Başı 0,2 sn sonra">+</button></span><span>Sonu ${kz(kst.son)} <button data-kin="son:-0.2" aria-label="Sonu 0,2 sn önce">−</button><button data-kin="son:0.2" aria-label="Sonu 0,2 sn sonra">+</button></span><span>Ham çekimde ${kz(kst.bas)} – ${kz(kst.son)}</span></div></div>` +
    `<div class="kst-metin" id="kstMetin"></div>` +
    `<div class="kst-alt"><textarea id="kstNot" placeholder="Claude'a bu kesit için bir şey söylemek istersen" aria-label="Kesit notu">${esc(kst.not)}</textarea>` +
    `<div class="sat"><button class="d2 birincil" data-kst="kaydet">Kaydet</button><button class="d2" data-kst="sifirla">Claude'un haline dön</button><span class="kst-durum" id="kstDurum"></span></div></div>`;
  kstCubCiz(); kstMetinCiz(); kstDurumYaz(); kstTcYaz();
}
const kz = t => { const m = Math.floor(t / 60), s_ = t - m * 60; return `${m}:${s_ < 10 ? '0' : ''}${s_.toFixed(1).replace('.', ',')}`; };
function kstCubCiz() {
  const c = $('#kstCub'); if (!c || kst.yeni) return;
  const [a, b] = kst.pen, W = b - a, x = t => ((t - a) / W * 100).toFixed(3) + '%';
  let et = ''; for (let t = Math.ceil(a / 10) * 10; t <= b; t += 10) et += `<span class="ket" style="left:${x(t)}">${kz(t).replace(/,\d$/, '')}</span>`;
  c.innerHTML = `<span class="ilk" style="left:${x(kst.cB)};width:${((kst.cS - kst.cB) / W * 100).toFixed(3)}%"></span><span class="ic" style="left:${x(kst.bas)};width:${((kst.son - kst.bas) / W * 100).toFixed(3)}%"></span>` +
    `<span class="tm" data-tm="bas" role="slider" tabindex="0" aria-label="Kesitin başı" aria-valuetext="${kz(kst.bas)}" style="left:${x(kst.bas)}"></span><span class="tm" data-tm="son" role="slider" tabindex="0" aria-label="Kesitin sonu" aria-valuetext="${kz(kst.son)}" style="left:${x(kst.son)}"></span>` +
    `<span class="bas" id="kstBas"></span>${et}`;
  kstBasYaz();
}
function kstBasYaz() { const b = $('#kstBas'); if (!b || !kst || kst.yeni) return; const [a, e] = kst.pen; b.style.left = ((Math.max(a, Math.min(e, kv.currentTime)) - a) / (e - a) * 100) + '%'; }
function kstMetinCiz() {
  const el = $('#kstMetin'); if (!el) return;
  const d = kst.ana.dokum, ix = kstKelimeler(), shs = shortlari(kst.ana).filter(x => x.duraklar && x.duraklar.kesit && x.duraklar.kesit.bas != null);
  const kimde = i => { const t = d[i][1]; const x = shs.find(y => t >= y.duraklar.kesit.bas && t < y.duraklar.kesit.son); return x || null; };
  let h = '<p>', onceki = null, sonKim = null;
  ix.forEach((i, j) => {
    const w = d[i];
    if (onceki != null && w[1] - d[onceki][2] > 1.4) h += '</p><p>';
    if (j === 0 || (onceki != null && w[1] - d[onceki][2] > 1.4)) h += `<span class="zc">${kz(w[1]).replace(/,\d$/, '')}</span>`;
    let cls = 'kw';
    if (!kst.yeni && w[1] >= kst.bas - 0.05 && w[2] <= kst.son + 0.05) cls += ' ic';
    if (kst.yeni) {
      const A = kst.bas, B = kst.son;
      if (A != null && B != null && w[1] >= A - 0.05 && w[2] <= B + 0.05) cls += ' ic';
      else if (A != null && B == null && Math.abs(w[1] - A) < 0.02) cls += ' ic';
      const k = kimde(i); if (k) { cls += ' var'; if (k !== sonKim) h += `<span class="kno">${esc(k.no || k.ad)}</span>`; } sonKim = k;
    }
    h += `<span class="${cls}" data-kw="${i}">${esc(w[0])}</span> `;
    onceki = i;
  });
  el.innerHTML = h + '</p>';
}
function kstDurumYaz() {
  const el = $('#kstDurum'); if (!el || kst.yeni) return;
  const k = bul('kesit', cur.id), degisti = kstSimdi() !== kst.kayitli;
  let t = '', sende = false;
  if (degisti) { t = 'Kaydedilmedi'; sende = true; }
  else if (k && k.durum === 'yapildi') t = 'Yapıldı' + (k.surum ? ', ' + k.surum : '');
  else if (k && k.durum === 'yapilmadi') t = 'Yapılmadı' + (k.cevap ? ': ' + k.cevap : '');
  else if (k) t = "Kaydedildi; Claude \"devam\"da kesiti ham çekimden yeniden keser";
  el.textContent = t; el.classList.toggle('sende', sende);
}
function kstTcYaz() {
  const t = kv.currentTime, el = $('#kstTc'); if (!el || !kst) return;
  el.textContent = kst.yeni ? kz(t) : `${kz(Math.max(0, t - kst.bas))} / ${kz(kst.son - kst.bas)} · ham ${kz(t)}`;
  $('#kstIkon').innerHTML = kv.paused ? PLAY : PAUSE; $('#kstOyn').setAttribute('aria-label', kv.paused ? 'Kesiti oynat' : 'Durdur');
  const d = kst.ana.dokum, su = $('#kstMetin .kw.su'), i = d.findIndex(w => t >= w[1] && t < w[2] + 0.05);
  if (su && +su.dataset.kw !== i && !kv.paused) su.classList.remove('su');
  if (i >= 0 && !kv.paused) { const e = $(`#kstMetin [data-kw="${i}"]`); if (e && !e.classList.contains('su')) { e.classList.add('su'); if (kst.yeni) e.scrollIntoView({ block: 'nearest' }); } }
  kstBasYaz();
}
let kstBit = null;
function kstOyna(a, b) {
  if (a == null) return;
  kstBit = b; kv.currentTime = a; const p = kv.play(); if (p && p.catch) p.catch(() => {});
  requestAnimationFrame(kstDongu);
}
function kstDongu() {
  if (!kst) return;
  if (kstBit != null && kv.currentTime >= kstBit) { kv.pause(); kstBit = null; }
  kstTcYaz();
  if (!kv.paused) requestAnimationFrame(kstDongu);
}
function kstKelimeSinir(t, uc) {
  const d = kst.ana.dokum; let en = null, ed = 1e9;
  d.forEach(w => { const x = uc === 'bas' ? w[1] : w[2], f = Math.abs(x - t); if (f < ed) { ed = f; en = x; } });
  return en == null ? t : Math.round(en * 100) / 100;
}
function kstAyar(uc, t, sinir) {
  t = sinir ? kstKelimeSinir(t, uc) : Math.round(t * 100) / 100;
  if (uc === 'bas') kst.bas = Math.max(0, Math.min(t, kst.son - 1));
  else kst.son = Math.min(kst.ana.vekil916.sure, Math.max(t, kst.bas + 1));
  const [a, b] = kst.pen;
  if (kst.bas < a + 5 || kst.son > b - 5) kst.pen = [Math.max(0, Math.min(a, kst.bas - KST_PAY)), Math.max(b, kst.son + KST_PAY)];
  kstSagCiz();
}
function kstYeniCiz() {
  const el = $('#kstSag'), oner = veri.kesit.filter(k => k.yeni && k.video === kst.ana.id).sort((a, b) => a.bas - b.bas);
  const A = kst.bas, B = kst.son, secili = A != null && B != null;
  el.innerHTML = `<div class="kst-ust"><h2>Yeni kesit</h2><span class="kst-sure">${secili ? `Seçilen <b>${kstSn(B - A)} sn</b> · ham çekimde ${kz(A)} – ${kz(B)}` : A != null ? 'Kesitin sonu olacak kelimeye tıkla' : 'Kesitin başı olacak kelimeye tıkla'}</span></div>` +
    `<div class="kst-ara"><input id="kstAra" placeholder="Scriptte ara" aria-label="Scriptte ara" value="${esc(kst.ara)}" autocomplete="off"><button class="d2" data-kst="ara">Bul</button></div>` +
    `<div class="kst-metin" id="kstMetin"></div>` +
    `<div class="kst-alt">${secili ? `<div class="kst-dug"><button class="d2" data-kst="yoyna">Seçileni oynat</button><button class="d2" data-kst="ytemizle">Seçimi kaldır</button></div>` : ''}` +
    `<textarea id="kstNot" placeholder="Bu kesit için Claude'a not (başlık önerisi, tarz…)" aria-label="Yeni kesit notu">${esc(kst.not)}</textarea>` +
    `<div class="sat"><button class="d2 birincil" data-kst="oner" ${secili ? '' : 'disabled'}>Kesit olarak öner</button><span class="kst-durum">Altı çizili yerler mevcut shortların kesitleri.</span></div></div>` +
    (oner.length ? `<div class="kst-oneri"><h3 class="mini">Önerdiğin kesitler</h3><ul>${oner.map(k => `<li><button data-kgit="${esc(k.id)}">${kz(k.bas)}</button><span>${esc(k.ad || '')}</span><small>${kstSn(k.son - k.bas)} sn · ${k.durum === 'yapildi' ? 'Claude açtı' : "Claude'da"}</small><button data-ksil="${esc(k.id)}">${k.id === kst.silOnay ? 'Emin misin?' : 'Sil'}</button></li>`).join('')}</ul></div>` : '');
  kstMetinCiz(); kstTcYaz();
}
$('#kstOyn').addEventListener('click', () => {
  if (!kst) return;
  if (!kv.paused) { kv.pause(); kstTcYaz(); return; }
  if (kst.yeni) { if (kst.bas != null && kst.son != null) kstOyna(kst.bas, kst.son); else { kstBit = null; kv.play().catch(() => {}); requestAnimationFrame(kstDongu); } return; }
  const t = kv.currentTime; kstOyna(t >= kst.bas && t < kst.son - 0.3 ? t : kst.bas, kst.son);
});
kv.addEventListener('seeked', () => kstTcYaz());
kv.addEventListener('pause', () => kstTcYaz());
$('#gKst').addEventListener('click', e => {
  const t = e.target; if (!kst) return;
  const b = t.closest('[data-kst]');
  if (b) {
    const k = b.dataset.kst;
    if (k === 'oyna') kstOyna(kst.bas, kst.son);
    else if (k === 'bas') kstOyna(kst.bas, Math.min(kst.son, kst.bas + 5));
    else if (k === 'son') kstOyna(Math.max(kst.bas, kst.son - 5), kst.son);
    else if (k === 'yoyna') kstOyna(kst.bas, kst.son);
    else if (k === 'ytemizle') { kst.bas = kst.son = null; kstSagCiz(); }
    else if (k === 'sifirla') { kst.bas = kst.cB; kst.son = kst.cS; kst.pen = [Math.max(0, kst.bas - KST_PAY), kst.son + KST_PAY]; kstSagCiz(); }
    else if (k === 'kaydet') {
      if (kstSimdi() === kst.kayitli) return;
      kst.kayitli = kstSimdi();
      yaz('kesit', cur.id, temiz({ short: cur.id, video: kst.ana.id, bas: kst.bas, son: kst.son, not: (kst.not || '').trim() || undefined, zaman: simdiISO() }));
      kstDurumYaz();
    } else if (k === 'oner') {
      if (kst.bas == null || kst.son == null) return;
      const d = kst.ana.dokum, ad = d.filter(w => w[1] >= kst.bas - 0.05 && w[2] <= kst.son + 0.05).slice(0, 9).map(w => w[0]).join(' ');
      const id = kst.ana.id + '__k' + Date.now().toString(36);
      yaz('kesit', id, temiz({ video: kst.ana.id, yeni: true, bas: kst.bas, son: kst.son, ad, not: (kst.not || '').trim() || undefined, zaman: simdiISO() }));
      kst.bas = kst.son = null; kst.not = ''; kstSagCiz();
    } else if (k === 'ara') kstAra();
    return;
  }
  const kn = t.closest('[data-kin]');
  if (kn) { const [uc, d] = kn.dataset.kin.split(':'); kstAyar(uc, kst[uc] + parseFloat(d), false); return; }
  const kg = t.closest('[data-kgit]'); if (kg) { const k = bul('kesit', kg.dataset.kgit); if (k) { kst.bas = k.bas; kst.son = k.son; kstSagCiz(); const e2 = $('#kstMetin .kw.ic'); if (e2) e2.scrollIntoView({ block: 'center' }); kv.currentTime = k.bas; } return; }
  const ks = t.closest('[data-ksil]');
  if (ks) { const id = ks.dataset.ksil; if (kst.silOnay === id) { kst.silOnay = null; sil('kesit', id); } else { kst.silOnay = id; kstSagCiz(); } return; }
  const w = t.closest('[data-kw]');
  if (w) {
    const i = +w.dataset.kw, x = kst.ana.dokum[i];
    if (kst.yeni) {
      if (kst.bas == null || kst.son != null) { kst.bas = x[1]; kst.son = null; }
      else if (x[2] <= kst.bas) { kst.son = kst.bas; kst.bas = x[1]; const d = kst.ana.dokum, j = d.findIndex(y => Math.abs(y[1] - kst.son) < 0.02); kst.son = j >= 0 ? d[j][2] : kst.son; }
      else kst.son = x[2];
      kv.currentTime = x[1]; kstSagCiz(); return;
    }
    const orta = (kst.bas + kst.son) / 2;
    if (x[1] < orta) kstAyar('bas', x[1], false); else kstAyar('son', x[2], false);
    kv.currentTime = x[1] < orta ? kst.bas : Math.max(kst.bas, kst.son - 3);
  }
});
$('#gKst').addEventListener('input', e => { if (!kst) return; if (e.target.id === 'kstNot') { kst.not = e.target.value; kstDurumYaz(); } if (e.target.id === 'kstAra') kst.ara = e.target.value; });
$('#gKst').addEventListener('keydown', e => {
  if (!kst) return;
  if (e.target.id === 'kstAra' && e.key === 'Enter') { e.preventDefault(); kstAra(); return; }
  const tm = e.target.closest('[data-tm]');
  if (tm && (e.key === 'ArrowLeft' || e.key === 'ArrowRight')) { e.preventDefault(); const uc = tm.dataset.tm; kstAyar(uc, kst[uc] + (e.key === 'ArrowLeft' ? -1 : 1) * (e.shiftKey ? 1 : 0.1), false); const n = $(`#kstCub [data-tm="${uc}"]`); if (n) n.focus(); }
});
function kstAra() {
  const q = (kst.ara || '').trim().toLocaleLowerCase('tr'); if (!q) return;
  const d = kst.ana.dokum, n = q.split(/\s+/), bas = kst.araI != null ? kst.araI + 1 : 0;
  const es = i => n.every((p, j) => d[i + j] && d[i + j][0].toLocaleLowerCase('tr').replace(/[.,!?;:“”"'’]/g, '').startsWith(p.replace(/[.,!?;:“”"'’]/g, '')));
  let i = -1; for (let j = 0; j < d.length; j++) { const k = (bas + j) % d.length; if (es(k)) { i = k; break; } }
  if (i < 0) return;
  kst.araI = i; const e = $(`#kstMetin [data-kw="${i}"]`); if (e) { e.scrollIntoView({ block: 'center' }); e.classList.add('su'); setTimeout(() => e.classList.remove('su'), 1200); }
  kv.currentTime = d[i][1] + 0.01;
}
$('#gKst').addEventListener('pointerdown', e => {
  const tm = e.target.closest('[data-tm]'); if (!tm || !kst) return;
  e.preventDefault(); kstTut = tm.dataset.tm; tm.classList.add('tut'); tm.setPointerCapture(e.pointerId);
});
$('#gKst').addEventListener('pointermove', e => {
  if (!kstTut || !kst) return;
  const c = $('#kstCub'), r = c.getBoundingClientRect(), [a, b] = kst.pen;
  const t = a + Math.max(0, Math.min(1, (e.clientX - r.left) / r.width)) * (b - a);
  if (kstTut === 'bas') kst.bas = Math.max(0, Math.min(t, kst.son - 1)); else kst.son = Math.max(t, kst.bas + 1);
  const x = q => ((q - a) / (b - a) * 100).toFixed(3) + '%';
  const tm = $(`#kstCub [data-tm="${kstTut}"]`); if (tm) tm.style.left = x(kst[kstTut]);
  const ic = $('#kstCub .ic'); if (ic) { ic.style.left = x(kst.bas); ic.style.width = ((kst.son - kst.bas) / (b - a) * 100).toFixed(3) + '%'; }
  kv.currentTime = kst[kstTut];
});
$('#gKst').addEventListener('pointerup', () => { if (!kstTut || !kst) return; const uc = kstTut; kstTut = null; kstAyar(uc, kst[uc], true); });

// ---------- zaman çizgisi (şerit, 23 Kas) ----------""")

# Shorts başlığındaki "Yeni kesit"
rep("$('#serit').addEventListener('click', e => {",
    "document.addEventListener('click', e => { const y = e.target.closest('[data-yenikesit]'); if (y) { const x = vbul(y.dataset.yenikesit); if (x) sec(x, 'kesitler'); } });\n$('#serit').addEventListener('click', e => {")
rep("window.__pano = { veri, yenile, oyn:", "window.__pano = { veri, yenile, kst: () => kst && { bas: kst.bas, son: kst.son, yeni: kst.yeni, t: kv.currentTime, src: kv.el.src.split('/').pop(), paused: kv.paused }, oyn:")

rep("const DAD = Object.fromEntries(DURAK_L.concat(DURAK_S, [['pipeline', 'Pipeline']]));",
    "const DAD = Object.fromEntries(DURAK_L.concat(DURAK_S, [['pipeline', 'Pipeline'], ['kesitler', 'Yeni kesit']]));")
rep("      : G.tip === 'kareler' && ked ?",
    "      : gor === 'kesitler' ? `<span>Shorts</span><span aria-hidden=\"true\">›</span><b>Yeni kesit</b>`\n      : G.tip === 'kareler' && ked ?")
open(P, 'w', encoding='utf-8').write(s)
print('kesit yaması uygulandı:', len(s), 'bayt')
