const { JSDOM } = require('jsdom');
const fs = require('fs');
const html = fs.readFileSync(process.argv[2] || '/home/claude/contentos/prototip/index.html', 'utf8');
const errors = [];
const dom = new JSDOM(html, {
  runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://ornek.test/',
  beforeParse(w) {
    w.HTMLMediaElement.prototype.load = function () {};
    w.HTMLMediaElement.prototype.play = function () { Object.defineProperty(this, 'paused', { value: false, configurable: true }); this.dispatchEvent(new w.Event('play')); return Promise.resolve(); };
    w.HTMLMediaElement.prototype.pause = function () { Object.defineProperty(this, 'paused', { value: true, configurable: true }); this.dispatchEvent(new w.Event('pause')); };
    w.HTMLCanvasElement.prototype.getContext = function () { return new Proxy({}, { get: () => () => {}, set: () => true }); };
    w.Element.prototype.scrollIntoView = function () {};
    w.ResizeObserver = class { observe() {} };
    w.addEventListener('error', e => errors.push(String(e.error && e.error.stack || e.message)));
  },
});
const w = dom.window, d = w.document, q = s => d.querySelector(s), qa = s => Array.from(d.querySelectorAll(s));
const gorunur = s => !q(s).classList.contains('gizli');
const bekle = ms => new Promise(r => setTimeout(r, ms));
const tus = k => d.body.dispatchEvent(new w.KeyboardEvent('keydown', { key: k, bubbles: true }));
const P = () => w.__pano;
(async () => {
  await bekle(300);
  const o = {};
  // liste
  o.liste = qa('#liste > *').map(x => x.classList.contains('lg') ? '[' + x.textContent + ']' : x.id === 'yeniBtn' ? '+' : x.querySelector('b').textContent + ' / ' + x.querySelector('b + span').textContent).join(' | ');
  o.kutuIlk = 'say:"' + q('#kutuSay').textContent + '" gizli:' + q('#kutuSay').classList.contains('gizli');
  // KE akış ve bilgi
  o.keAkis = qa('#akisL button').map(b => b.textContent + (b.classList.contains('n') ? '*' : b.classList.contains('g') ? '+' : '')).join(',');
  P().git('kendini-egit', 'ham'); await bekle(10);
  o.keHam = gorunur('#gBilgi') + ' ' + q('#gBilgi h2').textContent + ' / ' + q('#gBilgi .bdur').textContent + ' / yol:' + qa('#gBilgi .yol li').length + ' / sağ:' + q('#surum').textContent + ' / notTc gizli:' + q('#notTc').classList.contains('gizli') + ' genel:' + q('#notGenel').getAttribute('aria-pressed');
  q('#akisL [data-gor="kareler"]').click(); await bekle(10);
  o.keKareler = q('#gBilgi h2').textContent + ' / ' + q('#gBilgi .bdur').textContent + ' / kilit:' + (q('#gBilgi dl').textContent.includes('Kilit'));
  // Short 02 tarz
  P().git('short-02'); await bekle(10);
  o.s02 = P().durum().tip + ' kart:' + qa('#gTarz .tz').length + ' önerim:' + qa('#gTarz .tz').findIndex(t => t.querySelector('.chip')) + ' akış:' + qa('#akisL button').map(b => b.textContent + (b.classList.contains('n') ? '*' : b.classList.contains('g') ? '+' : '')).join(',') + ' onay:' + q('#onay').textContent + ' sağ:' + q('#sTarz').textContent.trim().slice(0, 60);
  q('#gTarz [data-tarz="t1"]').click(); await bekle(10);
  o.s02sec = JSON.stringify(P().veri.tarz) + ' on:' + qa('#gTarz .tz.on b').map(b => b.textContent).join();
  q('#onay').click(); await bekle(10);
  const on = P().veri.onaylar.find(x => x.id === 'short-02__tarz__oneri1');
  o.s02onay = (on ? on.secim : 'yok') + ' düğme kilit:' + q('#gTarz [data-tarz="t2"]').disabled + ' ajan:' + q('.vid[data-id="ajan"] b + span').textContent + ' akış:' + qa('#akisL button').map(b => b.textContent + (b.classList.contains('n') ? '*' : b.classList.contains('g') ? '+' : '')).join(',');
  q('#gTarz [data-tarzonay="t2"]').click(); await bekle(10);
  o.t2onay = !!P().veri.onaylar.find(x => x.id === 'tarz2__onizleme__5kas') + ' ' + q('#gTarz [data-tarzonay="t2"]').textContent;
  q('#gTarz .tzv button').click(); await bekle(10);
  o.tarzVideo = q('#gTarz .tzv').classList.contains('cal') + ' muted:' + q('#gTarz .tzv video').muted;
  // Short 01
  P().git('short-01'); await bekle(10);
  o.s01 = P().durum().gor + ' ' + P().durum().tip + ' src:' + q('#v').getAttribute('src') + ' onayGizli:' + q('#onay').classList.contains('gizli') + ' ana:' + P().durum().ana;
  q('#akisL [data-gor="tarz"]').click(); await bekle(10);
  o.s01tarz = qa('#gTarz [data-tarz]').map(b => b.textContent + (b.disabled ? '(kilit)' : '')).join(',') + ' | ' + q('#sTarz').textContent.trim();
  // yeni video
  q('#yeniBtn').click(); await bekle(10);
  o.yeniForm = gorunur('#gHam') + ' form:' + !!q('#hamForm') + ' notKutuGizli:' + q('#notKutu').classList.contains('gizli') + ' akış:' + qa('#akisL button').map(b => b.textContent + (b.classList.contains('n') ? '*' : '')).join(',') + ' yeniBtn:' + q('#yeniBtn').getAttribute('aria-current');
  q('#hamForm').dispatchEvent(new w.Event('submit', { cancelable: true, bubbles: true })); await bekle(10);
  o.bosGonder = q('#fUyari').textContent + ' yeni:' + P().veri.yeni.length;
  q('#fAd').value = 'Claude ile İçerik Ajansı';
  q('#hamForm [data-alan="mikrofon"][data-deger="var"]').click();
  q('#hamForm [data-alan="scriptTur"][data-deger="yapistir"]').click(); await bekle(5);
  q('#fScript').value = 'Bir iki üç dört beş'; q('#fScript').dispatchEvent(new w.Event('input', { bubbles: true }));
  q('#hamForm [data-alan="renk"][data-deger="yapildi"]').click(); await bekle(5);
  q('#fRenkNot').value = 'Berk, DaVinci'; q('#fRenkNot').dispatchEvent(new w.Event('input', { bubbles: true }));
  q('#fHedef').value = '20 dk';
  q('#hamForm').dispatchEvent(new w.Event('submit', { cancelable: true, bubbles: true })); await bekle(10);
  const y = P().veri.yeni[0];
  o.yeniDoc = JSON.stringify(y);
  o.yeniPipe = P().durum().gor;
  P().git(y.id, 'ham'); await bekle(10);
  o.yeniSonra = P().durum().video + ' ' + P().durum().tip + ' liste:' + (q('.vid[data-id="' + (y && y.id) + '"]') ? q('.vid[data-id="' + y.id + '"] b + span').textContent : 'yok') + ' özet:' + qa('#gHam .kim.genis dd').map(x => x.textContent).join(' | ') + ' notKutu:' + !q('#notKutu').classList.contains('gizli');
  q('#gHam [data-ham="duzenle"]').click(); await bekle(10);
  o.duzenle = !!q('#hamForm') + ' ad:' + q('#fAd').value + ' script:' + (q('#fScript') && q('#fScript').value) + ' renk:' + q('#hamForm [data-alan="renk"][aria-pressed="true"]').textContent;
  q('#gHam [data-ham="vazgec"]').click(); await bekle(10);
  o.vazgec = !q('#hamForm') + ' ' + q('#gHam .bdur').textContent;
  // genel not (Ajan video)
  P().git('ajan', 'video'); await bekle(10);
  q('#notGenel').click(); q('#notMetin').value = 'Müziği baştan değiştir'; q('#gonder').click(); await bekle(10);
  const gn = P().veri.notlar.find(n => n.metin === 'Müziği baştan değiştir');
  o.genelNot = JSON.stringify(gn) + ' satır:' + qa('#notlar li').map(li => li.textContent.trim()).join(' | ');
  q('#notTc').click(); q('#notMetin').value = 'Bu anda zoom olmasın'; q('#gonder').click(); await bekle(10);
  const an = P().veri.notlar.find(n => n.metin === 'Bu anda zoom olmasın');
  o.anNot = 'genel:' + !!an.genel + ' t:' + an.t;
  // kutu
  P().kontrol({ son: '2000-01-01T00:00:00Z', ozet: 'Deneme özeti.' }); await bekle(5);
  o.kutuSay = q('#kutuSay').textContent + ' dolu:' + q('#kutuBtn').classList.contains('dolu');
  P().veri.notlar.push({ id: 'soru1', video: 'kendini-egit', durak: 'onizleme', surum: 'v1', t: 50, metin: 'Burada saat olsun', durum: 'soru', cevap: 'Saat mekanizması klibini mi, Berk mi?', zaman: '1999-01-01T00:00:00Z' });
  P().yenile('notlar'); await bekle(5);
  o.soru = q('#kutuSoru').textContent + ' gizli:' + q('#kutuSoru').classList.contains('gizli');
  q('#kutuBtn').click(); await bekle(5);
  o.kpop = gorunur('#kpop') + ' | ' + qa('#kpop h3').map(x => x.textContent).join(',') + ' | ' + qa('#kpop .kgrup').map(x => x.textContent).join(' ; ') + ' | ' + q('#kpop .son').textContent;
  q('#kpop form.yanit input').value = 'Klibi kullan';
  q('#kpop form.yanit').dispatchEvent(new w.Event('submit', { cancelable: true, bubbles: true })); await bekle(10);
  const s1 = P().veri.notlar.find(n => n.id === 'soru1');
  o.yanit = s1.yanit + ' ' + !!s1.yanitZaman + ' soru:' + q('#kutuSoru').classList.contains('gizli') + ' kpop:' + qa('#kpop .kgrup').map(x => x.textContent).join(' ; ');
  q('#kpop .kgrup[data-kutugit="short-02"]').click(); await bekle(10);
  o.kutuGit = P().durum().video + ' ' + P().durum().gor + ' kpopGizli:' + q('#kpop').classList.contains('gizli');
  P().kontrol({ son: '2999-01-01T00:00:00Z' }); await bekle(5);
  o.kutuSifir = q('#kutuSay').textContent + ' dolu:' + q('#kutuBtn').classList.contains('dolu');
  // KE notlarda soru cevabı
  P().git('kendini-egit', 'onizleme'); await bekle(10);
  o.notSoru = qa('#notlar li').map(li => li.textContent.trim()).filter(t => t.includes('Sordum')).join(' | ');
  // hızlı seçim
  P().git('ajan', 'ses'); await bekle(10);
  q('#sFiltre [data-hs="basla"]').click(); await bekle(20);
  o.hs1 = gorunur('#sHizli') + ' ' + !gorunur('#sGruplar') + ' ' + P().hizli().k + ' / ' + q('#sHizli h3').textContent + ' / ' + q('#sHizli .hsust span').textContent + ' seçenek:' + qa('#sHizli .hsop').length + ' çalan:' + qa('#sHizli .hsop.calan').length;
  tus('2'); await bekle(20);
  const sd = P().veri.ses.find(x => x.id === 'ajan__gecis');
  o.hs2 = (sd && sd.secim) + ' sonraki:' + P().hizli().k + ' sayaç:' + q('#sSay').textContent;
  tus('g'); await bekle(20);
  o.hs3 = 'geçti:' + P().hizli().k + ' / ' + q('#sHizli h3').textContent;
  tus('1'); await bekle(20);
  o.hs4 = (P().veri.ses.find(x => x.id === 'ajan__haber_tik') || {}).secim + ' sonraki:' + P().hizli().k + ' editör:' + qa('#sHizli .snot2').length;
  tus('Escape'); await bekle(10);
  o.hs5 = (P().hizli() === null) + ' ' + gorunur('#sGruplar') + ' filtre:' + qa('#sFiltre button').length;
  // yeni taslağı sil
  const yid = P().veri.yeni[0].id;
  P().git(yid, 'ham'); await bekle(10);
  q('#gHam [data-ham="sil"]').click(); await bekle(5);
  o.sil1 = q('#gHam [data-ham="sil"]').textContent;
  q('#gHam [data-ham="sil"]').click(); await bekle(10);
  o.sil2 = P().veri.yeni.length + ' şimdi:' + P().durum().video;
  o.hatalar = errors;
  console.log(JSON.stringify(o, null, 1));
  w.close();
})();
