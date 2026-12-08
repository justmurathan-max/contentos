#!/usr/bin/env python3
"""Playground'a bilgisayardan büyük video (23 Kas 2026, Murathan: "playground a istersem bendeki videolardan birini de yükleyebileyim").
Panonun yükleme sınırı dosya başına 20 MB. 20 MB'a kadar dosya olduğu gibi yüklenir; daha büyük videoda Murathan bir aralık seçer
(en çok 3 dk), sayfa o aralığın 720p kopyasını tarayıcıda hazırlar (canvas + MediaRecorder, gerçek zamanda; ses WebAudio ile)
ve kopyayı yükler. Aslı bilgisayarda kalır; aslının Mac'teki yeri isteğe bağlı. Deneme belgesinde dosya.kopya
{ad, bas, son, en, boy, tur, boyut}. Sıra: yama_kit.py'den sonra, kur.py'den önce."""
import os, sys
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(K, 'sablon.html')
s = open(P, encoding='utf-8').read()


def degis(eski, yeni, ad):
    global s
    if s.count(eski) != 1:
        sys.exit(f'{ad}: {s.count(eski)} eşleşme')
    s = s.replace(eski, yeni)


def arasi(bas, son, yeni, ad):
    global s
    if s.count(bas) != 1 or s.count(son) < 1:
        sys.exit(f'{ad}: sınır bulunamadı')
    i = s.index(bas); j = s.index(son, i)
    s = s[:i] + yeni + s[j:]


# ---------- CSS ----------
degis('.pgv{display:block;width:100%;max-height:50vh;margin-top:16px;border-radius:8px;background:#000}',
      '.pgv{display:block;width:100%;max-height:50vh;margin-top:16px;border-radius:8px;background:#000}\n'
      '.pgkopya{margin-top:12px;padding:14px;border-radius:10px;background:var(--yuz);display:flex;flex-direction:column;gap:10px}\n'
      '.pgkopyer video{display:block;width:100%;max-height:36vh;border-radius:6px;background:#000}\n'
      '.pgkopya .bilgi{margin:0;font-size:12.5px;line-height:1.45;color:var(--ink2)}\n'
      '.pgkopya .bilgi b{color:var(--ink)}\n'
      '.pgkopsat{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;font-size:12.5px;color:var(--ink2)}\n'
      '.pgkopsat b{color:var(--ink);font-variant-numeric:tabular-nums}\n'
      '.pgkopc{display:inline-flex;align-items:center;gap:8px;margin-right:6px}\n'
      '.pgkopya .ilerle{height:6px;border-radius:3px;background:var(--yuz2);overflow:hidden}\n'
      '.pgkopya .ilerle i{display:block;height:100%;width:0;background:var(--kir);transition:width .25s linear}\n'
      '.pgnot{display:block;margin-top:6px;color:var(--sol)}', 'css')

# ---------- Tür alanı ----------
arasi('function pgTurAlan() {', 'function pgFormOku()', r'''function pgTurAlan() {
  const el = $('#pgTurAlan'); if (!el || !pgForm) return;
  if ($('#pgFormu')) pgFormOku();
  if (pgForm.tur !== 'video') { if (pgKop) pgKopTemizle(); el.innerHTML = pgForm.tur === 'sifir' ? '<small>Claude kanalın diliyle kurar: neon ışık, kanalın renkleri ve yazısı. Başka bir dil istiyorsan isteğine yaz.</small>' : ''; return; }
  const d = pgForm.dosya, k = pgKop, calis = k && /hazirlaniyor|yukleniyor/.test(k.durum);
  const ad = d ? esc(d.ad) + (d.kopya ? ` <small>kopya ${pgSn(d.kopya.bas)}–${pgSn(d.kopya.son)}, ${d.kopya.en}×${d.kopya.boy}</small>` : '') : k ? esc(k.ad) : 'Seçilmedi';
  el.innerHTML = `<div class="fdosya" style="margin-top:10px"><button type="button" class="d2 kucuk" data-pgdosya="1" ${calis ? 'disabled' : ''}>${DROP}Bilgisayardan seç</button><span id="pgDosyaAd">${ad}</span></div>` +
    (k ? pgKopHtml() : '') +
    `<input id="pgYer" style="margin-top:10px" value="${esc(pgForm.yer || '')}" placeholder="İsteğe bağlı: aslının Mac'teki yeri, örn. Masaüstü, deneme klibi" aria-label="Videonun aslının Mac'teki yeri">` +
    (k ? '' : `<small class="pgnot">20 MB'a kadar olduğu gibi yüklenir. Daha büyük bir videoda bir aralık seçersin; panoya o aralığın küçük bir kopyası gider, aslı bilgisayarında kalır.</small>`);
  if (k) pgKopBagla();
}
''', 'pgTurAlan')

