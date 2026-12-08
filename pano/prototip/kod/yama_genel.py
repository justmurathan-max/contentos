#!/usr/bin/env python3
"""22 Kas gece yaması 2: video açılınca görsel genel bakış (Long ve Shorts), konum satırı."""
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
    global s
    assert s.count(bas) == 1, ('bas', bas[:80])
    i = s.index(bas); j = s.index(son, i)
    s = s[:i] + new + s[j:]

# ---------- CSS ----------
rep(".bekbos{margin:0;font-size:13px;color:var(--sol)}",
r""".bekbos{margin:0;font-size:13px;color:var(--sol)}
/* genel bakış: Long ve Shorts */
.app.genis{grid-template-columns:220px minmax(0,1fr)}
.app.genis .sag{display:none}
.gbas{display:flex;align-items:baseline;gap:14px;margin-bottom:22px}
.gbas h2{margin:0;font-size:30px;line-height:1.1;font-stretch:112%}
.gbas .tc{color:var(--sol)}
.gb{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:40px;align-items:start}
.bolum h3{display:flex;align-items:center;gap:10px;margin:0 0 14px;font-size:20px;line-height:1.2}
.bolum h3 small{font-size:14px;font-weight:500;color:var(--sol)}
.spill{display:inline-flex;align-items:center;height:22px;padding:0 9px;border-radius:11px;background:var(--kirD);color:#fff;font-size:12px;font-weight:600}
.lkart{position:relative;display:block;width:100%;aspect-ratio:16/9;padding:0;border:0;border-radius:8px;overflow:hidden;background:#000;box-shadow:0 0 0 1px var(--c1)}
.lkart video,.lkart img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.lkart:hover{box-shadow:0 0 0 2px var(--ink2)}
.lkart .et2{position:absolute;left:12px;top:12px;padding:3px 9px;border-radius:4px;background:rgba(5,5,5,.78);font-size:12px;font-weight:600}
.lkart .oy{position:absolute;left:50%;top:50%;width:56px;height:56px;margin:-28px 0 0 -28px;border-radius:50%;background:rgba(249,249,249,.92);display:grid;place-items:center;color:var(--bg);transition:opacity .15s}
.lkart .oy svg{width:18px;height:18px;margin-left:3px}
.lkart:hover .oy{opacity:0}
.lkart.bosk{border:1px dashed var(--c3);box-shadow:none;background:var(--yuz)}
.lkart .bosy{position:absolute;inset:0;display:grid;place-items:center;font-size:14px;color:var(--sol)}
.ray{list-style:none;display:flex;margin:20px 0 0;padding:0}
.ray li{flex:1;position:relative;min-width:0}
.ray li::before{content:'';position:absolute;top:8px;left:-50%;width:100%;height:2px;background:var(--c2)}
.ray li:first-child::before{display:none}
.ray li.gecti::before,.ray li.onay::before,.ray li.simdi::before,.ray li.sende::before{background:var(--ink2)}
.ray button{position:relative;display:flex;flex-direction:column;align-items:center;gap:8px;width:100%;padding:0;border:0;background:none;color:var(--sis);font-size:12px}
.ray i{display:block;width:18px;height:18px;border-radius:50%;border:2px solid var(--c3);background:var(--bg)}
.ray .gecti i,.ray .onay i{background:var(--ink2);border-color:var(--ink2)}
.ray .simdi i{border-color:var(--ink);box-shadow:0 0 0 3px rgba(249,249,249,.15)}
.ray .sende i{background:var(--kirD);border-color:var(--kirD);box-shadow:0 0 0 4px rgba(224,5,0,.24)}
.ray span{max-width:100%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ray .gecti span,.ray .onay span,.ray .simdi span{color:var(--ink2)}
.ray .sende span{color:var(--kir);font-weight:600}
.ray button:hover span{color:var(--ink)}
.eylemler{list-style:none;margin:22px 0 0;padding:0;display:flex;flex-direction:column;gap:8px}
.eylem{display:grid;grid-template-columns:8px minmax(0,1fr) auto;gap:12px;align-items:center;width:100%;padding:12px 12px 12px 14px;border:1px solid var(--kirKc);border-radius:8px;background:var(--kirK);text-align:left}
.eylem .nk{width:8px;height:8px;border-radius:50%;background:var(--kir)}
.eylem b{display:block;font-size:14px}.eylem small{display:block;margin-top:1px;font-size:12px;color:var(--ink2)}
.eylem .git2{height:32px;padding:0 12px;border-radius:6px;background:var(--kirD);color:#fff;font-size:13px;font-weight:600;display:grid;place-items:center;white-space:nowrap}
.eylem:hover .git2{background:var(--kir)}
.bekbilgi{margin:22px 0 0;font-size:14px;color:var(--sol)}
.sizg{display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:18px 12px}
.skart{display:block;width:100%;padding:0;border:0;background:none;text-align:left}
.skv{position:relative;aspect-ratio:9/16;border-radius:6px;overflow:hidden;background:#000 center/cover no-repeat;box-shadow:0 0 0 1px var(--c1)}
.skv video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.skv .no2{position:absolute;left:8px;bottom:7px;font-size:14px;font-weight:700;text-shadow:0 1px 8px rgba(0,0,0,.9)}
.skv .dur{position:absolute;left:7px;top:7px;height:22px;padding:0 8px;border-radius:11px;font-size:11.5px;font-weight:600;display:grid;place-items:center;background:rgba(5,5,5,.8);color:var(--ink2)}
.skv .dur.sende{background:var(--kirD);color:#fff}
.skart:hover .skv{box-shadow:0 0 0 2px var(--ink2)}
.skart b{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;margin-top:8px;font-size:12.5px;font-weight:600;line-height:1.35;color:var(--ink2)}
.sbos{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;max-width:380px}
.sbos span{aspect-ratio:9/16;border:1px dashed var(--c3);border-radius:6px}
.sbos+p{margin:12px 0 0;font-size:14px;color:var(--sol)}
.kirinti{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:-6px 0 14px;font-size:13px;color:var(--sol);flex:none}
.kirinti button{padding:0;border:0;background:none;color:var(--ink2);font-weight:600;text-decoration:underline dotted var(--c4);text-underline-offset:4px}
.kirinti button:hover{color:var(--ink)}
.kirinti b{color:var(--ink);font-weight:600}""")
rep("#gTarz,#gBilgi,#gHam,#gPipe{overflow:visible;padding:0}\n",
    "#gTarz,#gBilgi,#gHam,#gPipe{overflow:visible;padding:0}\n.gb{grid-template-columns:1fr;gap:32px}.app.genis{grid-template-columns:minmax(0,1fr)}\n")
