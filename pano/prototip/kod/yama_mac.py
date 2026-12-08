# Pano: Claude bölümü, birinci adım (28 Kas 2026).
# Panonun Mac uygulaması olarak kurulması ve Mac denemesi: tam erişim, ContentOS klasörü, Claude Code, Claude'un cevabı.
# Sıra: yama_pano, yama_kaydet, yama_ses_ekran, yama_mac, kur.  Sonuç veritabanında `mac/deneme`.
P = 'sablon.html'
t = open(P, encoding='utf-8').read()

def degistir(eski, yeni):
    global t
    assert t.count(eski) == 1, ('bulunamadı ya da birden çok', eski[:70], t.count(eski))
    t = t.replace(eski, yeni)

CSS = """<style>
.cl-acik{color:var(--ink2);max-width:660px;line-height:1.55;margin:0 0 22px}
.cl-kart{background:var(--yuz2);border:1px solid var(--c2);border-radius:14px;padding:18px 20px;max-width:720px;display:flex;flex-direction:column;gap:12px}
.cl-ust{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.cl-bas{margin:0;font-weight:600}
.cl-not{margin:0;color:var(--ink2);line-height:1.5}
.cl-kart button{align-self:flex-start;padding:8px 14px;border-radius:9px;border:1px solid var(--c3);background:var(--c1);color:var(--ink);font:inherit;cursor:pointer}
.cl-kart button.birincil{background:var(--kirD);border-color:var(--kirD);color:#fff;font-weight:600}
.cl-kart button:disabled{opacity:.6;cursor:default}
.cl-adim{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
.cl-adim li{display:flex;flex-direction:column;gap:3px;padding:10px 12px;border-radius:0 10px 10px 0;background:var(--sec);border-left:3px solid var(--c4)}
.cl-adim li.tamam{border-left-color:var(--ink)}
.cl-adim li.hata{border-left-color:var(--kir)}
.cl-adim li.bekl{border-left-color:var(--sol)}
.cl-adim li b{font-weight:600}
.cl-adim li span{color:var(--ink2);font-size:13px;line-height:1.45;overflow-wrap:anywhere}
.cl-adim li.hata span{color:var(--kir)}
</style>
"""
MANIFEST = '<script type="application/json" id="claude-artifacts-manifest">{"permissions": ["full-access"]}</script>\n'
degistir('</head>', CSS + MANIFEST + '</head>')
degistir('<button data-ekran="playground">Playground</button></nav>',
         '<button data-ekran="playground">Playground</button><button data-ekran="claude">Claude</button></nav>')
degistir('<section class="ekran gizli" id="ek-playground" aria-label="Playground"><div class="sayfa genis" id="pgSayfa"></div></section>',
         '<section class="ekran gizli" id="ek-playground" aria-label="Playground"><div class="sayfa genis" id="pgSayfa"></div></section>'
         ' <section class="ekran gizli" id="ek-claude" aria-label="Claude"><div class="sayfa" id="clSayfa"></div></section>')
degistir("const EKRANLAR = ['pano', 'inceleme', 'shorts', 'short', 'marka', 'takvim', 'playground'];",
         "const EKRANLAR = ['pano', 'inceleme', 'shorts', 'short', 'marka', 'takvim', 'playground', 'claude'];")

