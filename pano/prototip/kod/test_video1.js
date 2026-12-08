const { JSDOM } = require('jsdom');
const fs = require('fs');
const html = fs.readFileSync(process.argv[2], 'utf8');
const errors = [];
const dom = new JSDOM(html, {
  runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://ornek.test/',
  beforeParse(w) {
    w.HTMLMediaElement.prototype.load = function () {};
    w.HTMLMediaElement.prototype.play = function () { return Promise.resolve(); };
    w.HTMLMediaElement.prototype.pause = function () {};
    w.HTMLCanvasElement.prototype.getContext = function () { return new Proxy({}, { get: () => () => {}, set: () => true }); };
    w.Element.prototype.scrollIntoView = function () {};
    w.ResizeObserver = class { observe() {} };
    w.addEventListener('error', e => errors.push(String(e.error && e.error.stack || e.message)));
  },
});
const w = dom.window, d = w.document, q = s => d.querySelector(s), qa = s => Array.from(d.querySelectorAll(s));
const bekle = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  await bekle(300);
  const o = {};
  w.__pano.git('1-video', 'video'); await bekle(60);
  o.oynatici = !q('#gOyn').classList.contains('gizli');
  o.video = qa('#gOyn video').map(v => v.getAttribute('src') || v.src).slice(0, 2);
  o.metin = q('#gOyn').textContent.replace(/\s+/g, ' ').slice(0, 220);
  o.serit = qa('[class*="srt"], .srt, #srt *').length;
  w.__pano.git('1-video', 'kesim'); await bekle(40);
  o.kesimGorunur = !q('#gKesim').classList.contains('gizli');
  o.hatalar = errors;
  console.log(JSON.stringify(o, null, 1));
  process.exit(0);
})();
