#!/usr/bin/env python3
"""2 Ara yaması 2: Kesim ekranında Kesim | Script görünümü (videonun `kesim.script` alanı varsa).
Script görünümü prompter scriptini paragraf paragraf gösterir: videoda olan cümle düz, farklı söylenen
noktalı altı çizili ve yanında videodaki hali, çekilmemiş cümle kırmızı zeminli. Üstte çekilmeyen yerlerin listesi.
Veri: kesim.script = {ozet: {cumle, var, farkli, yok, yuzde}, bloklar: [{tur: bas|alt|p|prompt, t?, c?: [{t, d: var|farkli|yok, v?, soz?}]}]}.
yama_hamkesim.py'den sonra."""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(K, 'sablon.html')
s = open(P, encoding='utf-8').read()
if 'kesimScriptCiz' in s:
    raise SystemExit('yama_script zaten uygulanmış')

def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:90])
    s = s.replace(old, new)

# ---------- CSS ----------
rep(".metin p{margin:0 0 14px}",
    """.metin p{margin:0 0 14px}
.kgor{margin-top:14px;align-self:flex-start;width:max-content}
.metin h4{margin:22px 0 8px;font-size:12px;font-weight:600;color:var(--sol)}
.sc-v{color:var(--ink2)}
.sc-f{text-decoration:underline dotted var(--sol);text-underline-offset:5px}
.sc-soz{display:inline;margin:0 4px 0 2px;font-size:12.5px;color:var(--sol);font-style:italic}
.sc-y{background:var(--kirK);box-shadow:0 0 0 2px var(--kirK);color:#F1B9B6;border-radius:2px}
.sc-et{display:inline-block;margin-right:6px;padding:0 6px;border-radius:3px;background:var(--kir);color:#fff;font-size:11px;font-weight:700;line-height:18px;vertical-align:2px;font-style:normal}
.metin p.sc-prompt{padding:10px 14px;border-left:2px solid var(--c4);background:var(--yuz2);border-radius:0 6px 6px 0}
.sc-ozet{margin:4px 0 18px;padding:12px 14px;border:1px solid var(--kirKc);border-radius:8px;background:rgba(253,45,45,.05);font-size:13.5px;line-height:1.55}
.sc-ozet b{color:var(--ink)}
.sc-ozet ol{margin:8px 0 0;padding-left:20px}
.sc-ozet li{margin:3px 0}
.sc-ozet button{padding:0;border:0;background:none;color:var(--ink);text-decoration:underline;text-underline-offset:3px;font:inherit;cursor:pointer}""")

# ---------- HTML ----------
rep("""<p class="kbilgi" id="kBilgi"></p>
<div class="metin" id="kMetin"></div>""",
    """<span class="dinle kgor gizli" id="kGor" role="group" aria-label="Görünüm"><button data-kgor="kesim" aria-pressed="true">Kesim</button><button data-kgor="script" aria-pressed="false">Script</button></span>
<p class="kbilgi" id="kBilgi"></p>
<div class="metin" id="kMetin"></div>
<div class="metin gizli" id="kScript"></div>""")

# ---------- JS ----------
rep("""  if (kesimCizili !== cur.id + K.oneri) { kesimMetin(); kesimCizili = cur.id + K.oneri; }
  kesimDurum();""",
    """  if (kesimCizili !== cur.id + K.oneri) { kesimMetin(); kesimCizili = cur.id + K.oneri; scriptCizili = null; }
  kesimGorunum();
  kesimDurum();""")