rep("@media (max-width:600px){.sr{grid-template-columns:1fr;gap:8px}",
    "@media (max-width:600px){.sizg{grid-template-columns:repeat(3,minmax(0,1fr))}.ray button{font-size:10px}.gbas h2{font-size:24px}.sr{grid-template-columns:1fr;gap:8px}")

# ---------- HTML ----------
rep('<main class="orta" id="orta">\n<div class="gor" id="gOyn">',
    '<main class="orta" id="orta">\n<nav class="kirinti gizli" id="kirinti" aria-label="Konum"></nav>\n<div class="gor" id="gOyn">')

# ---------- JS ----------
# liste alt yazısı: kaç iş sende
rep("""  const s = durakSira(x).filter(([d]) => durakDurum(x, d) === 'sende').map(([, a]) => a);
  const sh = x.ana ? 0 : shortlari(x).filter(sendeMi).length;
  if (sh) s.push(sh + ' short');
  if (s.length) return ['sende', 'Sende: ' + s.join(', ')];""",
"""  const n = durakSira(x).filter(([d]) => durakDurum(x, d) === 'sende').length + (x.ana ? 0 : shortlari(x).filter(sendeMi).length);
  if (n) return ['sende', n + ' iş sende'];""")
# genel bakışta sağ panel ve akış çubuğu yok; konum satırı
rep("  $('#sPipe').classList.toggle('gizli', t !== 'pipeline');",
    "  $('#sPipe').classList.add('gizli');\n  $('#ek-inceleme').classList.toggle('genis', t === 'pipeline');")
