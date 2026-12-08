#!/usr/bin/env python3
"""22 Kas gece yaması 5: Harita durağı derinleşti. Murathan: "harita da çok yüzeysel orayı da geliştir".

Harita ekranı (tip 'harita'): scriptin kendisi, bölüm bölüm; her öğe söylendiği kelimelerin üstünde işaretli, başında türü.
Türe göre süzme. Öğeye tıklayınca sağda kartı: ne olacağı, ekrandaki yazı, söylenen cümle, o anın kaynak videosu,
Kareler'de çizilmişse karesi ("Kareler'de aç"). Not kutusu seçili öğeye bağlanır (not belgesinde `oge`, `t`).
Tür onayı eskisi gibi sağdaki listede ([K, 21 Kas]: harita tür tür onaylanır).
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
rep("/* kareler: sahneler ve canlı düzenleme */",
r"""/* harita: script üstünde öğeler */
#gHarita{overflow:auto;padding:0 8px 12px 0}
.hbas h2{margin:0;font-size:24px;line-height:1.15;font-stretch:112%}
.hbas p{margin:6px 0 14px;font-size:13px;line-height:1.5;color:var(--sol);max-width:72ch}
.hturler{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:8px}
.htur{display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 11px;border:1px solid var(--c2);border-radius:15px;background:transparent;color:var(--ink2);font-size:12.5px;font-weight:600}
.htur small{font-size:12px;font-weight:500;color:var(--sol)}
.htur:hover{border-color:var(--c4)}
.htur[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:var(--bg)}.htur[aria-pressed=true] small{color:var(--c4)}
.hmetin{max-width:68ch;font-size:16px;line-height:1.95;color:var(--sol)}
.hmetin h3{margin:26px 0 4px;font-size:13px;font-weight:600;color:var(--ink2)}
.hmetin p{margin:0 0 14px}
.ho{padding:3px 2px;border-radius:3px;background:rgba(249,249,249,.07);box-shadow:inset 0 -2px 0 var(--ink2);color:var(--ink);cursor:pointer;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.ho .hetk{display:inline-block;margin:0 6px 0 0;padding:0 6px;border-radius:3px;background:var(--c3);color:var(--ink);font-size:11px;font-weight:600;line-height:18px;vertical-align:2px}
.ho.t-zoom{background:none;box-shadow:inset 0 -1px 0 var(--sol);color:var(--ink2)}
.ho.t-zoom .hetk{background:var(--c1);color:var(--sol)}
.ho.t-kayit{background:none;box-shadow:none;text-decoration:underline dashed var(--sol);text-underline-offset:5px;color:var(--ink2)}
.ho.t-kayit .hetk{background:none;box-shadow:inset 0 0 0 1px var(--c4);color:var(--ink2)}
.ho:hover{background:rgba(249,249,249,.13)}
.ho.secili{background:rgba(249,249,249,.18);box-shadow:inset 0 -2px 0 var(--ink),0 0 0 1px var(--ink2)}
.hmetin.suz .ho:not(.on){padding:0;background:none;box-shadow:none;text-decoration:none;color:inherit}
.hmetin.suz .ho:not(.on) .hetk{display:none}
.hkart .hgeri{padding:0;border:0;background:none;color:var(--ink2);font-size:12.5px;font-weight:600;text-decoration:underline dotted var(--c4);text-underline-offset:4px}
.hkart .hetk2{display:table;margin-top:14px;padding:0 7px;border-radius:3px;background:var(--c3);font-size:11px;font-weight:600;line-height:20px}
.hkart h3{margin:8px 0 2px;font-size:18px;line-height:1.25}
.hkart .hzm{margin:0;font-size:12.5px;color:var(--sol);font-variant-numeric:tabular-nums}
.hkare{position:relative;display:block;width:100%;margin-top:12px;padding:0;border:0;border-radius:6px;overflow:hidden;background:#000;aspect-ratio:16/9}
.hkare img{display:block;width:100%;height:100%;object-fit:cover}
.hkare span{position:absolute;left:8px;bottom:8px;height:26px;padding:0 10px;border-radius:13px;background:rgba(5,5,5,.82);font-size:12px;font-weight:600;display:grid;place-items:center}
.hkare:hover{box-shadow:0 0 0 2px var(--ink2)}
.hkart dl{margin:12px 0 0;font-size:13px;line-height:1.45}
.hkart dt{margin-top:10px;font-size:11.5px;color:var(--sis)}
.hkart dd{margin:2px 0 0;color:var(--ink2)}
.hvid{display:block;width:100%;margin-top:14px;border-radius:6px;background:#000;aspect-ratio:16/9}
.hvb{margin:10px 0 0;font-size:11.5px;color:var(--sis)}
/* kareler: sahneler ve canlı düzenleme */""")
rep("@media (max-width:1100px){#gKare{overflow:visible;padding:0}}", "@media (max-width:1100px){#gKare,#gHarita{overflow:visible;padding:0}}")

# ---------- HTML ----------
rep('<div class="gor buyu gizli" id="gKare"></div>', '<div class="gor buyu gizli" id="gKare"></div>\n<div class="gor buyu gizli" id="gHarita"></div>')

# ---------- JS: sec ve ekran ----------
rep("  kareSecili = null; ked = null;\n", "  kareSecili = null; ked = null; hSecili = null; hTur = '';\n")
rep("['#gPipe', 'pipeline'], ['#gKare', 'kareler']].forEach(([q, tt]) => $(q).classList.toggle('gizli', t !== tt));",
    "['#gPipe', 'pipeline'], ['#gKare', 'kareler'], ['#gHarita', 'harita']].forEach(([q, tt]) => $(q).classList.toggle('gizli', t !== tt));")
rep("$('#orta').classList.toggle('dolu', ['kesim', 'ses', 'tarz', 'bilgi', 'ham', 'pipeline', 'kareler'].includes(t));",
    "$('#orta').classList.toggle('dolu', ['kesim', 'ses', 'tarz', 'bilgi', 'ham', 'pipeline', 'kareler', 'harita'].includes(t));")
rep("  else if (t === 'kareler') kareCiz();\n  else bilgiCiz();\n  ['#gTarz', '#gBilgi', '#gHam', '#gPipe', '#gKare'].forEach(q => { $(q).scrollTop = 0; });",
    "  else if (t === 'kareler') kareCiz();\n  else if (t === 'harita') hCiz();\n  else bilgiCiz();\n  ['#gTarz', '#gBilgi', '#gHam', '#gPipe', '#gKare', '#gHarita'].forEach(q => { $(q).scrollTop = 0; });")
rep("  $$('#gTarz video, #gPipe video').forEach(x => { if (!x.paused) x.pause(); });",
    "  $$('#gTarz video, #gPipe video, #sHarita video').forEach(x => { if (!x.paused) x.pause(); });")
rep("""function haritaSag() {
  const el = $('#sHarita');
  if (gor !== 'harita' || !cur.harita) { el.classList.add('gizli'); return; }""",
    """function haritaSag() {
  const el = $('#sHarita');
  if (gor !== 'harita' || !cur.harita) { el.classList.add('gizli'); return; }
  if (G && G.tip === 'harita') { hSagCiz(); return; }""")
rep("  if (g.tip === 'kareler' && x.kareler) p.push(x.kareler.length + ' sahne');",
    "  if (g.tip === 'kareler' && x.kareler) p.push(x.kareler.length + ' sahne');\n  if (g.tip === 'harita' && x.haritaMetin) p.push(x.haritaMetin.ogeler.length + ' öğe');")

# not: seçili öğeye bağlı
rep("  const govde = { video: cur.id, surum: G.surumId || '-', durak: gor, metin, zaman: simdiISO() };\n  if (genelNot) govde.genel = true;",
    "  const govde = { video: cur.id, surum: G.surumId || '-', durak: gor, metin, zaman: simdiISO() };\n  const ho = G.tip === 'harita' && hOge();\n  if (ho) { govde.oge = ho.id; govde.t = ho.t0; }\n  else if (genelNot) govde.genel = true;")
rep("  const chip = n.genel || t == null ? '<span class=\"chip gri\">Genel</span>' : `<span class=\"chip\">${kisa(t)}</span>`;",
    "  const ho2 = n.oge && cur.haritaMetin && cur.haritaMetin.ogeler.find(x => x.id === n.oge);\n  const chip = ho2 ? `<span class=\"chip\">${kisa(ho2.t0)}</span>` : n.genel || t == null ? '<span class=\"chip gri\">Genel</span>' : `<span class=\"chip\">${kisa(t)}</span>`;")
rep("  $('#notMetin').placeholder = genelNot ? 'Genel not yaz' : 'Bu ana not yaz';",
    "  const ho = G && G.tip === 'harita' && hOge();\n  $('#notGenel').textContent = ho ? 'Bu öğe' : 'Genel';\n  $('#notMetin').placeholder = ho ? hOgeAd(ho) + ' için not yaz' : genelNot ? 'Genel not yaz' : 'Bu ana not yaz';")

# ---------- JS: Harita ----------
rep("// ---------- Kareler: videonun sahneleri, canlı düzenleme ----------",
r"""// ---------- Harita: script üstünde öğeler ----------
let hSecili = null, hTur = '';
const HTIP_AD = { animasyon: 'Animasyon', haber: 'Haber', siyah: 'Siyah ekran', alt: 'Alt metin', yan: 'Yan metin', zoom: 'Anlık zoom', broll: 'B-roll', arsiv: 'Arşiv görüntüsü', harita: 'Harita', bolum: 'Bölüm kartı' };
const cumleHarf = s => { s = String(s || ''); if (s !== s.toLocaleUpperCase('tr')) return s; const l = s.toLocaleLowerCase('tr'); return l.charAt(0).toLocaleUpperCase('tr') + l.slice(1); };
function hOgeAd(o) { if (o.ad) return o.ad; const e = (o.ekran || [])[0]; return (HTIP_AD[o.tip] || o.tip) + (e && !['siyah', 'yan'].includes(o.tip) ? ': ' + cumleHarf(e) : ''); }
const hOge = () => hSecili && cur.haritaMetin ? cur.haritaMetin.ogeler.find(x => x.id === hSecili) || null : null;
function hCiz() {
  const h = cur.haritaMetin;
  if (!h) { $('#gHarita').innerHTML = `<div class="hbas"><h2>Harita</h2><p>Kesim bitince Claude haritayı burada, scriptin üstünde kurar.</p></div>`; hSagCiz(); return; }
  const K = h.kelimeler, og = h.ogeler.slice().sort((a, b) => a.k0 - b.k0), say = {};
  og.forEach(o => { say[o.tur] = (say[o.tur] || 0) + 1; });
  const turler = (cur.harita || []).filter(t => say[t.id]);
  const chip = `<div class="hturler" role="group" aria-label="Türe göre süz"><button class="htur" data-htur="" aria-pressed="${!hTur}">Hepsi <small>${og.length}</small></button>${turler.map(t => `<button class="htur" data-htur="${esc(t.id)}" aria-pressed="${hTur === t.id}">${esc(t.ad)} <small>${say[t.id]}</small></button>`).join('')}</div>`;
  const bas = new Map(og.map(o => [o.k0, o])), bol = new Map((h.bolumler || []).map(b => [b.k0, b.ad]));
  let html = '', acik = null, par = [];
  const kapat = () => { if (acik) { par.push('</mark> '); acik = null; } };
  const bitir = () => { if (par.length) { html += `<p>${par.join('')}</p>`; par = []; } };
  for (let i = 0; i < K.length; i++) {
    if (bol.has(i)) { kapat(); bitir(); html += `<h3>${esc(bol.get(i))}</h3>`; }
    const o = bas.get(i);
    if (o) { kapat(); acik = o; par.push(`<mark class="ho t-${esc(o.tur)}${!hTur || hTur === o.tur ? ' on' : ''}${hSecili === o.id ? ' secili' : ''}" data-hoge="${esc(o.id)}" tabindex="0" role="button" aria-label="${esc(HTIP_AD[o.tip] || o.tip)}: ${esc(hOgeAd(o))}, ${kisa(o.t0)}"><span class="hetk">${esc(HTIP_AD[o.tip] || o.tip)}</span>`); }
    par.push(esc(K[i].k) + (acik && i >= acik.k1 ? '' : ' '));
    if (acik && i >= acik.k1) kapat();
    if (!acik && /[.?!…]["”’»]?$/.test(K[i].k) && K[i + 1] && K[i + 1].b - K[i].b > 1.2) bitir();
  }
  kapat(); bitir();
  const sy = h.sayim;
  $('#gHarita').innerHTML = `<div class="hbas"><h2>Harita</h2><p>${esc(G.surum || '')}: ${og.length} öğe${sy ? `, tam ekran ${sy.tam_ekran_giris} giriş (sürenin %${String(sy.tam_ekran_oran).replace('.', ',')})` : ''}. Öğeler söylendikleri yerde işaretli; birine tıkla, ne olacağı sağda açılır.</p></div>${chip}<div class="hmetin${hTur ? ' suz' : ''}" id="hMetin">${html}</div>`;
  hSagCiz();
}
function hTurListe() {
  const h = cur.haritaMetin;
  return '<ol class="turliste">' + (cur.harita || []).map((t, i) => {
    const l = h.ogeler.filter(o => o.tur === t.id), d = bul('harita', anahtar(cur.id, t.id));
    let dur;
    if (t.bilgi) dur = '<span class="tdur">Onaya gelmez</span>';
    else if (t.onay) dur = `<span class="tdur">Onaylandı, ${esc(t.onay)}</span>`;
    else if (d) dur = `<button class="d2 kucuk" data-turonay="${esc(t.id)}" aria-pressed="true">Onaylandı</button>`;
    else dur = `<button class="d2 kucuk birincil" data-turonay="${esc(t.id)}">Onayla</button>`;
    return `<li class="${hTur === t.id ? 'on' : ''}"><div class="tb"><button class="tad" data-htur="${esc(t.id)}">${t.bilgi ? '' : ((cur.harita || []).slice(0, i + 1).filter(x => !x.bilgi).length + '. ')}${esc(t.ad)}</button>${dur}</div><ul class="tyer">${l.map(o => `<li><button data-hoge="${esc(o.id)}"><span class="chip">${kisa(o.t0)}</span><span>${esc(hOgeAd(o))}</span></button></li>`).join('')}</ul></li>`;
  }).join('') + '</ol>';
}
function hSagCiz() {
  const el = $('#sHarita'); if (!G || G.tip !== 'harita') return;
  const h = cur.haritaMetin; el.classList.toggle('gizli', !h); if (!h) return;
  const o = hOge();
  if (!o) { el.innerHTML = hTurListe(); notAnCiz(); return; }
  const kr = o.kare && (cur.kareler || []).find(x => x.id === o.kare), sw = h.kelimeler.slice(o.k0, o.k1 + 1).map(w => w.k).join(' ');
  el.innerHTML = `<div class="hkart"><button class="hgeri" data-hgeri="1">Bütün türler</button><span class="hetk2">${esc(HTIP_AD[o.tip] || o.tip)}</span><h3>${esc(hOgeAd(o))}</h3><p class="hzm">${kisa(o.t0)}–${kisa(o.t1)}, ${sn1(o.t1 - o.t0)} sn</p>` +
    (kr ? `<button class="hkare" data-hkare="${esc(kr.id)}" aria-label="${esc(kr.ad)}: Kareler'de aç"><img src="${esc(kr.kare)}" alt=""><span>Kareler'de aç</span></button>` : '') +
    `<dl>${o.ekran.length ? `<dt>Ekranda</dt><dd>${o.ekran.map(esc).join('<br>')}</dd>` : ''}${o.ne ? `<dt>Ne olur</dt><dd>${esc(o.ne)}</dd>` : ''}<dt>Söylenen</dt><dd>«${esc(sw)}»</dd></dl>` +
    `<video class="hvid" controls playsinline preload="none" src="${esc(G.src || '')}#t=${o.t0},${o.t1}"></video><p class="hvb">Kesilmiş kaynak, o anın sesi; grafiksiz.</p></div>`;
  notAnCiz();
}
function hSec(id) {
  hSecili = hSecili === id ? null : id;
  $$('#hMetin .ho').forEach(m => m.classList.toggle('secili', m.dataset.hoge === hSecili));
  hSagCiz(); notlar();
  const m = hSecili && $$('#hMetin .ho').find(x => x.dataset.hoge === hSecili);
  if (m && m.scrollIntoView) m.scrollIntoView({ block: 'nearest' });
}
function hTurSec(t) {
  hTur = hTur === t ? '' : t;
  $$('#gHarita .htur').forEach(b => b.setAttribute('aria-pressed', String((b.dataset.htur || '') === hTur)));
  const m = $('#hMetin'); if (m) { m.classList.toggle('suz', !!hTur); $$('#hMetin .ho').forEach(x => x.classList.toggle('on', !hTur || x.classList.contains('t-' + hTur))); }
  if (!hOge()) $('#sHarita').innerHTML = hTurListe();
}

// ---------- Kareler: videonun sahneleri, canlı düzenleme ----------""")

# ---------- JS: olaylar ----------
rep("$('#sHarita').addEventListener('click', e => {\n  const o = e.target.closest('[data-turonay]');",
    """$('#gHarita').addEventListener('click', e => {
  const m = e.target.closest('[data-hoge]'); if (m) { hSec(m.dataset.hoge); return; }
  const t = e.target.closest('[data-htur]'); if (t) hTurSec(t.dataset.htur || '');
});
$('#gHarita').addEventListener('keydown', e => { const m = e.target.closest('[data-hoge]'); if (m && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); hSec(m.dataset.hoge); } });
$('#sHarita').addEventListener('click', e => {
  if (G && G.tip === 'harita') {
    const h = e.target.closest('[data-hoge]'); if (h) { hSec(h.dataset.hoge); return; }
    if (e.target.closest('[data-hgeri]')) { hSec(hSecili); return; }
    const k = e.target.closest('[data-hkare]'); if (k) { const id = k.dataset.hkare; sec(cur, 'kareler'); kareSecili = id; kareCiz(); return; }
    const tt = e.target.closest('.tad[data-htur]'); if (tt) { hTurSec(tt.dataset.htur); return; }
  }
  const o = e.target.closest('[data-turonay]');""")

rep("  const n = bul('notlar', g.dataset.not); if (!n || n.genel || n.t == null) return;",
    "  const n = bul('notlar', g.dataset.not); if (n && n.oge && G.tip === 'harita') { if (hSecili !== n.oge) hSec(n.oge); return; }\n  if (!n || n.genel || n.t == null) return;")

# test kancası
rep("kare: () => ked && {", "harita: () => ({ secili: hSecili, tur: hTur }), kare: () => ked && {")

open(P, 'w', encoding='utf-8').write(s)
print('sablon.html', len(s.encode('utf-8')), 'bayt')
