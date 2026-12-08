#!/usr/bin/env python3
"""22 Kas gece yaması 4: Kareler durağı. Murathan: "kareler animasyonlar falan hala çok yüzeysel orada yapılan animasyonları
görmem veya istersem düzenlemem lazım"; düzenleme biçimi: "Canlı düzenleme".

Kareler ekranı: videonun bütün tam ekran sahneleri ve üst katmanları (alt metin) kart kart. Canlı sahne (neon motoru, sahne/ke/)
panoda çizilir: oynat, zaman çizgisinde söylenen kelimeler, olay çizgilerini sürükle, yazıyı ve süreyi değiştir; hemen görünür.
Kitle çizilen sahnede (dâhiler, haber, siyah ekran, yan metin, alt metin) videodaki hali oynar; yazı, zaman ve not istek olarak gider.
Kayıt: sahne/<video>__<sahne> {video, sahne, specDosya, degisiklik: {olay, sure, metin, satirlar}, not, zaman}.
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
rep("/* takvim: üst barın üçüncü ekranı */",
r"""/* kareler: sahneler ve canlı düzenleme */
#gKare{overflow:auto;padding:0 8px 12px 0}
.kbas2 h2{margin:0;font-size:24px;line-height:1.15;font-stretch:112%}
.kbas2 p{margin:6px 0 18px;font-size:13px;color:var(--sol);max-width:72ch}
.kizg{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:18px 12px}
.kkart{display:block;width:100%;padding:0;border:0;background:none;text-align:left}
.kkv{position:relative;display:block;aspect-ratio:16/9;border-radius:6px;background:#000 center/cover no-repeat;box-shadow:0 0 0 1px var(--c1)}
.kkart:hover .kkv{box-shadow:0 0 0 2px var(--ink2)}
.kcanli{position:absolute;left:8px;top:8px;height:22px;padding:0 8px;border-radius:11px;background:rgba(5,5,5,.8);color:var(--ink);font-size:11.5px;font-weight:600;display:grid;place-items:center}
.kdu{position:absolute;right:8px;top:8px;height:22px;padding:0 8px;border-radius:11px;background:var(--ink);color:var(--bg);font-size:11.5px;font-weight:600;display:grid;place-items:center}
.kdu.islendi{background:rgba(5,5,5,.8);color:var(--ink2)}
.kkart b{display:block;margin-top:8px;font-size:13.5px;font-weight:600}
.kkart small{display:block;margin-top:2px;font-size:12px;color:var(--sol)}
.kust2{display:flex;align-items:flex-end;justify-content:space-between;gap:10px 16px;flex-wrap:wrap;margin-bottom:12px}
.kust2 h2{margin:0;font-size:22px;line-height:1.15;font-stretch:112%}
.kust2 .tc{display:block;margin-top:4px;font-size:12.5px;color:var(--sol)}
.kmod{display:flex;gap:4px}
.kek{position:relative;width:min(100%,calc(44vh * 16 / 9));aspect-ratio:16/9;border-radius:6px;overflow:hidden;background:#0b0b0c url(sahne/ke/zemin.jpg) center/cover;flex:none}
.kek iframe{position:absolute;left:0;top:0;width:1920px;height:1080px;border:0;transform-origin:0 0;transform:scale(var(--ks,.3));background:transparent;color-scheme:normal;pointer-events:none}
.kek video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;background:#000}
.ktas{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:12px}
.ktas .kip{font-size:12px;color:var(--sis)}
.kzt{position:relative;width:min(100%,calc(44vh * 16 / 9));margin-top:12px;user-select:none;-webkit-user-select:none}
.kkel{position:relative;height:42px}
.kk{position:absolute;top:0;height:14px;padding-left:3px;border-left:1px solid var(--c3);font-size:10.5px;line-height:14px;color:var(--sol);white-space:nowrap;overflow:hidden}
.kk.a{top:14px}.kk.b{top:28px}
.kk.su{color:var(--ink);border-left-color:var(--ink2)}
.kiz{position:relative;height:60px;margin-top:4px;border-radius:4px;background:var(--yuz2);cursor:pointer;touch-action:none}
.kdol{position:absolute;left:0;top:0;bottom:0;border-radius:4px 0 0 4px;background:rgba(249,249,249,.05);pointer-events:none}
.kbas{position:absolute;top:-4px;bottom:-4px;width:2px;margin-left:-1px;background:var(--ink);pointer-events:none}
.km{position:absolute;top:0;bottom:0;width:18px;margin-left:-9px;padding:0;border:0;background:none;cursor:ew-resize;touch-action:none}
.km::before{content:'';position:absolute;left:8px;top:4px;bottom:4px;width:2px;border-radius:1px;background:var(--ink2)}
.km span{position:absolute;left:13px;top:6px;font-size:11px;font-weight:600;color:var(--ink2);white-space:nowrap;pointer-events:none}
.km.a span{top:34px}
.km.degisti::before{background:var(--kir)}.km.degisti span{color:var(--kir)}
.km.kilitli{cursor:default}
.kcet{display:flex;justify-content:space-between;margin-top:4px;font-size:11px;color:var(--sis);font-variant-numeric:tabular-nums}
#sKare .kdurum{margin:0;font-size:12.5px;line-height:1.45;color:var(--sol)}
#sKare .kdurum.var{color:var(--ink)}
.kbol{margin-top:18px}
.kbol h3{margin:0 0 8px;font-size:13px;font-weight:600;color:var(--sol)}
.kbol>small{display:block;margin:-4px 0 8px;font-size:12px;line-height:1.4;color:var(--sis)}
.kyz{display:block;margin-bottom:8px}
.kyz span{display:block;margin-bottom:4px;font-size:11px;color:var(--sis)}
.kyz input,.ksure input,#kNot{width:100%;height:34px;margin:0;padding:0 10px;border:1px solid var(--c3);border-radius:6px;background:var(--yuz);color:var(--ink);font:inherit;font-size:13px}
.kyz input.degisti,.ksure input.degisti{border-color:var(--kirKc);background:var(--kirK)}
#kNot{height:auto;min-height:72px;padding:8px 10px;resize:vertical;line-height:1.45}
.kzl{display:grid;grid-template-columns:minmax(0,1fr) 30px 66px 30px;gap:4px;align-items:center;margin-bottom:6px;font-size:12.5px}
.kzl span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.kzl input{width:100%;height:30px;margin:0;padding:0 4px;border:1px solid var(--c3);border-radius:6px;background:var(--yuz);color:var(--ink);font:inherit;font-size:12.5px;text-align:center;font-variant-numeric:tabular-nums}
.kzl button{height:30px;padding:0;border:1px solid var(--c2);border-radius:6px;background:transparent;color:var(--ink2);font-size:15px;line-height:1}
.kzl.degisti span{color:var(--kir);font-weight:600}
.ksure{display:grid;grid-template-columns:96px minmax(0,1fr);gap:8px;align-items:center}
.ksure small{font-size:12px;line-height:1.35;color:var(--sis)}
.kdug2{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}
/* takvim: üst barın üçüncü ekranı */""")

rep("@media (max-width:340px){.kutub .kisa{display:none}.kutub{padding-left:5px}}",
r"""@media (max-width:1100px){#gKare{overflow:visible;padding:0}}
@media (max-width:600px){.kizg{grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 10px}.kek,.kzt{width:100%}.km span{font-size:10px}}
@media (max-width:340px){.kutub .kisa{display:none}.kutub{padding-left:5px}}""")

# ---------- HTML ----------
rep('<div class="gor buyu gizli" id="gPipe"></div>',
    '<div class="gor buyu gizli" id="gPipe"></div>\n<div class="gor buyu gizli" id="gKare"></div>')
rep('<div id="sPipe" class="gizli"></div>', '<div id="sPipe" class="gizli"></div>\n<div id="sKare" class="gizli"></div>')

# ---------- JS: koleksiyon ----------
rep("const KOL = ['notlar', 'kararlar', 'malzeme', 'onaylar', 'harita', 'kesim', 'ses', 'referanslar', 'tarz', 'yeni', 'takvim'];",
    "const KOL = ['notlar', 'kararlar', 'malzeme', 'onaylar', 'harita', 'kesim', 'ses', 'referanslar', 'tarz', 'yeni', 'takvim', 'sahne'];")
rep("  else if (kol === 'yeni') videolariYenile();\n",
    "  else if (kol === 'yeni') videolariYenile();\n  else if (kol === 'sahne') { if (G && G.tip === 'kareler') { if (ked) kDurumYaz(); else kGaleri(); } if (G && G.tip === 'pipeline') pipeCiz(); }\n")
rep("const KUTU_KOL = ['notlar', 'onaylar', 'kararlar', 'malzeme', 'harita', 'kesim', 'ses', 'tarz', 'yeni', 'referanslar', 'takvim'];",
    "const KUTU_KOL = ['notlar', 'onaylar', 'kararlar', 'malzeme', 'harita', 'kesim', 'ses', 'tarz', 'yeni', 'referanslar', 'takvim', 'sahne'];")
rep("referanslar: 'referans', takvim: 'yayın günü' };", "referanslar: 'referans', takvim: 'yayın günü', sahne: 'sahne değişikliği' };")
rep("const KOL_DURAK = { tarz: 'tarz', ses: 'ses', kesim: 'kesim', harita: 'harita', yeni: 'ham' };",
    "const KOL_DURAK = { tarz: 'tarz', ses: 'ses', kesim: 'kesim', harita: 'harita', yeni: 'ham', sahne: 'kareler' };")

# ---------- JS: sec, durdur, başlık, konum ----------
rep("  $$('#gTarz video, #gPipe video').forEach(x => { if (!x.paused) x.pause(); });",
    "  $$('#gTarz video, #gPipe video').forEach(x => { if (!x.paused) x.pause(); });\n  kDur();")
rep("  durdur(); if (hizli) hsKapat();\n  const sira = durakSira(x).map(([d]) => d), a = akisK(x);",
    "  durdur(); if (hizli) hsKapat();\n  kareSecili = null; ked = null;\n  const sira = durakSira(x).map(([d]) => d), a = akisK(x);")
rep("['#gHam', 'ham'], ['#gPipe', 'pipeline']].forEach(([q, tt]) => $(q).classList.toggle('gizli', t !== tt));",
    "['#gHam', 'ham'], ['#gPipe', 'pipeline'], ['#gKare', 'kareler']].forEach(([q, tt]) => $(q).classList.toggle('gizli', t !== tt));")
rep("$('#orta').classList.toggle('dolu', ['kesim', 'ses', 'tarz', 'bilgi', 'ham', 'pipeline'].includes(t));",
    "$('#orta').classList.toggle('dolu', ['kesim', 'ses', 'tarz', 'bilgi', 'ham', 'pipeline', 'kareler'].includes(t));")
rep("  else if (t === 'pipeline') pipeCiz();\n  else bilgiCiz();\n  ['#gTarz', '#gBilgi', '#gHam', '#gPipe'].forEach(q => { $(q).scrollTop = 0; });",
    "  else if (t === 'pipeline') pipeCiz();\n  else if (t === 'kareler') kareCiz();\n  else bilgiCiz();\n  ['#gTarz', '#gBilgi', '#gHam', '#gPipe', '#gKare'].forEach(q => { $(q).scrollTop = 0; });")
rep("  $('#sPipe').classList.add('gizli');\n",
    "  $('#sPipe').classList.add('gizli');\n  $('#sKare').classList.add('gizli');\n")
rep("""    (cur.ana ? `<span>Shorts</span><span aria-hidden="true">›</span><b>Short ${esc(cur.no || '')}</b>` : `<span>Long</span><span aria-hidden="true">›</span><b>${esc(DAD[gor] || gor)}</b>`);""",
    """    (cur.ana ? `<span>Shorts</span><span aria-hidden="true">›</span><b>Short ${esc(cur.no || '')}</b>`
      : G.tip === 'kareler' && ked ? `<span>Long</span><span aria-hidden="true">›</span><button data-karegeri="1">Kareler</button><span aria-hidden="true">›</span><b>${esc(ked.o.ad)}</b>`
      : `<span>Long</span><span aria-hidden="true">›</span><b>${esc(DAD[gor] || gor)}</b>`);""")
rep("$('#kirinti').addEventListener('click', e => { const b = e.target.closest('[data-genel]'); if (b) sec(vbul(b.dataset.genel), 'pipeline'); });",
    "$('#kirinti').addEventListener('click', e => { if (e.target.closest('[data-karegeri]')) { kGeri(); return; } const b = e.target.closest('[data-genel]'); if (b) sec(vbul(b.dataset.genel), 'pipeline'); });")
rep("  if (g.tip === 'kesim' && x.kesim) p.push(x.kesim.kesimler.length + ' kesim önerisi');",
    "  if (g.tip === 'kesim' && x.kesim) p.push(x.kesim.kesimler.length + ' kesim önerisi');\n  if (g.tip === 'kareler' && x.kareler) p.push(x.kareler.length + ' sahne');")
rep("  return ({ kesim: 'Kesimleri seç', ses: 'Sesleri seç', ham: 'Formu tamamla', tarz: 'Tarz seç', oynatici: 'İzle' })[g.tip] || 'Aç';",
    "  return ({ kesim: 'Kesimleri seç', ses: 'Sesleri seç', ham: 'Formu tamamla', tarz: 'Tarz seç', oynatici: 'İzle', kareler: 'Kareleri aç' })[g.tip] || 'Aç';")

# ---------- JS: Kareler ----------
rep("// ---------- takvim: bütün videoların long ve shortlarının yayın günü ----------",
r"""// ---------- Kareler: videonun sahneleri, canlı düzenleme ----------
let kareSecili = null, ked = null;
const KTUR = { animasyon: 'Animasyon', siyah: 'Siyah ekran', haber: 'Haber kartı', alt: 'Alt metin', yan: 'Yan metin' };
const sn1 = s => (Math.round(s * 10) / 10).toFixed(1).replace('.', ',');
const KOYNA = '<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M3.5 1.8v10.4L12 7z" fill="#050505"/></svg>', KDUR = '<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1.5h3v11H3zM8 1.5h3v11H8z" fill="#050505"/></svg>';
const kareDoc = o => bul('sahne', anahtar(cur.id, o.id));
function kareDurum(o) {
  const d = kareDoc(o); if (!d) return null;
  if (d.durum === 'yapildi') return { y: 'İşlendi', c: 'islendi' };
  if (d.durum === 'yapilmadi') return { y: 'Yapılmadı', c: 'islendi' };
  return { y: "Claude'a gidecek", c: '' };
}
function kareCiz() {
  if (!G || G.tip !== 'kareler') return;
  const o = kareSecili && (cur.kareler || []).find(x => x.id === kareSecili);
  if (o) kEdAc(o); else { kareSecili = null; kGaleri(); }
}
function kGeri() { kDur(); kareSecili = null; ked = null; kGaleri(); }
function kGaleri() {
  ked = null; kirintiCiz(); kSagCiz();
  const l = cur.kareler || [];
  const kart = o => { const ds = kareDurum(o); return `<button class="kkart" data-kare="${esc(o.id)}"><span class="kkv" style="background-image:url('${esc(o.kare || '')}')">${o.canli ? '<span class="kcanli">Canlı</span>' : ''}${ds ? `<span class="kdu ${ds.c}">${esc(ds.y)}</span>` : ''}</span><b>${esc(o.ad)}</b><small>${esc(KTUR[o.tur] || o.tur)}, ${kisa(o.f0 / 25)}</small></button>`; };
  const n = l.filter(o => o.canli).length;
  $('#gKare').innerHTML = `<div class="kbas2"><h2>Kareler</h2><p>${l.length ? `${l.length} sahne${G.surum ? ' (' + esc(G.surum) + ')' : ''}. Canlı olanları açınca yazıyı ve zamanlamayı değiştirip hemen görürsün; ötekilerde değişikliği yazarsın, Claude yeniden çizer.` : 'Sahneler çizilince burada.'}</p></div><div class="kizg">${l.map(kart).join('')}</div>`;
}
// düzenleyici: çalışma kopyası (spec), kayıtlı hali (kayitli), saat, iframe
function kEdAc(o) {
  if (ked && ked.o.id === o.id) return;
  const d = kareDoc(o), f = (d && d.degisiklik) || {};
  const taban = o.canli ? o.spec : { sure: (o.f1 - o.f0) / 25, olay: o.olay || {} };
  const spec = JSON.parse(JSON.stringify(taban));
  spec.metin = Object.assign({}, f.metin || {});
  if (f.olay) Object.assign(spec.olay = spec.olay || {}, f.olay);
  if (o.canli && f.sure) spec.sure = f.sure;
  ked = { o, spec, satirlar: (f.satirlar || o.satirlar || []).slice(), t: o.kareT || 0, oyn: false, klip: !o.canli, hazir: false, not: (d && d.not) || '' };
  ked.kayitli = d ? JSON.stringify({ f: kFark(), not: ked.not }) : JSON.stringify({ f: {}, not: '' });
  kEdCiz();
}
const kSure = () => ked.klip && ked.o.canli ? (ked.o.f1 - ked.o.f0) / 25 : ked.spec.sure;
function kEdCiz() {
  const o = ked.o, k = ked;
  $('#gKare').innerHTML = `<div class="kust2"><div><h2>${esc(o.ad)}</h2><span class="tc">${esc(KTUR[o.tur] || o.tur)}, videoda ${kisa(o.f0 / 25)}–${kisa(o.f1 / 25)}${o.satir ? '. ' + esc(o.satir) : ''}</span></div>` +
    (o.canli ? `<div class="kmod" role="group" aria-label="Görünüm"><button class="d2 kucuk" data-kmod="canli" aria-pressed="${!k.klip}">Canlı</button><button class="d2 kucuk" data-kmod="klip" aria-pressed="${k.klip}">Videodaki hali</button></div>` : '') + `</div>` +
    `<div class="kek" id="kek">${o.canli ? `<iframe id="kifr" src="sahne/ke/${esc(o.js)}.html" title="${esc(o.ad)}" tabindex="-1" scrolling="no"></iframe>` : ''}<video id="kvid" class="${k.klip ? '' : 'gizli'}" playsinline preload="metadata"${o.kare ? ` poster="${esc(o.kare)}"` : ''} src="${esc(G.src || '')}"></video></div>` +
    `<div class="ktas"><button class="oynat" id="koynat" aria-label="Oynat">${KOYNA}</button><span class="tc" id="ktc"></span><span class="kip">${o.canli && !k.klip ? 'Çizgileri sürükle: sahnedeki hareket o ana kayar.' : o.canli ? 'Videoya çizilmiş hali; değişikliğin Canlı görünümde.' : 'Bu sahne kitle çizildi; değişikliği Claude yeniden çizer.'}</span></div>` +
    `<div class="kzt" id="kzt"></div>`;
  kZamanCiz(); kSagCiz(); kirintiCiz(); kOlcek();
  const f = $('#kifr'); if (f) f.addEventListener('load', kIfrHazir);
  const v = $('#kvid'); v.addEventListener('loadedmetadata', () => { if (ked && ked.klip) v.currentTime = ked.o.f0 / 25 + ked.t; });
  kSaatYaz();
}
function kOlcek() { const e = $('#kek'), f = $('#kifr'); if (e && f) e.style.setProperty('--ks', (e.clientWidth || 640) / 1920); }
async function kIfrHazir() {
  const f = $('#kifr'); if (!f || !ked) return;
  const w = f.contentWindow, id = ked.o.id;
  try { if (w.document.fonts) await w.document.fonts.ready; if (w.fontHazir) await w.fontHazir(); if (w.yaziAyar) await w.yaziAyar(ked.spec.yazi); } catch (e) {}
  if (!ked || ked.o.id !== id || typeof w.kur !== 'function') return;
  ked.hazir = true; kKur();
}
const kW = () => { const f = $('#kifr'); return ked && ked.hazir && f && f.contentWindow && typeof f.contentWindow.ciz === 'function' ? f.contentWindow : null; };
function kKur() { const w = kW(); if (!w) return; try { w.METIN = ked.spec.metin || {}; w.kur(ked.spec); w.ciz(Math.max(0, Math.min(ked.t, ked.spec.sure))); } catch (e) {} }
let kKurIstek = 0;
function kKurSonra() { if (kKurIstek) return; kKurIstek = requestAnimationFrame(() => { kKurIstek = 0; kKur(); }); }
// zaman çizgisi: söylenen kelimeler, olaylar, oynatma çizgisi
function kZamanCiz() {
  const o = ked.o, T = kSure(), yuz = v => (Math.max(0, Math.min(T, v)) / T * 100).toFixed(3) + '%';
  const kel = (o.kelimeler || []).filter(w => w.b < T).map((w, i) => `<span class="kk${['', ' a', ' b'][i % 3]}" style="left:${yuz(w.b)};width:${(Math.max(0.12, Math.min(T, w.s) - w.b) / T * 100 * 2.6).toFixed(3)}%" title="${esc(w.k)}" data-b="${w.b}">${esc(w.k)}</span>`).join('');
  const ol = ked.spec.olay || {}, oa = o.olayAd || {}, taban = (o.canli ? o.spec.olay : o.olay) || {};
  const kilit = o.canli && ked.klip;
  const mk = Object.keys(ol).sort((a, b) => ol[a] - ol[b]).map((k, i) => `<button class="km${i % 2 ? ' a' : ''}${Math.abs(ol[k] - taban[k]) > 0.004 ? ' degisti' : ''}${kilit ? ' kilitli' : ''}" data-olay="${esc(k)}" style="left:${yuz(ol[k])}" aria-label="${esc(oa[k] || k)}, ${sn1(ol[k])} saniye"${kilit ? ' tabindex="-1"' : ''}><span>${esc(oa[k] || k)}</span></button>`).join('');
  $('#kzt').innerHTML = `<div class="kkel" aria-hidden="true">${kel}</div><div class="kiz" id="kiz" role="slider" tabindex="0" aria-label="Sahnede zaman" aria-valuemin="0" aria-valuemax="${T.toFixed(2)}" aria-valuenow="${ked.t.toFixed(2)}"><div class="kdol" id="kdol"></div>${mk}<div class="kbas" id="kbas"></div></div><div class="kcet"><span>0</span><span>${sn1(T)} sn</span></div>`;
  kSaatYaz();
}
function kSaatYaz() {
  if (!ked) return; const T = kSure(), t = Math.max(0, Math.min(T, ked.t)), p = (t / T * 100).toFixed(3) + '%';
  const b = $('#kbas'), d = $('#kdol'), c = $('#ktc'), z = $('#kiz');
  if (b) b.style.left = p; if (d) d.style.width = p; if (c) c.innerHTML = `${sn1(t)} <span>/ ${sn1(T)} sn</span>`; if (z) z.setAttribute('aria-valuenow', t.toFixed(2));
  $$('#kzt .kk').forEach(x => { const b0 = +x.dataset.b; x.classList.toggle('su', b0 <= t && t < b0 + 0.6 && x === kSuanki(t)); });
}
function kSuanki(t) { let s = null; for (const x of $$('#kzt .kk')) { if (+x.dataset.b <= t + 0.02) s = x; else break; } return s; }
function kCiz(t) {
  ked.t = t;
  if (!ked.klip) { const w = kW(); if (w) { try { w.ciz(Math.max(0, t)); } catch (e) {} } }
  else if (!ked.oyn) { const v = $('#kvid'); if (v && v.readyState > 0) v.currentTime = ked.o.f0 / 25 + t; }
  kSaatYaz();
}
function kIkon() { const b = $('#koynat'); if (b) { b.innerHTML = ked && ked.oyn ? KDUR : KOYNA; b.setAttribute('aria-label', ked && ked.oyn ? 'Durdur' : 'Oynat'); } }
function kOyna() {
  if (!ked) return; if (ked.oyn) { kDur(); return; }
  const T = kSure(); if (ked.t >= T - 0.05) ked.t = 0;
  ked.oyn = true; kIkon();
  if (ked.klip) { const v = $('#kvid'); v.currentTime = ked.o.f0 / 25 + ked.t; const p = v.play(); if (p && p.catch) p.catch(() => {}); }
  else {
    const src = G.ses || ''; if (src && !au.src.endsWith(src)) au.src = src;
    ked.p0 = performance.now() - ked.t * 1000;
    if (src) { try { au.currentTime = ked.o.t0 + ked.t; } catch (e) {} const p = au.play(); if (p && p.catch) p.catch(() => {}); }
  }
  requestAnimationFrame(kDongu);
}
function kDongu() {
  if (!ked || !ked.oyn) return;
  const T = kSure(); let t;
  if (ked.klip) { const v = $('#kvid'); t = v ? v.currentTime - ked.o.f0 / 25 : T; }
  else {   // saat performans saatidir; ses yetişince ona bağlanır, kayarsa yeniden aranır
    const tp = (performance.now() - ked.p0) / 1000; t = tp;
    if (!au.paused && au.readyState >= 2) {
      const ta = au.currentTime - ked.o.t0;
      if (Math.abs(ta - tp) < 0.35) { t = ta; ked.p0 = performance.now() - ta * 1000; }
      else if (!ked.ara || performance.now() - ked.ara > 900) { ked.ara = performance.now(); try { au.currentTime = ked.o.t0 + tp; } catch (e) {} }
    }
  }
  if (t >= T) { kDur(); kCiz(T); return; }
  kCiz(Math.max(0, t)); requestAnimationFrame(kDongu);
}
function kDur() { if (!ked) return; const was = ked.oyn; ked.oyn = false; if (was && !au.paused) au.pause(); const v = $('#kvid'); if (v && !v.paused) v.pause(); kIkon(); }
function kModDegis(m) {
  if (!ked || !ked.o.canli) return; const klip = m === 'klip'; if (klip === ked.klip) return;
  kDur(); ked.klip = klip; ked.t = Math.min(ked.t, kSure());
  $$('#gKare [data-kmod]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.kmod === m)));
  $('#kvid').classList.toggle('gizli', !klip); const f = $('#kifr'); if (f) f.classList.toggle('gizli', klip);
  $('#gKare .kip').textContent = klip ? 'Videoya çizilmiş hali; değişikliğin Canlı görünümde.' : 'Çizgileri sürükle: sahnedeki hareket o ana kayar.';
  kZamanCiz(); kCiz(ked.t);
}
// değişiklik: tabana göre fark
function kFark() {
  const o = ked.o, s = ked.spec, f = {}, ob = (o.canli ? o.spec.olay : o.olay) || {}, d = {};
  for (const k in (s.olay || {})) if (ob[k] == null || Math.abs(s.olay[k] - ob[k]) > 0.004) d[k] = Math.round(s.olay[k] * 100) / 100;
  if (Object.keys(d).length) f.olay = d;
  if (o.canli && Math.abs(s.sure - o.spec.sure) > 0.004) f.sure = Math.round(s.sure * 100) / 100;
  const m = {}; for (const y in (s.metin || {})) { const v = String(s.metin[y]); if (v !== y && v.trim()) m[y] = v; } if (Object.keys(m).length) f.metin = m;
  if ((o.satirlar || []).length && JSON.stringify(ked.satirlar.map(x => x.trim())) !== JSON.stringify(o.satirlar)) f.satirlar = ked.satirlar.map(x => x.trim()).filter(Boolean);
  return f;
}
const kSimdiki = () => JSON.stringify({ f: kFark(), not: ked.not.trim() });
function kDurumYaz() {
  if (!ked) return; const el = $('#kDurum'), kb = $('#kKaydet'); if (!el) return;
  const d = kareDoc(ked.o), kirli = kSimdiki() !== ked.kayitli;
  el.classList.toggle('var', kirli || !!(d && !d.durum));
  el.textContent = kirli ? 'Kaydedilmemiş değişiklik var.' : d && d.durum === 'yapildi' ? `Videoya işlendi${d.surum ? ', ' + d.surum : ''}.` : d && d.durum === 'yapilmadi' ? `Yapılmadı${d.cevap ? ': ' + d.cevap : '.'}` : d ? 'Kaydedildi. Sohbete devam yazınca Claude videoya çizer.' : 'Değişiklik yok. Bu sahne videodaki haliyle.';
  if (kb) kb.disabled = !kirli;
}
function kSagCiz() {
  const ed = !!(G && G.tip === 'kareler' && ked), yerel = !!(cur && cur.yerel);
  $('#sKare').classList.toggle('gizli', !ed);
  $('#notKutu').classList.toggle('gizli', ed || yerel); $('#notlar').classList.toggle('gizli', ed || yerel);
  if (ed) $('#onay').classList.add('gizli'); else onay();
  if (!ed) return;
  const o = ked.o, s = ked.spec, ol = s.olay || {}, oa = o.olayAd || {}, ob = (o.canli ? o.spec.olay : o.olay) || {};
  let h = `<p class="kdurum" id="kDurum" role="status"></p>`;
  if ((o.yazilar || []).length) h += `<div class="kbol"><h3>Yazılar</h3>${o.yazilar.map((y, i) => { const v = (s.metin && s.metin[y] != null) ? s.metin[y] : y; return `<label class="kyz"><span>${esc(y)}</span><input data-kyazi="${i}" value="${esc(v)}" class="${v !== y ? 'degisti' : ''}" autocomplete="off" spellcheck="false"></label>`; }).join('')}</div>`;
  if ((o.satirlar || []).length) h += `<div class="kbol"><h3>Satırlar</h3>${ked.satirlar.map((y, i) => `<label class="kyz"><span>${i + 1}. satır</span><input data-ksatir="${i}" value="${esc(y)}" class="${y !== (o.satirlar[i] || '') ? 'degisti' : ''}" autocomplete="off"></label>`).join('')}</div>`;
  const ks = Object.keys(ol).sort((a, b) => ol[a] - ol[b]);
  if (ks.length) h += `<div class="kbol"><h3>Zamanlar</h3><small>Sahnenin başından saniye. Ortadaki çizgileri sürükleyerek de değiştirirsin.</small>${ks.map(k => `<div class="kzl${Math.abs(ol[k] - ob[k]) > 0.004 ? ' degisti' : ''}" data-kzl="${esc(k)}"><span title="${esc(oa[k] || k)}">${esc(oa[k] || k)}</span><button data-kadim="-0.1" aria-label="${esc(oa[k] || k)} 0,1 saniye önce">−</button><input type="number" step="0.05" data-kolay="${esc(k)}" value="${ol[k].toFixed(2)}" aria-label="${esc(oa[k] || k)} saniye"><button data-kadim="0.1" aria-label="${esc(oa[k] || k)} 0,1 saniye sonra">+</button></div>`).join('')}</div>`;
  if (o.canli) h += `<div class="kbol"><h3>Süre</h3><div class="ksure"><input type="number" step="0.1" min="1" id="kSure" value="${s.sure.toFixed(2)}" class="${Math.abs(s.sure - o.spec.sure) > 0.004 ? 'degisti' : ''}" aria-label="Sahnenin süresi, saniye"><small>Uzarsa sonraki Berk planı o kadar kısalır.</small></div></div>`;
  h += `<div class="kbol"><h3>Not</h3><textarea id="kNot" rows="3" placeholder="Claude'a bu sahne için bir şey söylemek istersen">${esc(ked.not)}</textarea></div>`;
  h += `<div class="kdug2"><button class="d2 birincil" id="kKaydet">Kaydet</button><button class="d2" id="kSifirla">Claude'un haline dön</button></div>`;
  $('#sKare').innerHTML = h; kDurumYaz();
}
function kOlayYaz(k, v, kaynak) {
  const T = ked.spec.sure; v = Math.round(Math.max(-0.5, Math.min(T, v)) * 100) / 100; ked.spec.olay[k] = v;
  const ob = (ked.o.canli ? ked.o.spec.olay : ked.o.olay) || {}, deg = Math.abs(v - ob[k]) > 0.004;
  const m = $$('#kzt .km').find(x => x.dataset.olay === k); if (m) { m.style.left = (Math.max(0, Math.min(kSure(), v)) / kSure() * 100).toFixed(3) + '%'; m.classList.toggle('degisti', deg); m.setAttribute('aria-label', `${(ked.o.olayAd || {})[k] || k}, ${sn1(v)} saniye`); }
  const r = $$('#sKare .kzl').find(x => x.dataset.kzl === k); if (r) { r.classList.toggle('degisti', deg); const i = r.querySelector('input'); if (kaynak !== 'input') i.value = v.toFixed(2); }
  if (ked.o.canli && !ked.klip) kKurSonra();
  kDurumYaz();
}
function kSifirla() {
  const o = ked.o; kDur();
  ked.spec = JSON.parse(JSON.stringify(o.canli ? o.spec : { sure: (o.f1 - o.f0) / 25, olay: o.olay || {} })); ked.spec.metin = {};
  ked.satirlar = (o.satirlar || []).slice(); ked.t = Math.min(ked.t, kSure());
  kZamanCiz(); kSagCiz(); kKur(); kCiz(ked.t);
}
async function kKaydet() {
  if (!ked) return; const o = ked.o, f = kFark(), not = ked.not.trim();
  if (kSimdiki() === ked.kayitli) return;
  ked.kayitli = kSimdiki();
  await yaz('sahne', anahtar(cur.id, o.id), temiz({ video: cur.id, sahne: o.id, specDosya: o.specDosya, degisiklik: f, not, zaman: simdiISO() }));
  kDurumYaz();
}
function kKiz(e) { const z = $('#kiz'); if (!z) return 0; const r = z.getBoundingClientRect(); return Math.max(0, Math.min(1, (e.clientX - r.left) / (r.width || 1))) * kSure(); }

// ---------- takvim: bütün videoların long ve shortlarının yayın günü ----------""")

# ---------- JS: olaylar ----------
rep("// takvim: tıklama ve sürükle bırak",
r"""// kareler: galeri, düzenleyici, zaman çizgisi
const gk = $('#gKare');
gk.addEventListener('click', e => {
  const k = e.target.closest('[data-kare]'); if (k) { kareSecili = k.dataset.kare; kareCiz(); $('#gKare').scrollTop = 0; return; }
  if (e.target.closest('#koynat')) { kOyna(); return; }
  const m = e.target.closest('[data-kmod]'); if (m) { kModDegis(m.dataset.kmod); return; }
});
let kSur = null;
gk.addEventListener('pointerdown', e => {
  if (!ked) return;
  const m = e.target.closest('.km');
  if (m && !m.classList.contains('kilitli')) { kDur(); kSur = { k: m.dataset.olay, id: e.pointerId }; m.setPointerCapture && m.setPointerCapture(e.pointerId); e.preventDefault(); return; }
  if (e.target.closest('#kiz')) { kDur(); kSur = { ara: true, id: e.pointerId }; const z = $('#kiz'); z.setPointerCapture && z.setPointerCapture(e.pointerId); kCiz(kKiz(e)); e.preventDefault(); }
});
gk.addEventListener('pointermove', e => { if (!kSur || !ked) return; const t = kKiz(e); if (kSur.ara) kCiz(t); else { kOlayYaz(kSur.k, t); if (!ked.klip) ked.t = t; kSaatYaz(); } });
const kSurBit = () => { if (kSur && !kSur.ara && ked && !ked.klip) kCiz(ked.t); kSur = null; };
gk.addEventListener('pointerup', kSurBit); gk.addEventListener('pointercancel', kSurBit);
gk.addEventListener('keydown', e => {
  if (!ked) return;
  const m = e.target.closest('.km'), z = e.target.closest('#kiz');
  if (!(m || z) || !['ArrowLeft', 'ArrowRight'].includes(e.key)) return;
  e.preventDefault(); const d = (e.key === 'ArrowRight' ? 1 : -1) * (e.shiftKey ? 0.5 : 0.1);
  if (m && !m.classList.contains('kilitli')) kOlayYaz(m.dataset.olay, ked.spec.olay[m.dataset.olay] + d); else if (z && !m) kCiz(Math.max(0, Math.min(kSure(), ked.t + d)));
});
const sk = $('#sKare');
sk.addEventListener('input', e => {
  if (!ked) return; const t = e.target;
  if (t.dataset.kyazi != null) { const y = ked.o.yazilar[+t.dataset.kyazi]; ked.spec.metin[y] = t.value; t.classList.toggle('degisti', t.value !== y); if (ked.o.canli && !ked.klip) kKurSonra(); }
  else if (t.dataset.ksatir != null) { const i = +t.dataset.ksatir; ked.satirlar[i] = t.value; t.classList.toggle('degisti', t.value !== (ked.o.satirlar[i] || '')); }
  else if (t.dataset.kolay != null) { const v = parseFloat(t.value); if (isFinite(v)) kOlayYaz(t.dataset.kolay, v, 'input'); return; }
  else if (t.id === 'kSure') { const v = parseFloat(t.value); if (isFinite(v) && v >= 1) { ked.spec.sure = Math.round(v * 100) / 100; t.classList.toggle('degisti', Math.abs(ked.spec.sure - ked.o.spec.sure) > 0.004); ked.t = Math.min(ked.t, kSure()); kZamanCiz(); kKurSonra(); } }
  else if (t.id === 'kNot') ked.not = t.value;
  kDurumYaz();
});
sk.addEventListener('click', e => {
  if (!ked) return;
  const a = e.target.closest('[data-kadim]'); if (a) { const k = a.closest('[data-kzl]').dataset.kzl; kOlayYaz(k, ked.spec.olay[k] + parseFloat(a.dataset.kadim)); return; }
  if (e.target.closest('#kKaydet')) { kKaydet(); return; }
  if (e.target.closest('#kSifirla')) { kSifirla(); }
});
window.addEventListener('resize', kOlcek);
// takvim: tıklama ve sürükle bırak""")

rep("  if (t.matches('textarea, input')) return;\n  if ($('#ek-inceleme').classList.contains('gizli')) return;",
    "  if (t.matches('textarea, input')) return;\n  if ($('#ek-inceleme').classList.contains('gizli')) return;\n  if (G && G.tip === 'kareler' && ked) {\n    if (e.key === ' ' && !t.closest('button,[role=slider]')) { e.preventDefault(); kOyna(); return; }\n    if (e.key === 'Escape' && !t.closest('.km')) { e.preventDefault(); kGeri(); return; }\n  }")

# test kancası
rep("takvim: () => ({ kaydir: tkKaydir, secili: tkSecili, pop: tkPop }), ekran: ad => goster(ad) };",
    "takvim: () => ({ kaydir: tkKaydir, secili: tkSecili, pop: tkPop }), ekran: ad => goster(ad), kare: () => ked && { id: ked.o.id, t: ked.t, klip: ked.klip, spec: ked.spec, satirlar: ked.satirlar, fark: kFark() } };")

open(P, 'w', encoding='utf-8').write(s)
print('sablon.html', len(s.encode('utf-8')), 'bayt')
