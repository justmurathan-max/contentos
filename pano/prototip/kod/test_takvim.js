// üst barda Takvim: sekme, tepsi (video video), tıkla-yerleştir, sürükle-bırak, pencere, Claude'a gidecek, video ekranındaki günler
const { JSDOM } = require('jsdom'); const fs = require('fs');
const html = fs.readFileSync(process.argv[2] || 'index.html', 'utf8');
const errors = [];
const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://ornek.test/',
  beforeParse(w) { w.HTMLMediaElement.prototype.load = function () {}; w.HTMLMediaElement.prototype.play = function () { Object.defineProperty(this, 'paused', { value: false, configurable: true }); return Promise.resolve(); }; w.HTMLMediaElement.prototype.pause = function () { Object.defineProperty(this, 'paused', { value: true, configurable: true }); this.dispatchEvent(new w.Event('pause')); };
    w.HTMLCanvasElement.prototype.getContext = function () { return new Proxy({}, { get: () => () => {}, set: () => true }); }; w.Element.prototype.scrollIntoView = function () {}; w.ResizeObserver = class { observe() {} };
    w.addEventListener('error', e => errors.push(String(e.error && e.error.stack || e.message))); } });
const w = dom.window, d = w.document, q = s => d.querySelector(s), qa = s => Array.from(d.querySelectorAll(s));
const bekle = ms => new Promise(r => setTimeout(r, ms)); const P = () => w.__pano;
const surukle = (tip, el, dt) => { const e = new w.Event(tip, { bubbles: true, cancelable: true }); Object.defineProperty(e, 'dataTransfer', { value: dt }); el.dispatchEvent(e); return e; };
const gorunur = s => !q(s).classList.contains('gizli');
(async () => {
  await bekle(300); const o = {};
  P().kontrol({ son: '2026-11-22T16:40:00Z', ozet: 'deneme' });
  o.sekmeler = qa('.sek button').map(b => b.textContent).join(',');
  o.videoEkrani = qa('#gPipe .bolum').map(b => b.getAttribute('aria-label')).join(',') + ' takvimYok:' + !q('#gPipe #tkBolum');
  q('.sek button[data-ekran="takvim"]').click(); await bekle(30);
  o.acildi = 'takvim:' + gorunur('#ek-takvim') + ' inceleme:' + gorunur('#ek-inceleme') + ' marka:' + gorunur('#ek-marka') + ' aktif:' + q('.sek [aria-current=page]').textContent + ' h1:' + q('#takvimSayfa h1').textContent;
  o.tepsi = qa('#takvimSayfa .tgrup').map(g => g.querySelector('.tva').textContent + ':' + qa('#takvimSayfa .tgrup').indexOf(g) + ':' + Array.from(g.querySelectorAll('.tk')).map(b => b.textContent).join('/')).join(' | ');
  o.hucre = qa('#takvimSayfa .tgun').length + ' bugun:' + qa('#takvimSayfa .tgun.bugun').length + ' aralik:' + q('#takvimSayfa .ar').textContent;
  const gunler = qa('#takvimSayfa .tgun').map(x => x.dataset.gun), bi = qa('#takvimSayfa .tgun').findIndex(x => x.classList.contains('bugun'));
  const g5 = gunler[bi + 5], g7 = gunler[bi + 7], g12 = gunler[bi + 12];
  // tıkla-yerleştir
  q('#takvimSayfa .tk[data-tko="short-02"]').click(); await bekle(5);
  o.secili = P().takvim().secili + ' ipucu:' + q('#takvimSayfa .tkipucu').textContent;
  q(`#takvimSayfa [data-gun="${g5}"] .tno`).click(); await bekle(5);
  const t1 = P().veri.takvim.find(x => x.id === 'short-02');
  o.yerlesti = JSON.stringify({ video: t1.video, tur: t1.tur, gun: t1.gun === g5 }) + ' kart:' + q(`#takvimSayfa [data-gun="${g5}"] .tkc`).textContent;
  // sürükle: KE Long ve Ajan Long
  const dt = { effectAllowed: '', dropEffect: '', setData() {}, getData() { return ''; } };
  let el = q('#takvimSayfa .tk[data-tko="kendini-egit"]');
  surukle('dragstart', el, dt); surukle('dragover', q(`#takvimSayfa [data-gun="${g7}"]`), dt); surukle('drop', q(`#takvimSayfa [data-gun="${g7}"]`), dt); surukle('dragend', el, dt); await bekle(5);
  el = q('#takvimSayfa .tk[data-tko="ajan"]');
  surukle('dragstart', el, dt); surukle('dragover', q(`#takvimSayfa [data-gun="${g7}"]`), dt); surukle('drop', q(`#takvimSayfa [data-gun="${g7}"]`), dt); surukle('dragend', el, dt); await bekle(5);
  o.ayniGun = qa(`#takvimSayfa [data-gun="${g7}"] .tkc`).map(x => x.querySelector('b').textContent + '/' + x.querySelector('.dur').textContent).join(', ');
  o.keGrupGitti = !qa('#takvimSayfa .tgrup .tva').some(x => x.textContent === 'Kendini Eğit');
  // takvimdeki kartı taşı
  el = q('#takvimSayfa .tkc[data-tko="short-02"]');
  surukle('dragstart', el, dt); surukle('dragover', q(`#takvimSayfa [data-gun="${g12}"]`), dt); surukle('drop', q(`#takvimSayfa [data-gun="${g12}"]`), dt); await bekle(5);
  o.tasindi = P().veri.takvim.find(x => x.id === 'short-02').gun === g12;
  // pencere
  q('#takvimSayfa .tkc[data-tko="short-02"]').click(); await bekle(5);
  o.pop = q('#tkpop .tpb b').textContent + ' | ' + q('#tkpop .tpg').textContent + ' | ' + q('#tkpop .tpd').textContent;
  q('#tkSaat').value = '19:00'; q('#tkSaat').dispatchEvent(new w.Event('change', { bubbles: true })); await bekle(5);
  o.saat = q('#takvimSayfa .tkc[data-tko="short-02"] .dur').textContent;
  q('#tkpop [data-tkp="ac"]').click(); await bekle(30);
  o.ac = JSON.stringify(P().durum()) + ' inceleme:' + gorunur('#ek-inceleme') + ' takvim:' + gorunur('#ek-takvim');
  // video ekranında günler
  q('.vid[data-id="ajan"]').click(); await bekle(5);
  o.videoGun = 'short02:' + (q('#gPipe .skart[data-short="short-02"] .sgun') || {}).textContent + ' yayin:' + (q('#gPipe .ray li:last-child small') || {}).textContent;
  // Claude'a gidecek
  o.kutu = q('#kutuSay').textContent;
  q('#kutuBtn').click(); await bekle(5);
  o.kpop = qa('#kpop .kgrup').map(x => x.textContent).join(' ; ');
  q('#kpop .kgrup[data-kutugit="takvim"]').click(); await bekle(30);
  o.kutuGit = 'takvim:' + gorunur('#ek-takvim');
  // çıkar ve Escape
  q('#takvimSayfa .tkc[data-tko="ajan"]').click(); await bekle(5);
  q('#tkpop [data-tkp="cikar"]').click(); await bekle(5);
  o.cikar = JSON.stringify(P().veri.takvim.find(x => x.id === 'ajan').gun) + ' tepside:' + !!q('#takvimSayfa .tk[data-tko="ajan"]');
  q('#takvimSayfa .tk[data-tko="short-03"]').click(); await bekle(5);
  d.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); await bekle(5);
  o.esc = 'secili:' + P().takvim().secili;
  // gezinme
  q('#takvimSayfa [data-tk="ileri"]').click(); await bekle(5);
  o.ileri = P().takvim().kaydir + ' ' + q('#takvimSayfa .ar').textContent + ' bugunBtn:' + !q('#takvimSayfa [data-tk="bugun"]').classList.contains('gizli');
  q('#takvimSayfa [data-tk="bugun"]').click(); await bekle(5);
  // sekme değişince seçim ve pencere kapanır
  q('#takvimSayfa .tkc[data-tko="short-02"]').click(); await bekle(5);
  q('.sek button[data-ekran="marka"]').click(); await bekle(30);
  o.sekmeDegisti = 'popKapali:' + q('#tkpop').classList.contains('gizli') + ' marka:' + gorunur('#ek-marka');
  // yeni taslak video tepside
  q('.sek button[data-ekran="inceleme"]').click(); await bekle(30);
  q('#yeniBtn').click(); await bekle(5); q('#fAd').value = 'Takvim deneme'; q('#hamForm').dispatchEvent(new w.Event('submit', { cancelable: true, bubbles: true })); await bekle(10);
  q('.sek button[data-ekran="takvim"]').click(); await bekle(30);
  o.taslak = qa('#takvimSayfa .tgrup .tva').map(x => x.textContent).join(',');
  o.hatalar = errors; console.log(JSON.stringify(o, null, 1)); w.close();
})();
