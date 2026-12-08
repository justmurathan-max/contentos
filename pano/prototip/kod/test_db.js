const { JSDOM } = require('jsdom'); const fs = require('fs');
const html = fs.readFileSync('/home/claude/contentos/prototip/index.html', 'utf8');
const ops = JSON.parse(fs.readFileSync('/tmp/ops_db.json', 'utf8'));
const errors = [];
const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://ornek.test/',
  beforeParse(w) { w.HTMLMediaElement.prototype.load = function () {}; w.HTMLMediaElement.prototype.play = function () { return Promise.resolve(); }; w.HTMLMediaElement.prototype.pause = function () {};
    w.HTMLCanvasElement.prototype.getContext = function () { return new Proxy({}, { get: () => () => {}, set: () => true }); }; w.Element.prototype.scrollIntoView = function () {}; w.ResizeObserver = class { observe() {} };
    w.addEventListener('error', e => errors.push(String(e.error && e.error.stack || e.message))); } });
const w = dom.window, d = w.document, q = s => d.querySelector(s), qa = s => Array.from(d.querySelectorAll(s));
setTimeout(() => {
  const vids = ops.filter(o => o.path.startsWith('videolar/')).map(o => Object.assign({ id: o.path.split('/')[1] }, o.data));
  vids[1].duraklar.video.surum = 'v18';
  w.__pano.canli(vids);
  const out = { liste: qa('.vid b').map(b => b.textContent).join(',') };
  q('#degisen').click(); out.degisen = q('#degisen').getAttribute('aria-checked');
  q('.vid[data-id="ajan"]').click(); out.ajanSurum = q('#surum').textContent;
  out.hatalar = errors; console.log(JSON.stringify(out, null, 1)); w.close();
}, 300);