# ---------- Dosya alma ve kopya ----------
arasi('async function pgDosyaAl(f) {', 'function pgDetay(d) {', r'''async function pgDosyaAl(f) {
  if (!f || !pgForm) return; pgFormOku(); const u = $('#pgUyari');
  const video = /^video\//.test(f.type || '') || /\.(mp4|mov|m4v|webm|mkv)$/i.test(f.name || '');
  if (f.size > 20 * 1024 * 1024) {
    if (!video) { u.textContent = 'Görsel 20 MB’tan büyük; daha küçük bir halini seç ya da Mac’teki yerini yaz.'; return; }
    u.textContent = ''; pgForm.dosya = null; pgKopAc(f); return;
  }
  if (pgKop) pgKopTemizle();
  pgTurAlan();
  if (!assets) { u.textContent = 'Yükleme şu an çalışmıyor; Mac’teki yerini yaz.'; return; }
  $('#pgDosyaAd').textContent = 'Yükleniyor…';
  try { const a = await assets.upload(f); pgForm.dosya = { url: a.url, id: a.id, ad: f.name }; $('#pgDosyaAd').textContent = f.name; u.textContent = ''; }
  catch (err) { $('#pgDosyaAd').textContent = 'Yüklenemedi'; }
}
// büyük video: seçilen aralığın 720p kopyası tarayıcıda hazırlanır, kopya yüklenir (panonun sınırı dosya başına 20 MB)
let pgKop = null;
const PG_KOP_UST = 180, PG_KOP_BUTCE = 15 * 1024 * 1024;
const pgSn = s => { const t = Math.max(0, +s || 0), m = Math.floor(t / 60), r = t - m * 60; return m + ':' + r.toFixed(1).padStart(4, '0').replace('.', ','); };
const pgMb = b => b >= 1073741824 ? (b / 1073741824).toFixed(1).replace('.', ',') + ' GB' : Math.max(1, Math.round(b / 1048576)) + ' MB';
const pgKopTur = () => window.MediaRecorder ? ['video/mp4;codecs=avc1.640028,mp4a.40.2', 'video/mp4;codecs=avc1.42E01F,mp4a.40.2', 'video/mp4', 'video/webm;codecs=vp9,opus', 'video/webm;codecs=vp8,opus', 'video/webm'].find(t => MediaRecorder.isTypeSupported(t)) || '' : '';
const pgKopBps = s => Math.round(Math.max(4e5, Math.min(5e6, PG_KOP_BUTCE * 8 / Math.max(s, 0.5) - 128e3)));
function pgKopTemizle() {
  const k = pgKop; pgKop = null; if (!k) return;
  k.iptal = true;
  try { if (k.kayit && k.kayit.state !== 'inactive') k.kayit.stop(); } catch (e) {}
  try { k.v.pause(); k.v.removeAttribute('src'); k.v.load(); } catch (e) {}
  try { if (k.ac) k.ac.close(); } catch (e) {}
  if (k.url) URL.revokeObjectURL(k.url);
}
function pgKopOzet() {
  const k = pgKop; if (!k) return '';
  if (k.durum === 'yukle') return 'Video açılıyor…';
  if (k.durum === 'acilmadi') return 'Bu video tarayıcıda açılamadı; biçimi desteklenmiyor olabilir. Aslının Mac’teki yerini aşağıya yaz, Claude oradan alır.';
  if (k.durum === 'hazirlaniyor') return `Kopya hazırlanıyor: ${pgSn(k.an || 0)} / ${pgSn(k.son - k.bas)}. Bu sırada sayfa açık kalsın.`;
  if (k.durum === 'yukleniyor') return 'Kopya yükleniyor…';
  const s = k.son - k.bas, o = Math.min(1, 1280 / Math.max(k.en0 || 1280, k.boy0 || 720)), en = Math.round((k.en0 || 1280) * o / 2) * 2, boy = Math.round((k.boy0 || 720) * o / 2) * 2;
  const mb = Math.max(1, Math.round(s * (pgKopBps(s) + 128e3) / 8 / 1048576));
  const ana = s > PG_KOP_UST + 0.01 ? `Aralık ${pgSn(s)}; en çok ${pgSn(PG_KOP_UST)} seçilebilir.` : s < 0.5 ? 'Başı sonundan önce olmalı.'
    : `Aralık ${pgSn(k.bas)}–${pgSn(k.son)} (${pgSn(s)}). Kopya ${en}×${boy}, yaklaşık ${mb} MB; hazırlanması ${pgSn(s)} sürer.`;
  return (k.hata ? esc(k.hata) + ' ' : '') + ana;
}
function pgKopHtml() {
  const k = pgKop, calis = /hazirlaniyor|yukleniyor/.test(k.durum), hazir = k.durum === 'secim', s = k.son - k.bas;
  return `<div class="pgkopya" id="pgKop"><div id="pgKopYer" class="pgkopyer"></div>` +
    `<p class="bilgi">${esc(k.ad)}, ${pgMb(k.boyut)}${k.sure ? ', ' + pgSn(k.sure) : ''}. Panoya bu aralığın küçük bir kopyası yüklenir; aslı bilgisayarında kalır.</p>` +
    (hazir ? `<div class="pgkopsat"><span class="pgkopc"><button type="button" class="d2 kucuk" data-pgkop="bas">Başı burası</button><span>Baş <b>${pgSn(k.bas)}</b></span></span><span class="pgkopc"><button type="button" class="d2 kucuk" data-pgkop="son">Sonu burası</button><span>Son <b>${pgSn(k.son)}</b></span></span></div>` : '') +
    `<p class="bilgi" id="pgKopBilgi" role="status">${pgKopOzet()}</p>` +
    (calis ? `<div class="ilerle"><i id="pgKopIl"></i></div>` : '') +
    `<div class="pgkopsat">${calis ? `<button type="button" class="d2 kucuk" data-pgkop="iptal" ${k.durum === 'yukleniyor' ? 'disabled' : ''}>Durdur</button>`
      : hazir ? `<button type="button" class="d2 birincil kucuk" data-pgkop="yap" ${s >= 0.5 && s <= PG_KOP_UST + 0.01 ? '' : 'disabled'}>Kopyayı hazırla ve yükle</button>` : ''}` +
    (calis ? '' : `<button type="button" class="d2 kucuk" data-pgkop="vaz">Vazgeç</button>`) + `</div></div>`;
}
function pgKopBagla() {
  const k = pgKop, y = $('#pgKopYer'); if (!k || !y) return;
  if (k.v.parentNode !== y) y.appendChild(k.v);
  const i = $('#pgKopIl'); if (i) i.style.width = Math.round((k.oran || 0) * 100) + '%';
}
async function pgKopAc(f) {
  if (pgKop) pgKopTemizle();
  const v = document.createElement('video'); v.playsInline = true; v.preload = 'metadata'; v.controls = true;
  const k = pgKop = { f, ad: f.name, boyut: f.size, url: URL.createObjectURL(f), v, bas: 0, son: 0, sure: 0, durum: 'yukle', hata: '' };
  v.src = k.url; pgTurAlan();
  const ok = await new Promise(r => {
    const t = setTimeout(() => r(false), 20000);
    v.addEventListener('loadedmetadata', () => { clearTimeout(t); r(true); }, { once: true });
    v.addEventListener('error', () => { clearTimeout(t); r(false); }, { once: true });
  });
  if (pgKop !== k) return;
  if (!ok || !v.videoWidth) { k.durum = 'acilmadi'; pgTurAlan(); return; }
  k.sure = isFinite(v.duration) ? v.duration : 0; k.en0 = v.videoWidth; k.boy0 = v.videoHeight;
  k.son = +Math.min(k.sure || 60, 60).toFixed(1); k.durum = 'secim'; pgTurAlan();
}
async function pgKopyaUret(k) {
  const v = k.v, tur = pgKopTur(), AC = window.AudioContext || window.webkitAudioContext;
  if (!tur || !HTMLCanvasElement.prototype.captureStream || !AC) throw new Error('destek');
  const w0 = v.videoWidth, h0 = v.videoHeight, o = Math.min(1, 1280 / Math.max(w0, h0));
  const en = Math.max(2, Math.round(w0 * o / 2) * 2), boy = Math.max(2, Math.round(h0 * o / 2) * 2); k.en = en; k.boy = boy;
  const cv = document.createElement('canvas'); cv.width = en; cv.height = boy; const cx = cv.getContext('2d');
  if (!k.ac) { k.ac = new AC(); k.kaynak = k.ac.createMediaElementSource(v); k.hop = k.ac.createGain(); k.kaynak.connect(k.hop); k.hop.connect(k.ac.destination); }
  try { await k.ac.resume(); } catch (e) {}
  const hedef = k.ac.createMediaStreamDestination(); k.kaynak.connect(hedef); k.hop.gain.value = 0;
  const st = new MediaStream([...cv.captureStream(30).getVideoTracks(), ...hedef.stream.getAudioTracks()]);
  const sure = Math.max(0.5, k.son - k.bas);
  const rec = new MediaRecorder(st, { mimeType: tur, videoBitsPerSecond: pgKopBps(sure), audioBitsPerSecond: 128000 }); k.kayit = rec;
  const par = []; rec.ondataavailable = e => { if (e.data && e.data.size) par.push(e.data); };
  const bitti = new Promise(r => { rec.onstop = r; rec.onerror = r; });
  const ilerle = p => {
    k.oran = p; k.an = p * sure;
    const i = $('#pgKopIl'), b = $('#pgKopBilgi'); if (i) i.style.width = Math.round(p * 100) + '%';
    if (b && (!k.sonYaz || performance.now() - k.sonYaz > 250)) { k.sonYaz = performance.now(); b.textContent = pgKopOzet(); }
  };
  let dur = false, bekci = 0;
  const kapat = () => { if (dur) return; dur = true; try { v.pause(); } catch (e) {} try { if (rec.state !== 'inactive') rec.stop(); } catch (e) {} };
  try {
    v.controls = false; v.pause();
    await new Promise(r => { const t = setTimeout(r, 5000); v.addEventListener('seeked', () => { clearTimeout(t); r(); }, { once: true }); v.currentTime = k.bas; });
    cx.drawImage(v, 0, 0, en, boy);
    const sonraki = () => (v.requestVideoFrameCallback ? v.requestVideoFrameCallback(ciz) : requestAnimationFrame(ciz));
    const ciz = () => {
      if (dur) return;
      cx.drawImage(v, 0, 0, en, boy); ilerle(Math.min(1, Math.max(0, (v.currentTime - k.bas) / sure)));
      if (k.iptal || v.ended || v.currentTime >= k.son - 0.02) { kapat(); return; }
      sonraki();
    };
    v.addEventListener('ended', kapat, { once: true });
    rec.start(1000); await v.play(); sonraki();
    bekci = setTimeout(kapat, (sure * 2 + 15) * 1000);
    await bitti;
  } finally {
    clearTimeout(bekci); kapat();
    try { k.kaynak.disconnect(hedef); } catch (e) {}
    k.hop.gain.value = 1; v.controls = true;
    st.getTracks().forEach(t => t.stop());
  }
  if (k.iptal) throw new Error('iptal');
  return new Blob(par, { type: rec.mimeType || tur });
}
async function pgKopYap() {
  const k = pgKop, u = $('#pgUyari'); if (!k || k.durum !== 'secim') return;
  const yukle = assets ? f => assets.upload(f) : window.__pgYukleTest;
  if (!yukle) { k.hata = 'Yükleme şu an çalışmıyor; aslının Mac’teki yerini yaz.'; pgTurAlan(); return; }
  k.durum = 'hazirlaniyor'; k.iptal = false; k.hata = ''; k.oran = 0; k.an = 0; pgTurAlan();
  try {
    const b = await pgKopyaUret(k);
    if (pgKop !== k) return;
    if (b.size > 20 * 1024 * 1024) throw new Error('buyuk');
    k.durum = 'yukleniyor'; pgTurAlan();
    const tur = (b.type || 'video/webm').split(';')[0];
    const ad = k.ad.replace(/\.[^.]+$/, '') + '_kopya_' + Math.min(k.en, k.boy) + 'p.' + (/mp4/.test(tur) ? 'mp4' : 'webm');
    const a = await yukle(new File([b], ad, { type: tur }));
    if (pgKop !== k || !pgForm) return;
    pgForm.dosya = { url: a.url, id: a.id, ad: k.ad, kopya: { ad, bas: +k.bas.toFixed(2), son: +k.son.toFixed(2), en: k.en, boy: k.boy, tur, boyut: b.size } };
    pgKopTemizle(); pgTurAlan(); if (u) u.textContent = '';
  } catch (e) {
    if (pgKop !== k) return;
    const m = e && e.message;
    k.durum = 'secim';
    k.hata = m === 'iptal' ? 'Durduruldu.' : m === 'buyuk' ? 'Kopya 20 MB’ı geçti; aralığı kısaltıp yeniden dene.'
      : m === 'destek' ? 'Bu tarayıcı kopya hazırlayamıyor; aslının Mac’teki yerini yaz.' : 'Kopya hazırlanamadı; aralığı kısaltıp yeniden dene ya da aslının Mac’teki yerini yaz.';
    pgTurAlan();
  }
}
''', 'pgDosyaAl')