rep("  baslikYaz();\n  if (t === 'oynatici') oynaticiKur();",
    "  baslikYaz(); kirintiCiz();\n  if (t === 'oynatici') oynaticiKur();")
rep("""  if (cur.akis == null && !cur.yerel) { el.classList.add('gizli'); return; }""",
    """  $('#akisBas').classList.add('gizli');
  if (gor === 'pipeline' || (cur.akis == null && !cur.yerel)) { el.classList.add('gizli'); return; }""")
rep("""  const b = $('#akisBas'), ana = cur.ana ? vbul(cur.ana) : null;
  b.classList.toggle('gizli', !pipeVar(cur) && !ana);
  b.textContent = ana ? '← ' + ana.ad : 'Pipeline';
  b.setAttribute('aria-pressed', String(gor === 'pipeline'));
  b.setAttribute('aria-label', ana ? ana.ad + ' pipeline\\'ına dön' : 'Pipeline');""", "")
rep("""  $$('#gTarz video').forEach(x => { if (!x.paused) x.pause(); });""",
    """  $$('#gTarz video, #gPipe video').forEach(x => { if (!x.paused) x.pause(); });""")

rep_arasi("function pipeCiz() {", "// ---------- durak bilgisi ve yol ----------",
r"""function ilkSende(x) { const s = durakSira(x).find(([d]) => durakDurum(x, d) === 'sende'); return s ? s[0] : null; }
function klipBul(x) { if (x.klip) return x.klip; const g = x.duraklar && (x.duraklar[akisK(x)] || Object.values(x.duraklar).find(q => q.src)); return (g && g.src) || ''; }
function eylemAd(x, d) {
  const g = x.duraklar && x.duraklar[d]; if (!g) return 'Aç';
  if (d === 'harita') return 'Türleri onayla';
  return ({ kesim: 'Kesimleri seç', ses: 'Sesleri seç', ham: 'Formu tamamla', tarz: 'Tarz seç', oynatici: 'İzle' })[g.tip] || 'Aç';
}
const SDUR = { kesit: 'Kesit seç', tarz: 'Tarz seç', pilot: 'Pilotu onayla', short: 'Onayla' };
function kirintiCiz() {
  const el = $('#kirinti');
  if (!G || G.tip === 'pipeline' || cur.yerel) { el.classList.add('gizli'); return; }
  const ana = cur.ana ? vbul(cur.ana) : cur;
  el.innerHTML = `<button data-genel="${esc(ana ? ana.id : cur.id)}">${esc(ana ? ana.ad : cur.ad)}</button><span aria-hidden="true">›</span>` +
    (cur.ana ? `<span>Shorts</span><span aria-hidden="true">›</span><b>Short ${esc(cur.no || '')}</b>` : `<span>Long</span><span aria-hidden="true">›</span><b>${esc(DAD[gor] || gor)}</b>`);
  el.classList.remove('gizli');
}
// genel bakış: solda Long (kapak, durak rayı, sende olanlar), sağda Shorts (dikey kartlar)
function pipeCiz() {
  const x = cur, a = akisK(x), sh = shortlari(x), shS = sh.filter(sendeMi).length;
  const sendeL = durakSira(x).filter(([d]) => durakDurum(x, d) === 'sende');
  const ag = x.duraklar && a && x.duraklar[a];
  const hedef = ag ? a : (ilkSende(x) || (x.duraklar ? Object.keys(x.duraklar)[0] : 'ham'));
  const et = a ? (DAD[a] || a) + (ag && ag.surum && ag.tip !== 'ham' ? ' ' + ag.surum : '') : '';
  const kl = klipBul(x), kp = x.kapak || x.thumb || '';
  const lkart = x.taslak
    ? `<button class="lkart bosk" data-ac="ham" aria-label="Ham durağını aç"><span class="et2">Ham</span><span class="bosy">Ham dosyalar bekleniyor</span></button>`
    : `<button class="lkart" data-ac="${esc(hedef)}" aria-label="${esc(et || 'Long')} aç">${kl ? `<video muted loop playsinline preload="none"${kp ? ` poster="${esc(kp)}"` : ''} src="${esc(kl)}"></video>` : (kp ? `<img src="${esc(kp)}" alt="">` : '')}${et ? `<span class="et2">${esc(et)}</span>` : ''}<span class="oy">${UC}</span></button>`;
  const ray = `<ol class="ray">${durakSira(x).map(([d, ad]) => { const st = durakDurum(x, d); return `<li class="${st}"><button data-gor="${d}" aria-label="${ad}: ${DURUM_AD[st]}"><i></i><span>${ad}</span></button></li>`; }).join('')}</ol>`;
  const eylem = sendeL.length
    ? `<ul class="eylemler">${sendeL.map(([d, ad]) => `<li><button class="eylem" data-gor="${d}"><span class="nk"></span><span><b>${ad}</b><small>${esc(durakDetay(x, d))}</small></span><span class="git2">${eylemAd(x, d)}</span></button></li>`).join('')}</ul>`
    : `<p class="bekbilgi">${x.taslak ? 'Claude dosyalara bakacak.' : a ? "Şu an Claude'da: " + esc(DAD[a] || a) : ''}</p>`;
  const skart = v => {
    const sd = ilkSende(v), dur = sd ? SDUR[sd] : (v.bitti ? 'Bitti' : "Claude'da");
    return `<button class="skart" data-short="${esc(v.id)}"><div class="skv"${v.kapak || v.thumb ? ` style="background-image:url('${esc(v.kapak || v.thumb)}')"` : ''}>${v.klip ? `<video muted loop playsinline preload="none" src="${esc(v.klip)}"></video>` : ''}<span class="dur${sd ? ' sende' : ''}">${dur}</span><span class="no2">${esc(v.no || '')}</span></div><b>${esc(v.alt || v.ad)}</b></button>`;
  };
  $('#gPipe').innerHTML = `<div class="gbas"><h2>${esc(x.ad)}</h2>${x.sure ? `<span class="tc">${esc(x.sure)}</span>` : ''}</div><div class="gb">` +
    `<section class="bolum" aria-label="Long"><h3>Long${sendeL.length ? `<span class="spill">${sendeL.length} sende</span>` : ''}</h3>${lkart}${ray}${eylem}</section>` +
    `<section class="bolum" aria-label="Shorts"><h3>Shorts${sh.length ? ` <small>${sh.length}</small>` : ''}${shS ? `<span class="spill">${shS} sende</span>` : ''}</h3>` +
    (sh.length ? `<div class="sizg">${sh.map(skart).join('')}</div>` : '<div class="sbos" aria-hidden="true"><span></span><span></span><span></span></div><p>Kesitler hazır olunca burada.</p>') +
    '</section></div>';
}

""")

