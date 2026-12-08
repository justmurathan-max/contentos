#!/usr/bin/env python3
"""22 Kas gece yaması 6: Playground (üst barda, Takvim'in yanında).

Murathan: "ayrıca bir playground da yapsan güzel olur orada yeni edit denemeleri falan yaparım boş zamanımda";
"playground videolardan bağımsız olacak ben örnek bir video üzerinden denemeler yaptıracağım ya da sıfırdan animasyon
yaptıracağım. Onu takvimin yanına bir yere oluşturabilirsin".

Deneme: deneme/<id> {ad, tur: video|sifir, istek, dosya: {url, id, ad}, yer, link, zaman} (Murathan yazar).
Sonraki not ve karar: denemeNot/<id> {deneme, metin, zaman[, sonuc, karar: 'markaya']} (Murathan yazar).
Sonuç: denemeSonuc/<id> {deneme, surum, not, klip, kare, zaman} (Claude yazar).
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
r"""/* playground: videolardan bağımsız denemeler */
.pgbas p{margin:-8px 0 24px;font-size:13.5px;line-height:1.5;color:var(--sol);max-width:72ch}
.pgiz{display:grid;grid-template-columns:270px minmax(0,1fr);gap:32px;align-items:start}
.pgsol{display:flex;flex-direction:column;gap:4px}
.pgsol .yenib{margin-bottom:8px}
.pgk{display:grid;grid-template-columns:72px minmax(0,1fr);gap:10px;align-items:center;width:100%;padding:8px;border:0;border-radius:8px;background:transparent;text-align:left}
.pgk:hover{background:var(--yuz)}
.pgk[aria-current=true]{background:var(--sec)}
.pgkv{width:72px;height:41px;border-radius:4px;background:var(--yuz2) center/cover no-repeat;display:grid;place-items:center;font-size:11px;font-weight:600;color:var(--sol)}
.pgk b{display:block;font-size:13.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pgk small{display:block;margin-top:2px;font-size:12px;color:var(--sol)}
.pgk small.sende{color:var(--kir);font-weight:600}
.pgdb{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}
.pgdb h2{margin:0;font-size:24px;line-height:1.15;font-stretch:112%}
.pgdb p{margin:5px 0 0;font-size:12.5px;color:var(--sol)}
.pgdur{flex:none;height:26px;padding:0 11px;border-radius:13px;background:var(--sec);color:var(--ink2);font-size:12px;font-weight:600;display:grid;place-items:center;white-space:nowrap}
.pgdur.sende{background:var(--kirD);color:#fff}
.pgv{display:block;width:100%;max-height:50vh;margin-top:16px;border-radius:8px;background:#000}
.pgyer{margin:14px 0 0;font-size:13px;color:var(--ink2)}
.pgakis{list-style:none;margin:22px 0 0;padding:0;display:flex;flex-direction:column;gap:12px;max-width:680px}
.pgm{padding:12px 14px;border:1px solid var(--c1);border-radius:10px;background:var(--yuz)}
.pgm.sen{margin-left:48px;border-color:var(--c2);background:var(--sec)}
.pgm.claude{margin-right:48px}
.pgkim{display:block;font-size:11.5px;font-weight:600;color:var(--sol)}
.pgm p{margin:6px 0 0;font-size:14px;line-height:1.5;color:var(--ink2);white-space:pre-wrap;overflow-wrap:anywhere}
.pgm a{color:var(--ink2);overflow-wrap:anywhere}
.pgm video{display:block;width:auto;max-width:100%;max-height:52vh;margin-top:10px;border-radius:6px;background:#000}
.pgm time{display:block;margin-top:8px;font-size:11px;color:var(--sis)}
.pgsd{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.pgnot{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px;align-items:end;max-width:680px;margin-top:16px}
.pgnot textarea{min-height:66px;padding:10px 12px;border:1px solid var(--c3);border-radius:8px;background:var(--yuz);color:var(--ink);font:inherit;font-size:14px;line-height:1.45;resize:vertical}
.pgnot textarea::placeholder{color:var(--sis)}
.pgalt{display:flex;gap:8px;margin-top:22px}
.pgbos{max-width:460px;padding:28px 0}
.pgbos h2{margin:0 0 8px;font-size:20px}
.pgbos p{margin:0 0 16px;font-size:14px;line-height:1.5;color:var(--sol)}
@media (max-width:900px){.pgiz{grid-template-columns:minmax(0,1fr);gap:20px}.pgm.sen{margin-left:20px}.pgm.claude{margin-right:20px}}
/* takvim: üst barın üçüncü ekranı */""")

# ---------- HTML ----------
rep('<button data-ekran="takvim">Takvim</button></nav>', '<button data-ekran="takvim">Takvim</button><button data-ekran="playground">Playground</button></nav>')
rep('<section class="ekran gizli" id="ek-takvim" aria-label="Takvim"><div class="sayfa genis" id="takvimSayfa"></div></section>',
    '<section class="ekran gizli" id="ek-takvim" aria-label="Takvim"><div class="sayfa genis" id="takvimSayfa"></div></section>\n<section class="ekran gizli" id="ek-playground" aria-label="Playground"><div class="sayfa genis" id="pgSayfa"></div></section>')
rep('<input type="file" id="hamDosya" class="gizli">', '<input type="file" id="hamDosya" class="gizli">\n<input type="file" id="pgDosya" class="gizli" accept="video/*,image/*">')

# ---------- JS: koleksiyonlar ----------
rep("'referanslar', 'tarz', 'yeni', 'takvim', 'sahne'];\nconst yerel",
    "'referanslar', 'tarz', 'yeni', 'takvim', 'sahne', 'deneme', 'denemeNot', 'denemeSonuc'];\nconst yerel")
rep("  else if (kol === 'sahne') {", "  else if (kol === 'deneme' || kol === 'denemeNot' || kol === 'denemeSonuc') { if (pgAcik()) pgCiz(); }\n  else if (kol === 'sahne') {")
rep("'referanslar', 'takvim', 'sahne'];\nconst KOL_AD", "'referanslar', 'takvim', 'sahne', 'deneme', 'denemeNot'];\nconst KOL_AD")
rep("takvim: 'yayın günü', sahne: 'sahne değişikliği' };", "takvim: 'yayın günü', sahne: 'sahne değişikliği', deneme: 'deneme', denemeNot: 'deneme notu' };")
rep("  if (it.kol === 'takvim') return 'takvim';\n", "  if (it.kol === 'takvim') return 'takvim';\n  if (it.kol === 'deneme' || it.kol === 'denemeNot') return 'playground';\n")
rep("  if (h === 'takvim') return 'Takvim';\n", "  if (h === 'takvim') return 'Takvim';\n  if (h === 'playground') return 'Playground';\n")
rep("  if (h === 'takvim') { git('takvim'); return; }\n", "  if (h === 'takvim') { git('takvim'); return; }\n  if (h === 'playground') { git('playground'); return; }\n")

# ---------- JS: ekranlar ----------
rep("const EKRANLAR = ['inceleme', 'marka', 'takvim'];", "const EKRANLAR = ['inceleme', 'marka', 'takvim', 'playground'];")
rep("  if (ad === 'takvim') takvimCiz();\n", "  if (ad === 'takvim') takvimCiz();\n  if (ad === 'playground') pgCiz(); else $$('#pgSayfa video').forEach(x => { if (!x.paused) x.pause(); });\n")

# ---------- JS: Playground ----------
rep("// ---------- takvim: bütün videoların long ve shortlarının yayın günü ----------",
r"""// ---------- Playground: videolardan bağımsız denemeler ----------
let pgSecili = null, pgForm = null;
const pgAcik = () => !$('#ek-playground').classList.contains('gizli');
const pgListe = () => veri.deneme.slice().sort((a, b) => String(b.zaman || '').localeCompare(String(a.zaman || '')));
function pgAkis(d) {
  const l = [{ tip: 'istek', zaman: d.zaman || '', d }];
  veri.denemeNot.filter(n => n.deneme === d.id).forEach(n => l.push({ tip: 'not', zaman: n.zaman || '', n }));
  veri.denemeSonuc.filter(r => r.deneme === d.id).forEach(r => l.push({ tip: 'sonuc', zaman: r.zaman || '', r }));
  return l.sort((a, b) => a.zaman.localeCompare(b.zaman));
}
function pgDurum(d) { const a = pgAkis(d), son = a[a.length - 1]; return son.tip === 'sonuc' ? ['sende', 'Sonuç hazır'] : ['', a.length > 1 ? "Claude'da" : 'Claude bakacak']; }
const PG_TUR = { video: 'Örnek video', sifir: 'Sıfırdan animasyon' };
const yolOk = u => guvenli(u) || (/^(medya|sahne)\/[\w\-./%]+$/.test(String(u || '')) && !String(u).includes('..'));
function pgCiz() {
  if (pgForm && $('#pgFormu')) pgFormOku();
  const nt = $('#pgNot'), notTaslak = nt ? nt.value : '', odak = document.activeElement && document.activeElement.id === 'pgNot';
  const l = pgListe();
  if (pgSecili && !l.some(d => d.id === pgSecili)) pgSecili = null;
  if (!pgSecili && !pgForm && l.length) pgSecili = l[0].id;
  const kart = d => {
    const [k, y] = pgDurum(d), r = veri.denemeSonuc.filter(x => x.deneme === d.id && x.kare).pop();
    return `<button class="pgk" data-pg="${esc(d.id)}" aria-current="${!pgForm && d.id === pgSecili}"><span class="pgkv"${r && yolOk(r.kare) ? ` style="background-image:url('${esc(r.kare)}')"` : ''}>${r ? '' : (d.tur === 'sifir' ? 'Sıfırdan' : 'Video')}</span><span><b>${esc(d.ad || 'Deneme')}</b><small class="${k}">${esc(y)}</small></span></button>`;
  };
  const d = !pgForm && pgSecili && l.find(x => x.id === pgSecili);
  $('#pgSayfa').innerHTML = `<div class="pgbas"><h1>Playground</h1><p>Videolardan bağımsız denemeler. Örnek bir video yükle ya da sıfırdan bir animasyon iste; Claude dener, sonuç burada. Beğendiğini markaya eklersin.</p></div>` +
    `<div class="pgiz"><div class="pgsol"><button class="yenib" data-pgyeni="1" aria-current="${!!pgForm}">${ARTI}Yeni deneme</button>${l.map(kart).join('')}</div><div class="pgsag" id="pgSag">${pgForm ? pgFormHtml() : d ? pgDetay(d) : pgBos()}</div></div>`;
  if (pgForm) pgTurAlan();
  const nt2 = $('#pgNot'); if (nt2 && notTaslak) { nt2.value = notTaslak; if (odak) nt2.focus(); }
}
const pgBos = () => `<div class="pgbos"><h2>Henüz deneme yok</h2><p>Bir örnek videoyla ya da sıfırdan bir animasyonla başla. İsteğini yaz, sohbete devam yazınca Claude dener.</p><button class="d2 birincil" data-pgyeni="1">${ARTI}Yeni deneme</button></div>`;
function pgFormHtml() {
  const t = pgForm.tur;
  return `<form class="form" id="pgFormu" autocomplete="off" novalidate><div><h2 class="fb">Yeni deneme</h2><p class="fa">Bir videoya ait değil; burada ne denersen dene.</p></div>` +
    `<div class="alan"><label for="pgAd">Adı</label><input id="pgAd" value="${esc(pgForm.ad || '')}" placeholder="Örn. Alt metinle zoom denemesi"></div>` +
    `<div class="alan"><span class="lb2">Neyle başlıyoruz</span><div class="secim" role="group">${Object.entries(PG_TUR).map(([k, a]) => `<button type="button" class="d2 kucuk" data-pgtur="${k}" aria-pressed="${t === k}">${a}</button>`).join('')}</div><div id="pgTurAlan"></div></div>` +
    `<div class="alan"><label for="pgIstek">Ne denemek istiyorsun</label><textarea id="pgIstek" rows="5" placeholder="${t === 'sifir' ? 'Örn. Bir fikrin büyüyüşünü anlatan kısa bir animasyon, 8 saniye.' : 'Örn. Bu klibe alt metin ve tek bir anlık zoom dene.'}">${esc(pgForm.istek || '')}</textarea></div>` +
    `<div class="alan"><label for="pgLink">Referans linki</label><input id="pgLink" type="url" value="${esc(pgForm.link || '')}" placeholder="İsteğe bağlı: beğendiğin bir videonun linki ve saniyesi"></div>` +
    `<p class="uyari" id="pgUyari" role="status"></p><div class="fdug"><button type="submit" class="d2 birincil">Claude'a gönder</button><button type="button" class="d2" data-pgvaz="1">Vazgeç</button></div></form>`;
}
function pgTurAlan() {
  const el = $('#pgTurAlan'); if (!el || !pgForm) return;
  el.innerHTML = pgForm.tur === 'video'
    ? `<div class="fdosya" style="margin-top:10px"><button type="button" class="d2 kucuk" data-pgdosya="1">${DROP}Video seç</button><span id="pgDosyaAd">${pgForm.dosya ? esc(pgForm.dosya.ad) : 'Seçilmedi'}</span></div><input id="pgYer" style="margin-top:10px" value="${esc(pgForm.yer || '')}" placeholder="20 MB'tan büyükse: klasördeki yeri, örn. Masaüstü, deneme klibi" aria-label="Videonun klasördeki yeri">`
    : pgForm.tur === 'sifir' ? '<small>Claude kanalın diliyle kurar: neon ışık, kanalın renkleri ve yazısı. Başka bir dil istiyorsan isteğine yaz.</small>' : '';
}
function pgFormOku() { if (!pgForm) return; const g = id => { const e = $(id); return e ? e.value : undefined; }; ['ad', 'istek', 'link', 'yer'].forEach(k => { const v = g('#pg' + k.charAt(0).toUpperCase() + k.slice(1)); if (v !== undefined) pgForm[k] = v; }); }
async function pgGonder(e) {
  e.preventDefault(); pgFormOku();
  const f = pgForm, u = $('#pgUyari');
  if (!f.tur) { u.textContent = 'Örnek video mu, sıfırdan animasyon mu?'; return; }
  if (!String(f.istek || '').trim()) { u.textContent = 'Ne denemek istediğini yaz.'; $('#pgIstek').focus(); return; }
  if (f.tur === 'video' && !f.dosya && !String(f.yer || '').trim()) { u.textContent = 'Videoyu seç ya da klasördeki yerini yaz.'; return; }
  if (f.link && !guvenli(f.link.trim())) { u.textContent = 'Link http ya da https ile başlamalı.'; $('#pgLink').focus(); return; }
  const id = 'd' + Date.now().toString(36) + Math.random().toString(36).slice(2, 5);
  const govde = temiz({ ad: String(f.ad || '').trim() || (f.tur === 'sifir' ? 'Sıfırdan animasyon' : 'Video denemesi'), tur: f.tur, istek: f.istek.trim(), dosya: f.tur === 'video' ? f.dosya || undefined : undefined,
    yer: f.tur === 'video' && String(f.yer || '').trim() ? f.yer.trim() : undefined, link: String(f.link || '').trim() || undefined, zaman: simdiISO() });
  pgForm = null; pgSecili = id;
  await yaz('deneme', id, govde); pgCiz();
}
async function pgDosyaAl(f) {
  if (!f || !pgForm) return; pgFormOku(); const u = $('#pgUyari');
  if (f.size > 20 * 1024 * 1024) { u.textContent = 'Dosya 20 MB’tan büyük; klasördeki yerini yaz.'; return; }
  if (!assets) { u.textContent = 'Yükleme şu an çalışmıyor; klasördeki yerini yaz.'; return; }
  $('#pgDosyaAd').textContent = 'Yükleniyor…';
  try { const a = await assets.upload(f); pgForm.dosya = { url: a.url, id: a.id, ad: f.name }; $('#pgDosyaAd').textContent = f.name; u.textContent = ''; }
  catch (err) { $('#pgDosyaAd').textContent = 'Yüklenemedi'; }
}
function pgDetay(d) {
  const [k, y] = pgDurum(d), a = pgAkis(d), marka = new Set(veri.denemeNot.filter(n => n.deneme === d.id && n.karar === 'markaya').map(n => n.sonuc));
  const ma = m => esc(m || '').replace(/https?:\/\/[^\s<]+/g, u => `<a href="${u}" target="_blank" rel="noopener noreferrer">${u}</a>`);
  const satir = it => {
    if (it.tip === 'istek') return `<li class="pgm sen"><span class="pgkim">Sen, istek</span><p>${ma(d.istek)}</p>${d.link && guvenli(d.link) ? `<p><a href="${esc(d.link)}" target="_blank" rel="noopener noreferrer">${esc(d.link)}</a></p>` : ''}<time>${esc(tarihYaz(d.zaman))}</time></li>`;
    if (it.tip === 'not') return `<li class="pgm sen"><span class="pgkim">Sen</span><p>${ma(it.n.metin)}</p><time>${esc(tarihYaz(it.n.zaman))}</time></li>`;
    const r = it.r;
    return `<li class="pgm claude"><span class="pgkim">Claude${r.surum ? ', ' + esc(r.surum) : ''}</span>${r.klip && yolOk(r.klip) ? `<video controls playsinline preload="metadata"${r.kare && yolOk(r.kare) ? ` poster="${esc(r.kare)}"` : ''} src="${esc(r.klip)}"></video>` : ''}${r.not ? `<p>${ma(r.not)}</p>` : ''}` +
      `<div class="pgsd">${marka.has(r.id) ? '<span class="durum">Markaya eklenecek</span>' : `<button class="d2 kucuk" data-pgmarka="${esc(r.id)}">Markaya ekle</button>`}</div><time>${esc(tarihYaz(r.zaman))}</time></li>`;
  };
  const kaynak = d.dosya && guvenli(d.dosya.url) ? `<video class="pgv" controls playsinline preload="metadata" src="${esc(d.dosya.url)}"></video>` : d.yer ? `<p class="pgyer">Kaynak: ${esc(d.yer)}</p>` : '';
  return `<div class="pgd"><div class="pgdb"><div><h2>${esc(d.ad || 'Deneme')}</h2><p>${esc(PG_TUR[d.tur] || '')}, ${esc(tarihYaz(d.zaman))}</p></div><span class="pgdur ${k}">${esc(y)}</span></div>${kaynak}` +
    `<ol class="pgakis">${a.map(satir).join('')}</ol>` +
    `<form class="pgnot" id="pgNotFormu"><textarea id="pgNot" rows="3" placeholder="${a.some(x => x.tip === 'sonuc') ? 'Sonraki deneme için ne değişsin?' : 'İsteğe eklemek istediğin bir şey'}" aria-label="Not"></textarea><button class="d2 birincil">Gönder</button></form>` +
    `<div class="pgalt"><button class="d2 kucuk" data-pgsil="${esc(d.id)}">Denemeyi sil</button></div></div>`;
}

// ---------- takvim: bütün videoların long ve shortlarının yayın günü ----------""")

# ---------- JS: olaylar ----------
rep("// takvim: tıklama ve sürükle bırak",
r"""// playground
const pgE = $('#ek-playground');
pgE.addEventListener('click', e => {
  if (e.target.closest('[data-pgyeni]')) { pgForm = { tur: null }; pgCiz(); const a = $('#pgAd'); if (a) a.focus(); return; }
  const k = e.target.closest('[data-pg]'); if (k) { pgForm = null; pgSecili = k.dataset.pg; pgCiz(); return; }
  if (e.target.closest('[data-pgvaz]')) { pgForm = null; pgCiz(); return; }
  const t = e.target.closest('[data-pgtur]'); if (t && pgForm) { pgFormOku(); pgForm.tur = pgForm.tur === t.dataset.pgtur ? null : t.dataset.pgtur; $$('#pgSag [data-pgtur]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.pgtur === pgForm.tur))); pgTurAlan(); const i = $('#pgIstek'); if (i) i.placeholder = pgForm.tur === 'sifir' ? 'Örn. Bir fikrin büyüyüşünü anlatan kısa bir animasyon, 8 saniye.' : 'Örn. Bu klibe alt metin ve tek bir anlık zoom dene.'; return; }
  if (e.target.closest('[data-pgdosya]')) { pgFormOku(); const i = $('#pgDosya'); i.value = ''; i.click(); return; }
  const m = e.target.closest('[data-pgmarka]'); if (m && pgSecili) { yaz('denemeNot', 'n' + Date.now().toString(36) + Math.random().toString(36).slice(2, 5), { deneme: pgSecili, sonuc: m.dataset.pgmarka, karar: 'markaya', metin: 'Bunu markaya ekle.', zaman: simdiISO() }); return; }
  const s = e.target.closest('[data-pgsil]');
  if (s) { if (s.dataset.emin) { const id = s.dataset.pgsil; pgSecili = null; veri.denemeNot.filter(n => n.deneme === id).forEach(n => sil('denemeNot', n.id)); sil('deneme', id); } else { s.dataset.emin = '1'; s.textContent = 'Silmek için bir daha bas'; } }
});
pgE.addEventListener('submit', e => {
  if (e.target.id === 'pgFormu') { pgGonder(e); return; }
  if (e.target.id === 'pgNotFormu') { e.preventDefault(); const t = $('#pgNot'), m = t.value.trim(); if (!m) { t.focus(); return; } t.value = ''; yaz('denemeNot', 'n' + Date.now().toString(36) + Math.random().toString(36).slice(2, 5), { deneme: pgSecili, metin: m, zaman: simdiISO() }); }
});
$('#pgDosya').addEventListener('change', e => pgDosyaAl(e.target.files[0]));
// takvim: tıklama ve sürükle bırak""")

# test kancası
rep("harita: () => ({ secili: hSecili, tur: hTur }),", "harita: () => ({ secili: hSecili, tur: hTur }), pg: () => ({ secili: pgSecili, form: pgForm }),")

open(P, 'w', encoding='utf-8').write(s)
print('sablon.html', len(s.encode('utf-8')), 'bayt')
