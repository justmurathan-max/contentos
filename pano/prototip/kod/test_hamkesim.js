const { JSDOM } = require('jsdom');
const fs = require('fs');
const html = fs.readFileSync(process.argv[2] || '/home/claude/contentos/prototip/index.html', 'utf8');
const errors = [];
const dom = new JSDOM(html, {
  runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://ornek.test/',
  beforeParse(w) {
    w.HTMLMediaElement.prototype.load = function () {};
    w.HTMLMediaElement.prototype.play = function () { Object.defineProperty(this, 'paused', { value: false, configurable: true }); return Promise.resolve(); };
    w.HTMLMediaElement.prototype.pause = function () { Object.defineProperty(this, 'paused', { value: true, configurable: true }); this.dispatchEvent(new w.Event('pause')); };
    w.HTMLCanvasElement.prototype.getContext = function () { return new Proxy({}, { get: () => () => {}, set: () => true }); };
    w.Element.prototype.scrollIntoView = function () {};
    w.ResizeObserver = class { observe() {} };
    w.addEventListener('error', e => errors.push(String(e.error && e.error.stack || e.message)));
  },
});
const w = dom.window, d = w.document, q = s => d.querySelector(s), qa = s => Array.from(d.querySelectorAll(s));
const hc = () => w.dispatchEvent(new w.HashChangeEvent('hashchange'));
const gorunur = s => !q(s).classList.contains('gizli');
const bekle = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  await bekle(300);
  const o = {};
  // 1. video: ham kesim
  w.__pano.git('1-video', 'kesim'); await bekle(30);
  o.gorunur = gorunur('#gKesim');
  o.ozet = q('#kOzet').textContent + ' | ' + q('#kAlt').textContent;
  o.bilgi = q('#kBilgi').textContent;
  o.liste = qa('#kListe li').length + ' li, metinde ' + qa('#kMetin .kes').length + ' kesim, ' + qa('#kMetin h3').length + ' bölüm';
  o.ilkSatir = q('#kListe li').textContent.replace(/\s+/g, ' ').slice(0, 200);
  o.li41 = q('#kListe li:nth-child(41)').textContent.replace(/\s+/g, ' ').slice(0, 220);
  o.acik = (q('#asmAcik') || {}).textContent;
  o.isKart = q('#asmIs') ? q('#asmIs').textContent.replace(/\s+/g, ' ').slice(0, 260) : '-';
  q('#kListe [data-kes="41"]').click(); await bekle(30);
  o.geriAl41 = q('#kOzet b').textContent + ' kalsin:' + q('#kes-41').classList.contains('kalsin') + ' | ' + q('#kAlt').textContent;
  q('#kes-41').click(); await bekle(30);
  o.geri41tekrar = q('#kOzet b').textContent;
  q('#kListe [data-cal="40:birlesim"]').click(); await bekle(30);
  o.birlesim = q('#kListe [data-cal="40:birlesim"]').getAttribute('aria-pressed') + ' t=' + w.document.querySelector('audio') ? 'ok' : '';
  o.metinBas = q('#kMetin').textContent.slice(0, 160);
  // Script görünümü
  o.gorDugme = gorunur('#kGor');
  q('#kGor [data-kgor="script"]').click(); await bekle(30);
  o.script = gorunur('#kScript') + ' metin gizli:' + !gorunur('#kMetin') + ' | ' + q('#kBilgi').textContent.slice(0, 60);
  o.scriptOzet = q('#kScript .sc-ozet').textContent.replace(/\s+/g, ' ').slice(0, 400);
  o.scriptSay = 'yok ' + qa('#kScript .sc-y').length + ' farklı ' + qa('#kScript .sc-f').length + ' var ' + qa('#kScript .sc-v').length + ' prompt ' + qa('#kScript .sc-prompt').length + ' başlık ' + qa('#kScript h3').length + '+' + qa('#kScript h4').length;
  q('#kScript [data-scgit]').click(); await bekle(30);
  q('#kGor [data-kgor="kesim"]').click(); await bekle(30);
  o.geriKesim = gorunur('#kMetin') + ' ' + !gorunur('#kScript') + ' | ' + q('#kBilgi').textContent.slice(0, 40);
  // pano ana ekranı ve akış
  o.akis = qa('#akisL .n').map(x => x.textContent).join(',');
  // KE gerilemesi yok mu
  w.__pano.git('kendini-egit', 'kesim'); await bekle(30);
  o.keGor = gorunur('#kGor') + ' ' + gorunur('#kMetin');
  o.ke = q('#kOzet b').textContent + ' | ' + q('#kAlt').textContent + ' | ' + q('#kBilgi').textContent.slice(0, 40) + ' | li ' + qa('#kListe li').length;
  o.hatalar = errors.length ? errors.slice(0, 5) : 'yok';
  console.log(JSON.stringify(o, null, 1));
  process.exit(0);
})();