rep("""function kesimMetin() {""",
    """let kesGor = 'kesim', scriptCizili = null;
function kesimGorunum() {
  const K = cur.kesim, var_ = !!K.script, sc = var_ && kesGor === 'script';
  $('#kGor').classList.toggle('gizli', !var_);
  $$('#kGor [data-kgor]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.kgor === (sc ? 'script' : 'kesim'))));
  $('#kMetin').classList.toggle('gizli', sc);
  $('#kScript').classList.toggle('gizli', !sc);
  if (sc) {
    const o = K.script.ozet;
    $('#kBilgi').textContent = `Senaryo videoda %${o.yuzde} oranında var. Düz yazılı cümleler videoda; altı noktalı olanlar farklı söylenmiş, yanında videodaki hali; kırmızı zeminliler çekimde hiç yok.`;
    if (scriptCizili !== cur.id + K.oneri) { kesimScriptCiz(); scriptCizili = cur.id + K.oneri; }
  }
}
function kesimScriptCiz() {
  const S = cur.kesim.script, o = S.ozet;
  // çekilmeyen yerler: art arda gelen 'yok' cümleleri, bölümü ve öncesindeki cümlenin videodaki yeri
  const yerler = []; let bol = '', onceV = '', acik = null, no = 0;
  S.bloklar.forEach(b => {
    if (b.tur === 'bas') bol = b.t;
    if (b.tur === 'alt') bol = b.t;
    (b.c || []).forEach(c => {
      c.no = no++;
      if (c.d === 'yok') { if (!acik) { acik = { bol, v: onceV, n: 0, ilk: c.no }; yerler.push(acik); } acik.n++; }
      else { acik = null; if (c.v) onceV = c.v; }
    });
    if (b.tur === 'alt') acik = null;
  });
  const kap = yerler.filter(y => /^Kapanış/.test(y.bol)), diger = yerler.filter(y => !/^Kapanış/.test(y.bol));
  let h = `<div class="sc-ozet"><b>Senaryo videoda %${o.yuzde} oranında var.</b> ${o.cumle} cümleden ${o.var} cümle aynı, ${o.farkli} cümle farklı söylenmiş; ${o.yok} cümle ve kapanış çekimde yok.<ol>`;
  diger.forEach(y => { h += `<li><button data-scgit="${y.ilk}">${esc(y.bol)}</button>: ${y.n} cümle çekilmemiş${y.v ? ` (videonun ${esc(y.v)} noktası)` : ''}</li>`; });
  if (kap.length) h += `<li><button data-scgit="${kap[0].ilk}">Kapanış</button>: ${kap.length > 1 ? 'iki seçenek de' : 'kapanış'} çekilmemiş, video son promptla bitiyor</li>`;
  h += '</ol></div>';
  S.bloklar.forEach(b => {
    if (b.tur === 'bas') { h += `<h3>${esc(b.t)}</h3>`; return; }
    if (b.tur === 'alt') { h += `<h4>${esc(b.t)}</h4>`; return; }
    const hepsiYok = b.c.every(c => c.d === 'yok');
    h += `<p class="${b.tur === 'prompt' ? 'sc-prompt' : ''}">`;
    b.c.forEach((c, i) => {
      const et = c.d === 'yok' && (i === 0 || b.c[i - 1].d !== 'yok') ? `<span class="sc-et">Çekilmedi</span>` : '';
      if (c.d === 'yok') h += `<span class="sc-y" id="sc-${c.no}">${et}${esc(c.t)}</span> `;
      else if (c.d === 'farkli') h += `<span class="sc-f" id="sc-${c.no}" title="videoda ${esc(c.v || '')}">${esc(c.t)}</span><span class="sc-soz">videoda: «${esc(c.soz || '')}» ${esc(c.v || '')}</span> `;
      else h += `<span class="sc-v" id="sc-${c.no}"${c.v ? ` title="videoda ${esc(c.v)}"` : ''}>${esc(c.t)}</span> `;
    });
    h += '</p>';
  });
  $('#kScript').innerHTML = h;
}
function kesimMetin() {""")

# görünüm düğmesi ve özet bağlantıları
rep("""const kesTik = e => { const k = e.target.closest('.kes'); if (k) kesDegis(+k.dataset.no); };""",
    """const kesTik = e => { const k = e.target.closest('.kes'); if (k) kesDegis(+k.dataset.no); };
$('#kGor').addEventListener('click', e => { const b = e.target.closest('[data-kgor]'); if (!b) return; kesGor = b.dataset.kgor; kesimGorunum(); if (kesGor === 'kesim') kesimKur(); });
$('#kScript').addEventListener('click', e => { const b = e.target.closest('[data-scgit]'); if (!b) return; const h = document.getElementById('sc-' + b.dataset.scgit); if (h) h.scrollIntoView({ block: 'center', behavior: 'smooth' }); });""")

open(P, 'w', encoding='utf-8').write(s)
print('yama_script uygulandı')
