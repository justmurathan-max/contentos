// Playground: sekme, boş hal, yeni deneme formu, gönderim, not, Claude sonucu, markaya ekle, sil, Claude'a gidecek
const { JSDOM } = require('jsdom'); const fs = require('fs');
const html = fs.readFileSync(process.argv[2] || 'index.html', 'utf8');
const errors = [];
const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://ornek.test/',
  beforeParse(w) { w.HTMLMediaElement.prototype.load = function () {}; w.HTMLMediaElement.prototype.play = function () { return Promise.resolve(); }; w.HTMLMediaElement.prototype.pause = function () {};
    w.HTMLCanvasElement.prototype.getContext = function () { return new Proxy({}, { get: () => () => {}, set: () => true }); }; w.Element.prototype.scrollIntoView = function () {}; w.ResizeObserver = class { observe() {} };
    w.addEventListener('error', e => errors.push(String(e.error && e.error.stack || e.message))); } });
const w = dom.window, d = w.document, q = s => d.querySelector(s), qa = s => Array.from(d.querySelectorAll(s));
const bekle = ms => new Promise(r => setTimeout(r, ms)); const P = () => w.__pano, gorunur = s => !q(s).classList.contains('gizli');
const gonder = f => f.dispatchEvent(new w.Event('submit', { cancelable: true, bubbles: true }));
(async () => {
  await bekle(300); const o = {};
  P().kontrol({ son: '2026-11-22T16:40:00Z', ozet: 'deneme' });
  o.sekmeler = qa('.sek button').map(b => b.textContent).join(',');
  q('.sek button[data-ekran="playground"]').click(); await bekle(30);
  o.acik = 'pg:' + gorunur('#ek-playground') + ' takvim:' + gorunur('#ek-takvim') + ' h1:' + q('#pgSayfa h1').textContent + ' bos:' + !!q('#pgSayfa .pgbos');
  q('#pgSayfa .pgbos [data-pgyeni]').click(); await bekle(5);
  o.form = 'form:' + !!q('#pgFormu') + ' tur:' + qa('#pgFormu [data-pgtur]').map(b => b.textContent).join('/') + ' yeniAktif:' + q('#pgSayfa .yenib').getAttribute('aria-current');
  gonder(q('#pgFormu')); await bekle(5);
  o.bos1 = q('#pgUyari').textContent;
  q('#pgFormu [data-pgtur="video"]').click(); await bekle(5);
  q('#pgAd').value = 'Zoom denemesi'; q('#pgIstek').value = 'Bu klibe alt metin ve tek anlık zoom dene.';
  gonder(q('#pgFormu')); await bekle(5);
  o.bos2 = q('#pgUyari').textContent + ' ad:' + q('#pgAd').value;
  q('#pgYer').value = 'Masaüstü, deneme klibi.mov'; q('#pgLink').value = 'ftp://x';
  gonder(q('#pgFormu')); await bekle(5);
  o.bos3 = q('#pgUyari').textContent;
  q('#pgLink').value = 'https://www.youtube.com/watch?v=abc&t=12';
  gonder(q('#pgFormu')); await bekle(10);
  const dn = P().veri.deneme[0];
  o.gonder = JSON.stringify({ ad: dn.ad, tur: dn.tur, istek: dn.istek, yer: dn.yer, link: dn.link }) + ' secili:' + (P().pg().secili === dn.id) + ' durum:' + q('#pgSayfa .pgdur').textContent + ' akış:' + qa('#pgSayfa .pgm').length + ' liste:' + qa('#pgSayfa .pgk').map(x => x.textContent).join(' | ');
  // ikinci deneme: sıfırdan
  q('#pgSayfa .yenib').click(); await bekle(5); q('#pgFormu [data-pgtur="sifir"]').click(); await bekle(5);
  o.sifirAlan = q('#pgTurAlan').textContent.slice(0, 40);
  q('#pgIstek').value = 'Bir fikrin büyüyüşü, 8 saniye.'; gonder(q('#pgFormu')); await bekle(10);
  o.ikinci = P().veri.deneme.map(x => x.ad + '/' + x.tur).join(', ') + ' listeSira:' + qa('#pgSayfa .pgk b').map(x => x.textContent).join(',');
  // not
  q('#pgNot').value = 'Zoom biraz daha yavaş olsun'; gonder(q('#pgNotFormu')); await bekle(10);
  o.not = P().veri.denemeNot.map(n => n.metin).join(',') + ' akış:' + qa('#pgSayfa .pgm').length;
  // Claude'un sonucu (veritabanından gelmiş gibi)
  const sec = P().pg().secili;
  P().veri.denemeSonuc.push({ id: 's1', deneme: sec, surum: 'Deneme 1', not: 'Fikri bir tohumdan ağaca büyüttüm.', klip: 'medya/s01.mp4', kare: 'medya/s01_kart.jpg', zaman: new w.Date(Date.now() + 5000).toISOString() });
  P().yenile('denemeSonuc'); await bekle(5);
  o.sonuc = 'durum:' + q('#pgSayfa .pgdur').textContent + ' sende:' + q('#pgSayfa .pgdur').classList.contains('sende') + ' video:' + !!q('#pgSayfa .pgm.claude video') + ' kart:' + (q('#pgSayfa .pgk[aria-current="true"] .pgkv').getAttribute('style') || '');
  q('#pgSayfa [data-pgmarka="s1"]').click(); await bekle(5);
  o.marka = 'not:' + JSON.stringify(P().veri.denemeNot.filter(n => n.karar).map(n => [n.sonuc, n.karar])) + ' yazı:' + q('#pgSayfa .pgsd').textContent;
  // Claude'a gidecek
  o.kutu = q('#kutuSay').textContent; q('#kutuBtn').click(); await bekle(5);
  o.kpop = qa('#kpop .kgrup').map(x => x.textContent).join(' ; ');
  q('#kpop .kgrup[data-kutugit="playground"]').click(); await bekle(30);
  o.kutuGit = 'pg:' + gorunur('#ek-playground');
  // sil
  q('#pgSayfa [data-pgsil]').click(); await bekle(5); o.sil1 = q('#pgSayfa [data-pgsil]').textContent;
  q('#pgSayfa [data-pgsil]').click(); await bekle(10);
  o.sil2 = 'kalan:' + P().veri.deneme.length + ' notKalan:' + P().veri.denemeNot.filter(n => n.deneme === sec).length + ' secili:' + (P().pg().secili === P().veri.deneme[0].id);
  // sekmeler arası
  q('.sek button[data-ekran="inceleme"]').click(); await bekle(30);
  o.inceleme = gorunur('#ek-inceleme') + ' pgGizli:' + !gorunur('#ek-playground');
  o.hatalar = errors; console.log(JSON.stringify(o, null, 1)); w.close();
})();