rep_arasi("$('#gPipe').addEventListener('click', e => {", "$('#sPipe').addEventListener('click'",
r"""$('#gPipe').addEventListener('click', e => {
  const s = e.target.closest('[data-short]'); if (s) { const v = vbul(s.dataset.short); if (v) sec(v, ilkSende(v) || undefined); return; }
  const l = e.target.closest('[data-ac]'); if (l) { sec(cur, l.dataset.ac || undefined); return; }
  const k = e.target.closest('[data-gor]'); if (k) sec(cur, k.dataset.gor);
});
$('#gPipe').addEventListener('pointerover', e => {
  if (e.pointerType !== 'mouse' || (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches)) return;
  const k = e.target.closest('.lkart, .skart'); const vd = k && k.querySelector('video'); if (vd && vd.paused) { const p = vd.play(); if (p && p.catch) p.catch(() => {}); }
});
$('#gPipe').addEventListener('pointerout', e => { const k = e.target.closest('.lkart, .skart'); if (k && !k.contains(e.relatedTarget)) { const vd = k.querySelector('video'); if (vd && !vd.paused) vd.pause(); } });
$('#kirinti').addEventListener('click', e => { const b = e.target.closest('[data-genel]'); if (b) sec(vbul(b.dataset.genel), 'pipeline'); });
""")

open(P, 'w', encoding='utf-8').write(s)
print('genel tamam', len(s))
