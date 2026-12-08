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
  o.sekmeler = qa('.sek button').map(b => b.textContent).join(',') + ' | bugunVar:' + !!q('#ek-bugun') + ' uretimVar:' + !!q('#ek-uretim');
  o.acilis = gorunur('#ek-inceleme') + ' ' + q('.vid[aria-current="true"] b').textContent + ' / ' + q('#durak').textContent;
  o.akisIlk = 'kırmızı: ' + qa('#akisL .n').map(x => x.textContent).join(',');
  // Kesim
  w.__pano.git('kendini-egit', 'kesim'); await bekle(20);
  o.kesim = gorunur('#gKesim') + ' ' + q('#kOzet b').textContent + ' | ' + q('#kAlt').textContent + ' | ' + qa('#kListe li').length;
  q('#kListe [data-kes="9"]').click(); await bekle(20);
  o.kes9 = q('#kOzet b').textContent + ' ' + q('#kes-9').classList.contains('kalsin');
  q('#kes-9').click(); await bekle(20);
  o.kes9geri = q('#kOzet b').textContent;
  q('#kListe [data-cal="1:dinle"]').click(); await bekle(20);
  o.calan = q('#kListe [data-cal="1:dinle"]').getAttribute('aria-pressed');
  q('#onay').click(); await bekle(20);
  o.kesimOnay = q('#onay').textContent + ' | kilit: ' + q('#kListe [data-kes="1"]').disabled + ' | kırmızı: ' + qa('#akisL .n').map(x => x.textContent).join(',');
  // Harita
  q('#akisL [data-gor="harita"]').click(); await bekle(20);
  o.harita = gorunur('#gOyn') + ' türler:' + qa('#sHarita .turliste > li').length + ' ilk:' + q('#sHarita .tdur').textContent + ' son:' + qa('#sHarita .tdur').pop().textContent;
  q('#sHarita .tad[data-tur="5"]').click(); await bekle(20);
  o.haritaTur = qa('#sHarita .turliste > li.on .tad').map(x => x.textContent).join();
  // Önizleme ve not durumu
  q('#akisL [data-gor="onizleme"]').click(); await bekle(20);
  q('#notMetin').value = 'deneme notu'; q('#gonder').click(); await bekle(20);
  w.__pano.veri.notlar.push({ id: 'x1', video: 'kendini-egit', durak: 'onizleme', surum: 'v0', t: 80, metin: 'Eski not', durum: 'yapildi', yeni: { surum: 'v1', t: 84 } });
  w.__pano.yenile('notlar');
  o.notlar = qa('#notlar li').map(li => li.textContent.trim());
  // Ajan ses
  q('.vid[data-id="ajan"]').click(); await bekle(20);
  o.genel = w.__pano.durum().tip;
  w.__pano.git('ajan', 'video'); await bekle(20);
  o.ajan = q('#durak').textContent + ' ' + q('#surum').textContent + ' | kırmızı: ' + qa('#akisL .n').map(x => x.textContent).join(',');
  q('#akisL [data-gor="ses"]').click(); await bekle(20);
  o.ses = gorunur('#gSes') + ' gruplar:' + qa('#sGruplar .sgrup').length;
  q('#sFiltre [data-filtre="siyah"]').click();
  o.sesSiyah = qa('#sGruplar .sgrup').length + ' editörNotu:' + qa('#sGruplar .snot2').length;
  q('#sFiltre [data-filtre="hepsi"]').click();
  q('#sGruplar .sgrup [data-secim="a0"]').click(); await bekle(20);
  o.sesSecim = q('#sSay').textContent;
  q('#sGruplar .cal[data-src]').click(); await bekle(20);
  o.sesCal = q('#sGruplar .cal[data-src]').getAttribute('aria-pressed');
  q('#sGruplar [data-notac]').click(); await bekle(10);
  o.notAlan = !!q('#sGruplar input.snot');
  // Marka
  q('.sek button[data-ekran="marka"]').click(); hc();
  o.marka = gorunur('#ek-marka') + ' ' + !gorunur('#ek-inceleme') + ' kart:' + qa('#izgara .kart').length;
  q('#refLink').value = 'https://www.youtube.com/watch?v=abc'; q('#refSn').value = '1:24'; q('#refNot').value = 'Geçiş';
  q('#refForm').dispatchEvent(new w.Event('submit', { cancelable: true })); await bekle(20);
  o.ref = qa('#refListe li').length + ' | href:' + (q('#refListe a') && q('#refListe a').href);
  w.__pano.veri.referanslar.push({ id: 'r2', link: 'https://x.com/a', not: 'Işık süpürmesi', durum: 'bakildi', analiz: 'Yavaş ışık süpürmesi.', tarih: '2026-11-23T00:00:00Z' });
  w.__pano.yenile('referanslar');
  q('#refListe [data-refkarar="ekle"]').click(); await bekle(20);
  o.refKarar = qa('#refListe .durum').map(x => x.textContent).join(',');
  q('.sek button[data-ekran="inceleme"]').click(); hc();
  o.geri = gorunur('#ek-inceleme');
  o.hatalar = errors;
  console.log(JSON.stringify(o, null, 1));
  w.close();
})();
