// Ajan 4K hız denemesi 2 (Mac'in kendisinde). İlk denemede 4K turu takıldı; bu sürüm her turu ayrı korur:
// önce 40 kareyi PNG olarak çizer (çizim hızı), sonra ayrıca kodlar (kodlama süresi). Her satır dosyaya hemen yazılır.
// Kullanım: node hiz_mac2.js CHROME_YOLU
const { chromium } = require('playwright-core');
const fs = require('fs'); const os = require('os'); const path = require('path');
const { spawnSync } = require('child_process');

const log = s => { console.log(s); fs.appendFileSync('hiz2_cikti.txt', s + '\n'); };
const sinirli = (p, ms, ad) => Promise.race([p, new Promise((_, r) => setTimeout(() => r(new Error(ad + ' zaman aşımı')), ms))]);

(async () => {
  const chrome = process.argv[2];
  const j = JSON.parse(fs.readFileSync('is.json'))[0];
  const sonuc = { tarih: new Date().toISOString(), makine: os.cpus()[0].model, cekirdek: os.cpus().length,
    bellek_gb: Math.round(os.totalmem() / 1e9), olcumler: [] };
  fs.writeFileSync('hiz2_sonuc.json', JSON.stringify(sonuc, null, 1));
  log(`Mac: ${sonuc.makine}, ${sonuc.cekirdek} çekirdek, ${sonuc.bellek_gb} GB bellek`);
  const N = 40, BAS = 110;
  const turlar = [
    { ad: '4K', olcek: 2, gpu: true },
    { ad: '4K_gpu_kapali', olcek: 2, gpu: false },
    { ad: '1080p', olcek: 1, gpu: true },
  ];
  for (const d of turlar) {
    const o = { ad: d.ad }; let b = null;
    const dir = `kareler_${d.ad}`; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir);
    try {
      await sinirli((async () => {
        b = await chromium.launch({ executablePath: chrome, timeout: 60000,
          args: ['--force-color-profile=srgb', ...(d.gpu ? [] : ['--disable-gpu'])] });
        const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: d.olcek });
        await p.goto('file://' + path.resolve('graf', 's_ordu_mac.html'));
        await p.evaluate(() => document.fonts.ready);
        await p.evaluate(s => window.kur(s), j.spec);
        await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
        const t0 = Date.now();
        for (let i = 0; i < N; i++) {
          await p.evaluate(t => window.ciz(t), (BAS + i) / 25);
          const buf = await p.screenshot({ type: 'png', omitBackground: true, timeout: 60000 });
          fs.writeFileSync(path.join(dir, `k${String(i).padStart(3, '0')}.png`), buf);
        }
        o.cizim_sn = +((Date.now() - t0) / 1000).toFixed(1);
        o.cizim_kare_sn = +(N / o.cizim_sn).toFixed(2);
      })(), 240000, 'çizim');
    } catch (e) {
      o.hata = String(e.message).split('\n')[0];
    }
    try { if (b) await sinirli(b.close(), 20000, 'kapatma'); } catch (e) { /* tarayıcı zaten kapanmış */ }
    if (!o.hata) {
      const w = 1920 * d.olcek, h = 1080 * d.olcek; const t1 = Date.now();
      const r = spawnSync('ffmpeg', ['-v', 'error', '-y', '-f', 'lavfi', '-i', `color=c=0x08090a:s=${w}x${h}:r=25`,
        '-framerate', '25', '-i', path.join(dir, 'k%03d.png'),
        '-filter_complex', '[0:v][1:v]overlay=shortest=1,format=yuv420p[o]', '-map', '[o]', '-frames:v', String(N),
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', `deneme2_${d.ad}.mkv`], { encoding: 'utf8', timeout: 300000 });
      o.kodlama_sn = +((Date.now() - t1) / 1000).toFixed(1);
      if (r.status !== 0) o.kodlama_hata = String(r.stderr || r.error || 'bilinmiyor').slice(0, 300);
      o.toplam_kare_sn = +(N / (o.cizim_sn + o.kodlama_sn)).toFixed(2);
      log(`${d.ad}: çizim saniyede ${o.cizim_kare_sn} kare, kodlama ${o.kodlama_sn} sn, toplam saniyede ${o.toplam_kare_sn} kare` +
        (o.kodlama_hata ? ' (kodlama hatası)' : ''));
    } else {
      log(`${d.ad}: HATA ${o.hata}`);
    }
    sonuc.olcumler.push(o);
    fs.writeFileSync('hiz2_sonuc.json', JSON.stringify(sonuc, null, 1));
  }
  log('BİTTİ');
  process.exit(0);
})().catch(e => { log('HATA ' + e.message); process.exit(1); });
