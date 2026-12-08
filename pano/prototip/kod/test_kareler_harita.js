// Kareler (galeri, düzenleyici, kayıt) ve Harita (script, öğe, not, süzme)
const { JSDOM } = require('jsdom'); const fs = require('fs');
const html = fs.readFileSync(process.argv[2] || 'index.html', 'utf8');
const errors = [];
const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://ornek.test/',
  beforeParse(w) { w.HTMLMediaElement.prototype.load = function () {}; w.HTMLMediaElement.prototype.play = function () { Object.defineProperty(this, 'paused', { value: false, configurable: true }); return Promise.resolve(); }; w.HTMLMediaElement.prototype.pause = function () { Object.defineProperty(this, 'paused', { value: true, configurable: true }); this.dispatchEvent(new w.Event('pause')); };
    w.HTMLCanvasElement.prototype.getContext = function () { return new Proxy({}, { get: () => () => {}, set: () => true }); }; w.Element.prototype.scrollIntoView = function () {}; w.ResizeObserver = class { observe() {} };
    w.addEventListener('error', e => errors.push(String(e.error && e.error.stack || e.message))); } });
const w = dom.window, d = w.document, q = s => d.querySelector(s), qa = s => Array.from(d.querySelectorAll(s));
const bekle = ms => new Promise(r => setTimeout(r, ms)); const P = () => w.__pano;
const yaz = (el, v) => { el.value = v; el.dispatchEvent(new w.Event('input', { bubbles: true })); };
(async () => {
  await bekle(300); const o = {};
  P().kontrol({ son: '2026-11-22T16:40:00Z', ozet: 'deneme' });
  // pipeline rayından Kareler
  o.ray = qa('#gPipe .ray li').map(li => li.className[0] + ':' + li.querySelector('span').textContent).join(' ');
  q('#gPipe .ray [data-gor="kareler"]').click(); await bekle(10);
  o.galeri = JSON.stringify(P().durum()) + ' kart:' + qa('#gKare .kkart').length + ' canlı:' + qa('#gKare .kcanli').length + ' kirinti:' + q('#kirinti').textContent + ' notKutu:' + !q('#notKutu').classList.contains('gizli');
  o.kartlar = qa('#gKare .kkart b').map(b => b.textContent).join(', ');
  // canlı düzenleyici
  q('#gKare [data-kare="c2a"]').click(); await bekle(10);
  o.ed = JSON.stringify({ id: P().kare().id, t: P().kare().t, klip: P().kare().klip }) + ' kirinti:' + q('#kirinti').textContent + ' iframe:' + q('#kifr').getAttribute('src') + ' notKutuGizli:' + q('#notKutu').classList.contains('gizli');
  o.sag = 'yazı:' + qa('#sKare [data-kyazi]').length + ' zaman:' + qa('#sKare [data-kzl]').length + ' süre:' + q('#kSure').value + ' durum:' + q('#kDurum').textContent + ' kaydetKapalı:' + q('#kKaydet').disabled;
  o.zaman = 'kelime:' + qa('#kzt .kk').length + ' çizgi:' + qa('#kzt .km').map(m => m.dataset.olay).join(',');
  yaz(q('#sKare [data-kyazi="1"]'), 'TASARIM VE MARKA'); await bekle(5);
  q('#sKare [data-kzl="business"] [data-kadim="0.1"]').click(); await bekle(5);
  yaz(q('#kSure'), '13.5'); await bekle(5);
  yaz(q('#kNot'), 'Business biraz geç gelsin'); await bekle(5);
  o.fark = JSON.stringify(P().kare().fark) + ' durum:' + q('#kDurum').textContent + ' kaydetKapalı:' + q('#kKaydet').disabled + ' çizgiKırmızı:' + qa('#kzt .km.degisti').map(m => m.dataset.olay).join(',');
  q('#kKaydet').click(); await bekle(10);
  const doc = P().veri.sahne.find(x => x.id === 'kendini-egit__c2a');
  o.kayit = JSON.stringify({ video: doc.video, sahne: doc.sahne, specDosya: doc.specDosya, degisiklik: doc.degisiklik, not: doc.not }) + ' durum:' + q('#kDurum').textContent;
  // oynat ve dur (performans saati)
  q('#koynat').click(); await bekle(250); q('#koynat').click(); await bekle(10);
  o.oynat = 't>0:' + (P().kare().t > 0.1) + ' ikon:' + q('#koynat').getAttribute('aria-label');
  // videodaki hali
  q('#gKare [data-kmod="klip"]').click(); await bekle(10);
  o.klip = 'klip:' + P().kare().klip + ' video:' + !q('#kvid').classList.contains('gizli') + ' iframeGizli:' + q('#kifr').classList.contains('gizli') + ' çizgiKilitli:' + qa('#kzt .km.kilitli').length;
  // Claude'a gidecek
  o.kutu = q('#kutuSay').textContent; q('#kutuBtn').click(); await bekle(5);
  o.kpop = qa('#kpop .kgrup').map(x => x.textContent).join(' ; '); q('#kutuBtn').click(); await bekle(5);
  // galeriye dön
  q('#kirinti [data-karegeri]').click(); await bekle(10);
  o.geri = 'galeri:' + qa('#gKare .kkart').length + ' rozet:' + qa('#gKare .kdu').map(x => x.closest('.kkart').querySelector('b').textContent + '=' + x.textContent).join(',');
  // kitle çizilen: siyah ekran
  q('#gKare [data-kare="siyah1a"]').click(); await bekle(10);
  o.siyah = 'klip:' + P().kare().klip + ' satır:' + qa('#sKare [data-ksatir]').map(i => i.value).join(' / ') + ' poster:' + q('#kvid').getAttribute('poster') + ' t:' + P().kare().t;
  yaz(q('#sKare [data-ksatir="1"]'), 'BİLGİYE ERİŞMEK DEĞİL.'); await bekle(5);
  o.siyahFark = JSON.stringify(P().kare().fark);
  q('#kKaydet').click(); await bekle(5);
  // dâhiler: zaman isteği
  q('#kirinti [data-karegeri]').click(); await bekle(5); q('#gKare [data-kare="s_dahiler_a"]').click(); await bekle(10);
  o.dahiler = 'yazı:' + qa('#sKare [data-kyazi]').length + ' zaman:' + qa('#sKare [data-kzl]').map(x => x.dataset.kzl).join(',') + ' süre:' + !!q('#kSure');
  // Escape galeriye döner
  d.body.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); await bekle(5);
  o.esc = 'galeri:' + qa('#gKare .kkart').length;
  // Harita
  q('#akisL [data-gor="harita"]').click(); await bekle(10);
  o.harita = JSON.stringify(P().durum()) + ' işaret:' + qa('#hMetin .ho').length + ' bölüm:' + qa('#hMetin h3').map(x => x.textContent).join('/') + ' tür:' + qa('#gHarita .htur').length + ' sağ:' + qa('#sHarita .turliste > li').length;
  q('#hMetin [data-hoge="sahne03_dugmeler_a"]').click(); await bekle(10);
  o.oge = q('#sHarita .hkart h3').textContent + ' | ' + q('#sHarita .hzm').textContent + ' | kare:' + !!q('#sHarita [data-hkare]') + ' | video:' + q('#sHarita .hvid').getAttribute('src') + ' | not:' + q('#notGenel').textContent + ' / ' + q('#notMetin').placeholder;
  q('#notMetin').value = 'Dişliler daha yavaş'; q('#gonder').click(); await bekle(10);
  const n = P().veri.notlar.find(x => x.metin === 'Dişliler daha yavaş');
  o.ogeNot = JSON.stringify({ oge: n.oge, t: n.t, genel: n.genel, durak: n.durak }) + ' liste:' + qa('#notlar li .git').map(x => x.textContent).join(' | ');
  q('#sHarita [data-hgeri]').click(); await bekle(5);
  o.geriTur = 'liste:' + qa('#sHarita .turliste > li').length + ' secili:' + P().harita().secili + ' not:' + q('#notGenel').textContent;
  q('#gHarita [data-htur="alt"]').click(); await bekle(5);
  o.suz = 'tur:' + P().harita().tur + ' on:' + qa('#hMetin .ho.on').map(x => x.dataset.hoge).join(',') + ' sağOn:' + qa('#sHarita .turliste > li.on .tad').map(x => x.textContent).join();
  q('#sHarita [data-hoge="alt2"]').click(); await bekle(5);
  o.sagdanOge = P().harita().secili + ' ' + q('#sHarita .hkart h3').textContent;
  q('#sHarita [data-hkare]').click(); await bekle(10);
  o.karedeAc = JSON.stringify(P().durum()) + ' ' + P().kare().id;
  // Ajan: kareler ve harita durakları bilgi ekranı
  q('.vid[data-id="ajan"]').click(); await bekle(5); q('#gPipe .ray [data-gor="kareler"]').click(); await bekle(5);
  o.ajan = JSON.stringify(P().durum());
  o.hatalar = errors; console.log(JSON.stringify(o, null, 1)); w.close();
})();
