'use strict';
// ContentOS çizim kuyruğu (Mac'in kendisinde): node kuyruk_mac.js KUYRUK CHROME [ISCI]
// İşleri Claude yazar: KUYRUK/is/*.json (ada göre sırayla; 'bekle' listesindeki dosyalar oluşunca). Yalnız dört tür iş yapılır:
//   html   : sahne sayfası kare kare çizilir (Chrome), ffmpeg ile kodlanır (zeminli, renkli ya da saydam)
//   ffmpeg : yerel ffmpeg, argüman listesiyle (kabuk yok)
//   python : ContentOS'un Python ortamıyla «Claude Video Edit» içindeki bir betik
//   bash   : «Claude Video Edit» içindeki bir kabuk betiği (kit kurulumu ve çizimi)
// Akış: is/ → calisiyor/ → bitti/ ya da hata/. Her işin çıktısı gunluk/<ad>.txt, genel durum durum.json, özet kuyruk.log.
// Kapanış: KUYRUK/KAPAT dosyası ya da 90 dakika boşta.
const { chromium } = require('playwright-core');
const fs = require('fs'), path = require('path'), os = require('os');
const { spawn } = require('child_process');

const KUYRUK = path.resolve(process.argv[2]);
const CHROME = process.argv[3];
let ISCI = Math.max(1, +(process.argv[4] || 3));
try {   // KUYRUK/ayar.json: {"isci": 2} başlatma dosyasındaki sayıyı geçersiz kılar
  const A = JSON.parse(fs.readFileSync(path.join(path.resolve(process.argv[2]), 'ayar.json'), 'utf8'));
  if (A.isci) ISCI = Math.max(1, +A.isci);
} catch (e) { /* ayar yok */ }
const EV = os.homedir();
const KOK_IZIN = path.join(EV, 'Claude Video Edit');
const HKPY = process.env.HKPY || path.join(EV, 'Library/Application Support/ContentOS/hk-venv/bin/python');
const BOSTA_DK = +(process.env.BOSTA_DK || 90);
// 27 Kasım: 3 işçide 16 GB'lık Mac'in belleği doldu, sistem kilitlendi. Tür başına sınır: aynı anda en çok 1 sahne çizimi.
const SINIR = { html: +(process.env.SINIR_HTML || 1), python: +(process.env.SINIR_PYTHON || 2), ffmpeg: +(process.env.SINIR_FFMPEG || 2), bash: 1 };
const k = n => path.join(KUYRUK, n);
for (const n of ['is', 'calisiyor', 'bitti', 'hata', 'gunluk']) fs.mkdirSync(k(n), { recursive: true });

const simdi = () => new Date().toTimeString().slice(0, 8);
const log = s => { const l = `${simdi()} ${s}`; console.log(l); fs.appendFileSync(k('kuyruk.log'), l + '\n'); };
const izinli = p => { const r = path.resolve(p); return r === KOK_IZIN || r.startsWith(KOK_IZIN + path.sep); };
const sinirli = (p, ms, ad) => Promise.race([p, new Promise((_, r) => setTimeout(() => r(new Error(ad + ' zaman aşımı')), ms))]);
const bekle = ms => new Promise(r => setTimeout(r, ms));

const durum = { basladi: new Date().toISOString(), isci_sayisi: ISCI, isci: [], biten: 0, hatali: 0 };
function durumYaz() {
  durum.zaman = new Date().toISOString();
  try {
    durum.bekleyen = fs.readdirSync(k('is')).filter(f => f.endsWith('.json')).length;
    fs.writeFileSync(k('durum.json.tmp'), JSON.stringify(durum, null, 1));
    fs.renameSync(k('durum.json.tmp'), k('durum.json'));
  } catch (e) { /* bir sonraki yazımda */ }
}

// önceki çalışmadan yarım kalan işler kuyruğa geri döner
for (const f of fs.readdirSync(k('calisiyor'))) {
  try { fs.renameSync(k('calisiyor/' + f), k('is/' + f)); } catch (e) { /* geç */ }
}

function hazir(f) {   // 'bekle' listesindeki dosyaların hepsi var ve türünün eşzamanlılık sınırı dolmamışsa iş başlayabilir
  try {
    const j = JSON.parse(fs.readFileSync(k('is/' + f), 'utf8'));
    if ((j.bekle || []).some(p => !fs.existsSync(p))) return false;
    const calisan = durum.isci.filter(x => x && x.is && x.tur === j.tur).length;
    return calisan < (SINIR[j.tur] || 1);
  } catch (e) { return false; }   // yarım yazılmış iş dosyası: sonraki turda
}
function al() {   // sıradaki hazır iş (ada göre); iki işçi aynı anda alırsa yalnız biri kazanır (Node tek iş parçacıklı: kontrol ve alma arasında başka işçi araya girmez)
  const L = fs.readdirSync(k('is')).filter(f => f.endsWith('.json')).sort();
  for (const f of L) {
    if (!hazir(f)) continue;
    try { fs.renameSync(k('is/' + f), k('calisiyor/' + f)); return f; } catch (e) { /* başkası aldı */ }
  }
  return null;
}