# ---------- gönderim ve temizlik ----------
degis("  const f = pgForm, u = $('#pgUyari');\n  if (!f.tur)",
      "  const f = pgForm, u = $('#pgUyari');\n  if (pgKop && /hazirlaniyor|yukleniyor/.test(pgKop.durum)) { u.textContent = 'Kopya hazırlanıyor; bitince gönder.'; return; }\n  if (!f.tur)", 'gonder')
degis("  pgForm = null; pgSecili = id;\n  await yaz('deneme', id, govde); pgCiz();",
      "  pgForm = null; pgSecili = id; if (pgKop) pgKopTemizle();\n  await yaz('deneme', id, govde); pgCiz();", 'gonder2')
degis("function pgCiz() {\n  if (pgForm && $('#pgFormu')) pgFormOku();",
      "function pgCiz() {\n  if (!pgForm && pgKop) pgKopTemizle();\n  if (pgForm && $('#pgFormu')) pgFormOku();", 'pgCiz')

# ---------- tıklama ----------
degis("  if (e.target.closest('[data-pgdosya]')) { pgFormOku();",
      "  const kb = e.target.closest('[data-pgkop]');\n"
      "  if (kb && pgKop) {\n"
      "    const k = pgKop, a = kb.dataset.pgkop, t = +(+k.v.currentTime || 0).toFixed(1);\n"
      "    if (a === 'bas') { k.bas = t; if (k.son <= k.bas + 0.4) k.son = +Math.min(k.sure || k.bas + 60, k.bas + 60).toFixed(1); k.hata = ''; pgTurAlan(); }\n"
      "    else if (a === 'son') { k.son = t; if (k.son <= k.bas + 0.4) k.bas = +Math.max(0, k.son - 60).toFixed(1); k.hata = ''; pgTurAlan(); }\n"
      "    else if (a === 'yap') pgKopYap();\n"
      "    else if (a === 'iptal') { k.iptal = true; try { if (k.kayit && k.kayit.state !== 'inactive') k.kayit.stop(); } catch (x) {} }\n"
      "    else if (a === 'vaz') { pgKopTemizle(); pgTurAlan(); }\n"
      "    return;\n"
      "  }\n"
      "  if (e.target.closest('[data-pgdosya]')) { pgFormOku();", 'tik')

