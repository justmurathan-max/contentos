const { JSDOM } = require('jsdom'); const fs = require('fs');
const html = fs.readFileSync('/home/claude/contentos/prototip/index.html', 'utf8');
const errors = [];
const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://ornek.test/',
  beforeParse(w) { w.HTMLMediaElement.prototype.load = function () {}; w.HTMLMediaElement.prototype.play = function () { Object.defineProperty(this, 'paused', { value: false, configurable: true }); return Promise.resolve(); }; w.HTMLMediaElement.prototype.pause = function () { Object.defineProperty(this, 'paused', { value: true, configurable: true }); this.dispatchEvent(new w.Event('pause')); };
    w.HTMLCanvasElement.prototype.getContext = function () { return new Proxy({}, { get: () => () => {}, set: () => true }); }; w.Element.prototype.scrollIntoView = function () {}; w.ResizeObserver = class { observe() {} };
    w.addEventListener('error', e => errors.push(String(e.error && e.error.stack || e.message))); } });
const w = dom.window, d = w.document, q = s => d.querySelector(s), qa = s => Array.from(d.querySelectorAll(s));
const bekle = ms => new Promise(r => setTimeout(r, ms));
const P = () => w.__pano, gor = s => !q(s).classList.contains('gizli');
const kartlar = () => qa('#gPipe .pk').map(li => li.querySelector('b').textContent + ':' + li.querySelector('.pd').textContent).join(', ');
(async () => {
  await bekle(300); const o = {};
  o.liste = qa('#liste .vid').map(b => b.querySelector('b').textContent + ' / ' + b.querySelector('b + span').textContent).join(' | ');
  o.acilis = JSON.stringify(P().durum()) + ' pipe:' + gor('#gPipe') + ' sağ:' + q('#durak').textContent + ' ' + q('#surum').textContent + ' düğme:' + q('#akisBas').textContent + '/' + q('#akisBas').getAttribute('aria-pressed');
  o.keKart = kartlar();
  o.keShort = q('#gPipe .psh').textContent.slice(0, 90);
  o.keBekl = qa('#sPipe .bekl li').map(x => x.textContent).join(' | ');
  q('.vid[data-id="ajan"]').click(); await bekle(10);
  o.ajanKart = kartlar();
  o.ajanShort = q('#gPipe .pshb').textContent + ' satır:' + qa('#gPipe .sr').length + ' | ' + qa('#gPipe .sr')[1].textContent;
  o.ajanBekl = qa('#sPipe .bekl li').length + ' ilk:' + qa('#sPipe .bekl li').slice(0, 3).map(x => x.textContent).join(' ; ');
  q('#gPipe .sd[data-short="short-02"][data-gor="tarz"]').click(); await bekle(10);
  o.short02 = JSON.stringify(P().durum()) + ' liste seçili:' + q('.vid[aria-current="true"] b').textContent + ' düğme:' + q('#akisBas').textContent + ' akış:' + qa('#akisL button').map(b => b.textContent).join(',');
  q('#akisBas').click(); await bekle(10);
  o.geri = JSON.stringify(P().durum());
  q('#gPipe .pk button[data-gor="video"]').click(); await bekle(10);
  o.video = JSON.stringify(P().durum()) + ' oyn:' + gor('#gOyn') + ' düğme:' + q('#akisBas').getAttribute('aria-pressed');
  q('#akisBas').click(); await bekle(10);
  q('#sPipe .bekl button[data-git2="short-11"]').click(); await bekle(10);
  o.bekGit = JSON.stringify(P().durum()) + ' src:' + q('#v').getAttribute('src');
  q('#gPipe') && null;
  // genel not pipeline'da
  P().git('ajan', 'pipeline'); await bekle(10);
  q('#notMetin').value = 'Bu videonun müziğini baştan değiştir'; q('#gonder').click(); await bekle(10);
  const n = P().veri.notlar.find(x => x.metin.startsWith('Bu videonun'));
  o.pipeNot = n.durak + ' genel:' + n.genel + ' satır:' + qa('#notlar li').length;
  // tarz seçimi pipeline'a yansır
  P().git('short-03', 'tarz'); await bekle(10);
  q('#gTarz [data-tarz="t1"]').click(); await bekle(5); q('#onay').click(); await bekle(10);
  P().git('ajan', 'pipeline'); await bekle(10);
  o.sonra = q('#gPipe .sr:nth-child(3)').textContent + ' | ' + q('.vid[data-id="ajan"] b + span').textContent + ' | bekl:' + qa('#sPipe .bekl li').length;
  P().kontrol({ son: '2000-01-01T00:00:00Z' }); q('#kutuBtn').click(); await bekle(5);
  o.kutu = qa('#kpop .kgrup').map(x => x.textContent).join(' ; ');
  q('#kutuBtn').click();
  // yeni video -> pipeline
  q('#yeniBtn').click(); await bekle(10);
  o.yeniBas = 'düğme gizli:' + q('#akisBas').classList.contains('gizli');
  q('#fAd').value = 'Deneme Videosu'; q('#hamForm').dispatchEvent(new w.Event('submit', { cancelable: true, bubbles: true })); await bekle(20);
  o.yeniSonra = JSON.stringify(P().durum()) + ' ' + kartlar().slice(0, 60) + ' | liste:' + qa('#liste .vid').map(b => b.querySelector('b').textContent).join(',');
  o.hatalar = errors; console.log(JSON.stringify(o, null, 1)); w.close();
})();