JS = r"""
// ---------- Claude bölümü: Mac uygulaması ve Mac denemesi (28 Kas) ----------
let masa = null;
const CL_KOKLER = ['~/Claude Video Edit/ContentOS', '~/Desktop/Claude Video Edit/ContentOS'];
const CL_YOLLAR = ['~/.local/bin/claude', '~/.claude/local/claude', '/opt/homebrew/bin/claude', '/usr/local/bin/claude', '~/.npm-global/bin/claude'];
let clDurum = { adimlar: [], calisiyor: false, izinYok: false };
const clTirnak = s => "'" + String(s).replace(/'/g, "'\\''") + "'";
const clUygulama = () => !!(masa && masa.fs);
function clCiz() {
  const k = $('#clSayfa'); if (!k) return;
  let h = '<h1>Claude</h1>';
  if (!clUygulama()) {
    h += `<p class="cl-acik">Claude paneli panonun Mac uygulamasında çalışır: buraya yazdığın mesaj Mac'teki Claude Code'a gider, işi orada yapar ve cevabı buraya yazar.</p>`;
    h += `<div class="cl-kart" id="clKur"><p class="cl-bas">Mac uygulaması</p><p class="cl-not" id="clKurNot">Bakılıyor…</p></div>`;
    k.innerHTML = h; clKurDurum(); return;
  }
  const dug = clDurum.calisiyor ? 'Çalışıyor…' : (clDurum.adimlar.length ? 'Yeniden dene' : 'Denemeyi başlat');
  h += `<p class="cl-acik">Mac uygulamasındasın. Önce kısa bir deneme: Mac'e erişim, ContentOS klasörü, Claude Code ve Claude'un cevabı. Deneme hiçbir dosyayı değiştirmez.</p>`;
  h += `<div class="cl-kart"><div class="cl-ust"><p class="cl-bas">Mac denemesi</p><button class="birincil" id="clDene" ${clDurum.calisiyor ? 'disabled' : ''}>${dug}</button></div>`;
  if (clDurum.adimlar.length) h += '<ol class="cl-adim">' + clDurum.adimlar.map(a => `<li class="${esc(a.durum)}"><b>${esc(a.ad)}</b><span>${esc(a.not || '')}</span></li>`).join('') + '</ol>';
  if (clDurum.izinYok) h += '<button id="clIzin">İzinleri aç</button>';
  h += '</div>';
  k.innerHTML = h;
}
async function clKurDurum() {
  const not = $('#clKurNot'), kutu = $('#clKur'); if (!not || !kutu) return;
  let s = 'unavailable';
  try { if (masa && masa.install) s = await masa.install.state(); } catch (e) {}
  if (s === 'available') {
    not.textContent = "Panoyu Mac uygulaması olarak kur: Dock'ta kendi ikonuyla açılır, Claude paneli orada çalışır.";
    if (!$('#clKurBtn')) { const b = document.createElement('button'); b.className = 'birincil'; b.id = 'clKurBtn'; b.textContent = 'Mac uygulaması olarak kur'; kutu.appendChild(b); }
  } else if (s === 'installed') {
    not.textContent = "Uygulama bu Mac'te kurulu. Dock'tan ya da Launchpad'den «ContentOS» uygulamasını aç; bu bölüm orada çalışır.";
  } else {
    not.textContent = "Kurulum düğmesi Claude masaüstü uygulamasında görünür: panoyu orada açıp bu bölüme gel ya da panonun menüsünden «Uygulama olarak kur»u seç.";
  }
}
async function clDene() {
  if (clDurum.calisiyor || !clUygulama()) return;
  clDurum = { adimlar: [], calisiyor: true, izinYok: false }; clCiz();
  const sonuc = { zaman: simdiISO(), hatalar: [] };
  const adim = (ad, not) => { clDurum.adimlar.push({ ad, durum: 'bekl', not }); clCiz(); return clDurum.adimlar.length - 1; };
  const bitti = (i, durum, not) => { clDurum.adimlar[i].durum = durum; clDurum.adimlar[i].not = not; clCiz(); };
  let bilgi = null, ev = null;
  try {
    let i = adim("Mac'e tam erişim", 'İzin soruluyor…');
    let st = 'unavailable';
    try { const r = await masa.permissions.request(['full-access']); st = r && r['full-access']; } catch (e) { st = 'hata: ' + (e && e.message || e); }
    sonuc.erisim = st;
    if (st !== 'granted') { clDurum.izinYok = st === 'denied'; bitti(i, 'hata', st === 'denied' ? 'İzin verilmedi; «İzinleri aç» ile açabilirsin.' : 'Tam erişim yok (' + st + ').'); throw new Error('erisim'); }
    try { bilgi = await masa.os.info(); ev = bilgi.homedir; } catch (e) {}
    sonuc.makine = bilgi ? { ad: bilgi.hostname, cekirdek: bilgi.cpus, kullanici: bilgi.username } : null;
    bitti(i, 'tamam', bilgi ? `Verildi · ${bilgi.hostname}, ${bilgi.cpus} çekirdek` : 'Verildi');

    i = adim('ContentOS klasörü', 'Aranıyor…');
    let kok = null;
    for (const y of CL_KOKLER) { try { if (await masa.fs.exists(y + '/videolar')) { kok = y; break; } } catch (e) {} }
    if (!kok) { bitti(i, 'hata', 'Bulunamadı: ' + CL_KOKLER.join(' ya da ')); sonuc.hatalar.push('klasor'); }
    else {
      sonuc.kok = kok;
      let not = kok.slice(2);
      try { const d = JSON.parse(await masa.fs.readFile(kok + '/videolar/ajan/durum.json', 'utf8')); const s = String(d.sonraki_adim || ''); sonuc.sonraki = s.slice(0, 200); not += ' · Ajan, sıradaki: ' + s.slice(0, 110) + (s.length > 110 ? '…' : ''); }
      catch (e) { not += ' · Ajan kaydı okunamadı: ' + (e && e.message || e); }
      bitti(i, 'tamam', not);
    }

    i = adim('Claude Code', 'Aranıyor…');
    let yol = null;
    try { const r = await masa.childProcess.exec("/bin/zsh -ilc 'whence -p claude'", { timeout: 20000 }); const s = String(r.stdout || '').trim().split('\n').pop() || ''; if (s.startsWith('/')) yol = s; } catch (e) {}
    if (!yol) for (const y of CL_YOLLAR) { try { if (await masa.fs.exists(y)) { yol = y.startsWith('~/') && ev ? ev + y.slice(1) : y; break; } } catch (e) {} }
    if (!yol) { bitti(i, 'hata', 'Bulunamadı: Claude Code bu Mac\'te kurulu değil ya da başka bir yerde.'); sonuc.hatalar.push('claude-yok'); throw new Error('claude'); }
    sonuc.claudeYol = yol;
    let surum = '';
    try { const r = await masa.childProcess.exec('/bin/zsh -ilc ' + clTirnak(clTirnak(yol) + ' --version'), { timeout: 30000 }); surum = String(r.stdout || r.stderr || '').trim().split('\n').pop() || ''; }
    catch (e) { surum = 'sürüm okunamadı: ' + (e && e.message || e); }
    sonuc.surum = surum;
    bitti(i, 'tamam', yol + ' · ' + surum);

    i = adim('Claude cevap veriyor mu', 'Soruldu, bekleniyor (en çok 2,5 dk)…');
    const soru = 'ContentOS panosundan bağlantı denemesi. Tek kısa Türkçe cümleyle cevap ver: hazır mısın?';
    const yer = kok && ev ? 'cd ' + clTirnak(ev + kok.slice(1)) + ' && ' : '';
    const kom = yer + clTirnak(yol) + ' -p ' + clTirnak(soru) + ' --output-format json --max-turns 1';
    let r = null;
    try { r = await masa.childProcess.exec('/bin/zsh -ilc ' + clTirnak(kom), { timeout: 150000 }); }
    catch (e) { bitti(i, 'hata', 'Çalışmadı: ' + (e && e.message || e)); sonuc.hatalar.push('cevap'); throw new Error('cevap'); }
    const cikti = String(r.stdout || '').trim();
    let js = null; { const a = cikti.lastIndexOf('{"type"'); try { js = JSON.parse(a >= 0 ? cikti.slice(a) : cikti); } catch (e) {} }
    if (js && js.result != null) {
      sonuc.cevap = String(js.result).slice(0, 300); sonuc.oturum = js.session_id || null;
      bitti(i, js.is_error ? 'hata' : 'tamam', '«' + String(js.result).slice(0, 220) + '»');
    } else {
      const ham = (cikti || String(r.stderr || '') || '(boş)').slice(0, 240);
      sonuc.cevap = ham; sonuc.hatalar.push('cikti'); bitti(i, 'hata', 'Beklenmedik çıktı: ' + ham);
    }
  } catch (e) { /* adımın notunda */ }
  clDurum.calisiyor = false; clCiz();
  if (db) { try { await db.doc('mac/deneme').set(sonuc); } catch (e) {} }
}
function clIkon() {
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d');
  g.fillStyle = '#121110'; g.beginPath(); g.roundRect(8, 8, 240, 240, 54); g.fill();
  g.shadowColor = 'rgba(255,255,255,.55)'; g.shadowBlur = 14; g.strokeStyle = '#F4F4F4'; g.lineWidth = 11;
  g.beginPath(); g.arc(128, 128, 66, 0.35 * Math.PI, 1.85 * Math.PI); g.stroke();
  g.shadowColor = 'rgba(255,150,40,.8)'; g.shadowBlur = 18; g.fillStyle = '#FFB13B';
  g.beginPath(); g.arc(128 + 66 * Math.cos(0.35 * Math.PI), 128 + 66 * Math.sin(0.35 * Math.PI), 13, 0, 2 * Math.PI); g.fill();
  return c.toDataURL('image/png');
}
document.addEventListener('click', async e => {
  if (e.target.closest('#clKurBtn')) {
    const not = $('#clKurNot');
    try { const r = await masa.install.request(); if (not) not.textContent = r === 'installed' ? "Kurulum başladı; bitince Dock'tan «ContentOS»u aç." : r === 'cancelled' ? 'Kurulumu iptal ettin.' : 'Kurulum şu an yapılamadı (' + r + ').'; }
    catch (err) { if (not) not.textContent = 'Kurulum açılamadı: ' + (err && err.message || err); }
    return;
  }
  if (e.target.closest('#clIzin')) { try { await masa.permissions.manage(); } catch (err) {} return; }
  if (e.target.closest('#clDene')) clDene();
});
kullan('desktop').then(m => {
  masa = m; clCiz();
  if (clUygulama() && masa.app && masa.app.dock) { try { masa.app.dock.setIcon(clIkon()).catch(() => {}); } catch (err) {} }
});
clCiz();
"""
ANCHOR = "const kullan = n => (window.claude && typeof window.claude.use === 'function') ? Promise.resolve(window.claude.use(n)).catch(() => null) : Promise.resolve(null);"
degistir(ANCHOR, ANCHOR + JS)
open(P, 'w', encoding='utf-8').write(t)
print('yama_mac: tamam')