# ---------- denemenin sayfası: kopya bilgisi ----------
degis("""  const kaynak = d.dosya && guvenli(d.dosya.url) ? `<video class="pgv" controls playsinline preload="metadata" src="${esc(d.dosya.url)}"></video>` : d.yer ? `<p class="pgyer">Kaynak: ${esc(d.yer)}</p>` : '';""",
      """  const kp = d.dosya && d.dosya.kopya;
  const kaynak = (d.dosya && guvenli(d.dosya.url) ? `<video class="pgv" controls playsinline preload="metadata" src="${esc(d.dosya.url)}"></video>` : '') +
    (kp ? `<p class="pgyer">Panodaki kopya: ${esc(d.dosya.ad)}, ${pgSn(kp.bas)}–${pgSn(kp.son)} aralığı, ${kp.en}×${kp.boy}. ${d.yer ? 'Aslı: ' + esc(d.yer) : 'Aslı bilgisayarda.'}</p>`
      : d.yer ? `<p class="pgyer">${d.dosya ? 'Aslı' : 'Kaynak'}: ${esc(d.yer)}</p>` : '');""", 'detay')

# ---------- deneme kancası ----------
i = s.index('window.__pano = {'); j = s.index('\n', i)
s = s[:j + 1] + "window.__pano.pgKop = () => pgKop && { durum: pgKop.durum, bas: pgKop.bas, son: pgKop.son, sure: pgKop.sure, hata: pgKop.hata, oran: pgKop.oran || 0, en: pgKop.en, boy: pgKop.boy };\nwindow.__pano.pgForm = () => pgForm && JSON.parse(JSON.stringify(pgForm));\n" + s[j + 1:]

open(P, 'w', encoding='utf-8').write(s)
print('yama_pgvideo tamam')
