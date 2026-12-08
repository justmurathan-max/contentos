const { JSDOM } = require('jsdom'); const fs = require('fs');
const html = fs.readFileSync('/home/claude/contentos/prototip/index.html', 'utf8');
const errors = [];
const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://ornek.test/',
  beforeParse(w) { w.HTMLMediaElement.prototype.load = function () {}; w.HTMLMediaElement.prototype.play = function () { return Promise.resolve(); }; w.HTMLMediaElement.prototype.pause = function () {};
    w.HTMLCanvasElement.prototype.getContext = function () { return new Proxy({}, { get: () => () => {}, set: () => true }); }; w.Element.prototype.scrollIntoView = function () {}; w.ResizeObserver = class { observe() {} };
    w.addEventListener('error', e => errors.push(String(e.error && e.error.stack || e.message))); } });
const w = dom.window, d = w.document, q = s => d.querySelector(s), qa = s => Array.from(d.querySelectorAll(s));
// canlı db'deki üç belge (22 Kas 17:20)
const docs = [
 {id:'ajan',ad:'Ajan',akis:'video',duraklar:{ses:{onay:'ajan__ses__muadil',surum:'Muadil',surumId:'muadil',tip:'ses'},video:{ek:"v17'de değişen yer",eksik:[{ad:'SR-13 ekran kaydı, 25:54',id:'sr-13'},{ad:'SS-05 görüntü, 27:48',id:'ss-05'}],onay:'ajan__video__v17',src:'medya/ajan_v17_degisen.mp4',surum:'v17',surumId:'v17',tip:'oynatici'}},sende:['video','ses'],sira:2,sure:'28:54',thumb:'medya/ajan.jpg',varsayilan:'video'},
 {id:'kendini-egit',ad:'Kendini Eğit',akis:'onizleme',duraklar:{harita:{src:'medya/ke_v2_kaynak.mp4',surum:'İlk 5 dk',surumId:'v3',tip:'oynatici',turler:true},kesim:{onay:'kendini-egit__kesim__oneri1',surum:'Öneri 1',surumId:'oneri1',tip:'kesim'},onizleme:{degisen:[{a:64.6,b:71.2},{a:105.69,b:115.36}],onay:'kendini-egit__onizleme__v1',onceki:{ad:'V2 kaynak',src:'medya/ke_v2_kaynak.mp4'},src:'medya/ke_v1.mp4',surum:'v1',surumId:'v1',tip:'oynatici',turler:true}},haritaSure:298.72,sende:['kesim','onizleme'],sira:1,sure:'28:23',thumb:'medya/ke.jpg',varsayilan:'onizleme'},
 {id:'short-11',ad:'Short 11',akis:'short',dikey:true,duraklar:{short:{onay:'short-11__short__21kas',onceki:{ad:'8 Kasım',src:'medya/s11_8kasim.mp4'},src:'medya/s11.mp4',surum:'21 Kas',surumId:'21kas',tip:'oynatici'}},sende:['short'],sira:6,thumb:'medya/s11.jpg',varsayilan:'short'}];
setTimeout(() => {
  w.__pano.canli(docs);
  const out = { liste: qa('.vid').map(b => b.querySelector('b').textContent.slice(0, 14) + '/' + b.querySelector('b + span').textContent).join(' | ') };
  w.__pano.git('short-11');
  out.s11 = qa('#akisL button').map(b => b.textContent + (b.classList.contains('n') ? '*' : b.classList.contains('g') ? '+' : '')).join(',') + ' src:' + q('#v').getAttribute('src') + ' önceki:' + !q('#onceki').classList.contains('gizli');
  q('#akisL [data-gor="tarz"]').click(); out.s11tarz = q('#sTarz').textContent.trim();
  q('.vid[data-id="kendini-egit"]').click(); out.ke = qa('#akisL button').map(b => b.textContent + (b.classList.contains('n') ? '*' : b.classList.contains('g') ? '+' : '')).join(',');
  out.hatalar = errors; console.log(JSON.stringify(out, null, 1)); w.close();
}, 300);
