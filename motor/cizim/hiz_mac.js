// Ajan 4K hız denemesi (Mac'in kendisinde): anim01 sahnesinin (s_ordu) 40 karesini 1080p ve 4K çizer.
// Bulutta aynı deneme: 1080p 1,67 kare/sn, 4K 1,12 kare/sn (2 çekirdek). Kullanım: node hiz_mac.js CHROME_YOLU
const { chromium } = require('playwright-core');
const fs = require('fs'); const os = require('os'); const path = require('path');
const { spawn, execSync } = require('child_process');

(async () => {
  const chrome = process.argv[2];
  const j = JSON.parse(fs.readFileSync('is.json'))[0];
  let ffmpeg = null;
  try { ffmpeg = execSync('command -v ffmpeg', { shell: '/bin/bash' }).toString().trim() || null; } catch (e) { ffmpeg = null; }
  const sonuc = { tarih: new Date().toISOString(), makine: os.cpus()[0].model, cekirdek: os.cpus().length,
    bellek_gb: Math.round(os.totalmem() / 1e9), ffmpeg: ffmpeg, olcumler: [] };
  console.log(`Mac: ${sonuc.makine}, ${sonuc.cekirdek} çekirdek, ffmpeg: ${ffmpeg ? 'var' : 'yok'}`);
  const BAS = 110, N = 40;
  const denemeler = [
    { ad: '1080p', olcek: 1, gpu: true },
    { ad: '4K', olcek: 2, gpu: true },
    { ad: '4K_gpu_kapali', olcek: 2, gpu: false },
  ];
  for (const d of denemeler) {
    const b = await chromium.launch({ executablePath: chrome,
      args: ['--force-color-profile=srgb', ...(d.gpu ? [] : ['--disable-gpu'])] });
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: d.olcek });
    p.on('pageerror', e => console.log('HATA', e.message));
    await p.goto('file://' + path.resolve('graf', 's_ordu_mac.html'));
    await p.evaluate(() => document.fonts.ready);
    await p.evaluate(s => window.kur(s), j.spec);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
    const w = 1920 * d.olcek, h = 1080 * d.olcek;
    let ff = null;
    if (ffmpeg) {
      ff = spawn(ffmpeg, ['-v', 'error', '-y', '-f', 'lavfi', '-i', `color=c=0x08090a:s=${w}x${h}:r=25`,
        '-f', 'image2pipe', '-framerate', '25', '-c:v', 'png', '-i', '-',
        '-filter_complex', '[0:v]format=gbrp[b];[1:v]format=gbrap[f];[b][f]overlay=shortest=1:format=gbrp,format=yuv420p[o]',
        '-map', '[o]', '-frames:v', String(N), '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-g', '50',
        '-f', 'matroska', `deneme_${d.ad}.mkv`], { stdio: ['pipe', 'inherit', 'inherit'] });
    }
    const yaz = buf => new Promise(r => { if (!ff) return r(); if (!ff.stdin.write(buf)) ff.stdin.once('drain', r); else r(); });
    const t0 = Date.now(); let tciz = 0, tekran = 0;
    for (let i = 0; i < N; i++) {
      const a = Date.now(); await p.evaluate(t => window.ciz(t), (BAS + i) / 25); tciz += Date.now() - a;
      const c = Date.now(); const buf = await p.screenshot({ type: 'png', omitBackground: true }); tekran += Date.now() - c;
      if (i === N / 2) fs.writeFileSync(`kare_${d.ad}.png`, buf);
      await yaz(buf);
    }
    if (ff) { ff.stdin.end(); await new Promise(r => ff.on('close', r)); }
    const sure = (Date.now() - t0) / 1000;
    const o = { ad: d.ad, kare: N, sure_sn: +sure.toFixed(1), kare_sn: +(N / sure).toFixed(2),
      ciz_sn: +(tciz / 1000).toFixed(1), ekran_goruntusu_sn: +(tekran / 1000).toFixed(1), kodlama: !!ff };
    sonuc.olcumler.push(o);
    console.log(`${d.ad}: saniyede ${o.kare_sn} kare (${o.sure_sn} sn)`);
    await b.close();
  }
  fs.writeFileSync('hiz_sonuc.json', JSON.stringify(sonuc, null, 1));
})().catch(e => { console.log('HATA', e.message); fs.writeFileSync('hiz_sonuc.json', JSON.stringify({ hata: e.message })); });