function calistir(prog, args, gunluk, ms) {   // kabuksuz süreç; çıktısı işin günlüğüne
  return new Promise((res, rej) => {
    const out = fs.openSync(gunluk, 'a');
    const p = spawn(prog, args, { stdio: ['ignore', out, out], env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
    const t = setTimeout(() => p.kill('SIGKILL'), ms || 6 * 3600e3);
    p.on('error', e => { clearTimeout(t); fs.closeSync(out); rej(e); });
    p.on('close', c => { clearTimeout(t); fs.closeSync(out); c === 0 ? res() : rej(new Error(`${path.basename(prog)} çıkış kodu ${c}`)); });
  });
}

class Cizer {
  constructor(no) { this.no = no; this.b = null; }
  async tarayici() {
    if (this.b && this.b.isConnected()) return this.b;
    this.b = await sinirli(chromium.launch({ executablePath: CHROME, timeout: 60000,
      args: ['--force-color-profile=srgb', '--hide-scrollbars'] }), 90000, 'tarayıcı açılışı');
    return this.b;
  }
  async kapat() { try { if (this.b) await sinirli(this.b.close(), 20000, 'tarayıcı kapanışı'); } catch (e) { /* zaten kapanmış */ } this.b = null; }

  async html(j, d, gunluk) {
    for (const p of [j.kok, j.cikti]) if (!izinli(p)) throw new Error('izin verilmeyen yol: ' + p);
    if (j.zemin && !izinli(j.zemin)) throw new Error('izin verilmeyen zemin: ' + j.zemin);
    const b = await this.tarayici();
    const olcek = j.olcek || 2, gor = j.gorunum || { width: 1920, height: 1080 };
    const ctx = await b.newContext({ viewport: gor, deviceScaleFactor: olcek });
    const p = await ctx.newPage();
    const hatalar = [];
    p.on('pageerror', e => hatalar.push(e.message));
    const gecici = j.cikti + '.yaziliyor.mkv';
    try {
      await sinirli(p.goto('file://' + path.join(j.kok, j.html)), 60000, 'sayfa açılışı');
      await p.evaluate(() => document.fonts.ready);
      await p.evaluate(s => window.kur(s), j.spec);
      await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
      if (hatalar.length) throw new Error('sayfa hatası: ' + hatalar[0]);
      const W = Math.round((j.klip ? j.klip.width : gor.width) * olcek), H = Math.round((j.klip ? j.klip.height : gor.height) * olcek);
      const renk = ['-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709'];
      const x264 = ['-c:v', 'libx264', '-preset', j.preset || 'medium', '-crf', String(j.crf || 17), '-g', '50', '-rc-lookahead', '20', '-threads', '4', ...renk];
      const birlestir = '[0:v]scale=in_color_matrix=bt709:in_range=tv,format=gbrp[b];[1:v]format=gbrap[f];' +
        '[b][f]overlay=shortest=1:format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]';
      const giris = ['-f', 'image2pipe', '-framerate', '25', '-c:v', 'png', '-i', '-'];
      let args;
      if (j.alfa) {   // saydam katman: PNG kareler kayıpsız, olduğu gibi
        args = ['-v', 'error', '-y', ...giris, '-c:v', 'copy', '-f', 'matroska', gecici];
      } else if (j.zemin) {   // ciz2.js'in yolu: zemin döngüsü + şeffaf içerik
        args = ['-v', 'error', '-y', '-stream_loop', '-1', '-ss', (((j.bas || 0) % 150) / 25).toFixed(4), '-i', j.zemin, ...giris, '-filter_complex', birlestir,
          '-map', '[o]', '-frames:v', String(j.kare), ...x264, '-f', 'matroska', gecici];
      } else {   // düz renk zemin
        args = ['-v', 'error', '-y', '-f', 'lavfi', '-i', `color=c=${j.renk || '0x08090a'}:s=${W}x${H}:r=25`, ...giris,
          '-filter_complex', birlestir, '-map', '[o]', '-frames:v', String(j.kare), ...x264, '-f', 'matroska', gecici];
      }
      const hataAkisi = fs.openSync(gunluk, 'a');
      const ff = spawn('ffmpeg', args, { stdio: ['pipe', 'ignore', hataAkisi] });
      let ffHata = null;
      ff.on('error', e => { ffHata = e; });
      ff.stdin.on('error', e => { ffHata = e; });
      const kapandi = new Promise(r => ff.on('close', c => { fs.closeSync(hataAkisi); r(c); }));
      const yaz = buf => new Promise((r, x) => {
        if (ffHata) return x(ffHata);
        if (ff.stdin.write(buf)) r(); else ff.stdin.once('drain', r);
      });
      const t0 = Date.now();
      for (let i = 0; i < j.kare; i++) {
        await sinirli(p.evaluate(t => window.ciz(t), (i + (j.bas || 0)) / 25), 60000, 'kare hesabı');
        const buf = await sinirli(p.screenshot(j.klip ? { type: 'png', omitBackground: true, clip: j.klip }
          : { type: 'png', omitBackground: true }), 120000, 'kare çekimi');
        await yaz(buf);
        d.kare = i + 1; d.kare_sn = +((i + 1) / Math.max(0.001, (Date.now() - t0) / 1000)).toFixed(2);
      }
      ff.stdin.end();
      const c = await sinirli(kapandi, 600000, 'kodlama');
      if (c !== 0 || ffHata) throw new Error('ffmpeg hata (çıkış ' + c + ')');
      fs.renameSync(gecici, j.cikti);
      if (hatalar.length) log(`uyarı ${j.id}: sayfa hatası: ${hatalar[0]}`);
    } finally {
      await ctx.close().catch(() => {});
      try { if (fs.existsSync(gecici)) fs.unlinkSync(gecici); } catch (e) { /* geç */ }
    }
  }
}

async function isci(no) {
  const c = new Cizer(no); const d = { no, is: null }; durum.isci[no] = d;
  let bos = Date.now();
  while (true) {
    if (fs.existsSync(k('KAPAT'))) break;
    const f = al();
    if (!f) {
      d.is = null;
      if (durum.isci.some(x => x && x.is) || fs.readdirSync(k('is')).some(x => x.endsWith('.json'))) bos = Date.now();
      if (Date.now() - bos > BOSTA_DK * 60e3) break;
      await bekle(3000); continue;
    }
    const ad = f.replace(/\.json$/, ''); const gunluk = k('gunluk/' + ad + '.txt');
    Object.assign(d, { is: ad, kare: 0, kare_sn: 0, basladi: simdi(), tur: null });
    const t0 = Date.now();
    try {
      const j = JSON.parse(fs.readFileSync(k('calisiyor/' + f), 'utf8'));
      d.toplam = j.kare || 0; d.tur = j.tur;
      if (j.cikti && !izinli(j.cikti)) throw new Error('izin verilmeyen çıktı: ' + j.cikti);
      if (j.cikti && fs.existsSync(j.cikti) && !j.ustune) log(`${ad}: çıktı zaten var, geçildi`);
      else if (j.tur === 'html') await c.html(j, d, gunluk);
      else if (j.tur === 'ffmpeg') await calistir('ffmpeg', j.args, gunluk, j.sure_sn ? j.sure_sn * 1000 : undefined);
      else if (j.tur === 'python') {
        if (!izinli(j.betik)) throw new Error('izin verilmeyen betik: ' + j.betik);
        await calistir(HKPY, [j.betik, ...(j.args || [])], gunluk, j.sure_sn ? j.sure_sn * 1000 : undefined);
      } else if (j.tur === 'bash') {
        if (!izinli(j.betik)) throw new Error('izin verilmeyen betik: ' + j.betik);
        await calistir('/bin/bash', [j.betik, ...(j.args || [])], gunluk, j.sure_sn ? j.sure_sn * 1000 : undefined);
      } else throw new Error('bilinmeyen iş türü: ' + j.tur);
      fs.renameSync(k('calisiyor/' + f), k('bitti/' + f)); durum.biten++;
      log(`bitti ${ad} (${((Date.now() - t0) / 1000).toFixed(0)} sn${d.kare_sn ? ', saniyede ' + d.kare_sn + ' kare' : ''})`);
    } catch (e) {
      fs.appendFileSync(gunluk, 'HATA ' + (e && e.stack || e) + '\n');
      try { fs.renameSync(k('calisiyor/' + f), k('hata/' + f)); } catch (x) { /* geç */ }
      durum.hatali++; log(`HATA ${ad}: ${String(e && e.message || e).split('\n')[0]}`);
      await c.kapat();
    }
    d.is = null; durumYaz();
  }
  await c.kapat();
}

(async () => {
  log(`kuyruk açıldı: ${ISCI} işçi, ${os.cpus().length} çekirdek`);
  const t = setInterval(durumYaz, 5000); durumYaz();
  await Promise.all([...Array(ISCI).keys()].map(isci));
  clearInterval(t); durum.kapandi = new Date().toISOString(); durumYaz();
  log(`kuyruk kapandı: ${durum.biten} iş bitti, ${durum.hatali} hata`);
  process.exit(0);
})().catch(e => { log('KUYRUK HATASI ' + (e && e.stack || e)); process.exit(1); });
