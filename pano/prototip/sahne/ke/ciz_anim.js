// node ciz_anim.js sayfa.html spec.json cikti.mp4 zemin.mkv   (pano kopyası, 22 Kas: spec.metin → window.METIN, metin.js ile yazı değişikliği)
// node ciz_anim.js sayfa.html spec.json cikti.mp4 zemin.mkv   → sahneyi kare kare çizer, zemin döngüsünün üstüne bindirip MP4 yazar
// KARELER=1.0,2.5 verilirse yalnız o anların PNG'sini yazar (zemin0.png üstünde): cikti_1.00.png
const {chromium}=require('/opt/npm-tools/node_modules/playwright'); const fs=require('fs'), {spawn}=require('child_process');
(async()=>{ const [sayfa,specY,cikti,zemin]=process.argv.slice(2); const spec=JSON.parse(fs.readFileSync(specY)); const N=Math.round(spec.sure*25);
  // KESIT=7.0,10.48 verilirse yalnız o aralık çizilir (seçenek klipleri için)
  const ks=process.env.KESIT?process.env.KESIT.split(',').map(Number):null, F0=ks?Math.round(ks[0]*25):0, F1=ks?Math.min(N,Math.round(ks[1]*25)):N;
  const b=await chromium.launch({args:['--disable-gpu','--force-color-profile=srgb','--allow-file-access-from-files']});
  const p=await b.newPage({viewport:{width:1920,height:1080}}); p.on('pageerror',e=>console.log('HATA',e.message)); p.on('console',m=>{ if(m.type()==='error') console.log('konsol',m.text()); });
  await p.goto('file://'+process.cwd()+'/'+sayfa); await p.evaluate(()=>document.fonts.ready); await p.evaluate(()=>fontHazir()); await p.evaluate(async s=>{ window.METIN=s.metin||{}; if(window.yaziAyar) await window.yaziAyar(s.yazi); window.kur(s); },spec);
  // KAMERA=dosya.json: her karenin kamerasını ({x,y,s}) yazar ve çıkar (kart katmanı aynı kamerayla yerleştirilir)
  if(process.env.KAMERA){ const K=[]; for(let f=0;f<N;f++) K.push(await p.evaluate(t=>window.kamera?window.kamera(t):{x:960,y:540,s:1},f/25)); fs.writeFileSync(process.env.KAMERA,JSON.stringify(K)); await b.close(); console.log('kamera',N,'kare →',process.env.KAMERA); return; }
  // SEFFAF=1: duran kareler zeminsiz, şeffaf yazılır (başka bir karenin üstüne bindirmek için)
  if(process.env.KARELER){ const sef=!!process.env.SEFFAF; if(!sef) await p.evaluate(()=>{document.body.style.background='url(zemin0.png)';});
    for(const t of process.env.KARELER.split(',').map(Number)){ await p.evaluate(t=>window.ciz(t),t); await p.screenshot({path:`${cikti}_${t.toFixed(2)}.png`,omitBackground:sef}); } await b.close(); return; }
  const ff=spawn('ffmpeg',['-v','error','-y','-stream_loop','-1','-i',zemin,'-f','image2pipe','-framerate','25','-c:v','png','-i','-','-filter_complex','[0:v][1:v]overlay=shortest=1:format=auto,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]','-map','[v]','-frames:v',String(F1-F0),'-c:v','libx264','-preset','medium','-crf','12','-r','25','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',cikti],{stdio:['pipe','inherit','inherit']});
  const t0=Date.now();
  for(let f=F0;f<F1;f++){ await p.evaluate(t=>window.ciz(t),f/25); const buf=await p.screenshot({omitBackground:true,type:'png'}); if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r)); if(f%50===0) console.log('kare',f,'/',N,((Date.now()-t0)/1000).toFixed(0)+' sn'); }
  ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.log('bitti',cikti,F1-F0,'kare',((Date.now()-t0)/1000).toFixed(0)+' sn'); })();
