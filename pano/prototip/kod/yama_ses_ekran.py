"""Ses durağına ekran (25 Kas; Murathan: "buradaki ses kısmında her detay için seçenekler olsun. SS ya da video için ekran da olsun").
Her türün yanında o sesin videodaki anı: duran kare, kısa klip, sesin düştüğü yerler çizgide. Seçeneğe basınca görüntünün üstünde çalar:
"Videoda" videonun kendi sesi (müziksiz), aday konuşmanın üstünde aynı anlarda ve aynı yükseklikte (medya/ses_ekran/<tür>__a<i>.mp4).
Bütün ses tek ses öğesinden (#ekrSes) çalar, video hep sessiz: tarayıcı kendiliğinden oynatmayı engellemez, hızlı seçimde de çalışır.
Üstte "Görüntüyle / Yalnız ses" seçimi; editör paketinden gelen adaylar yine eski sayfada.
Veri: kod/veri_ses_ekran.py. Sıra: ... yama_pano.py, yama_kaydet.py, bu dosya, sonra kur.py."""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
s = open('sablon.html', encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

def bolge(bas, son, yeni):
    global s
    i = s.index(bas); assert s.count(bas) == 1, bas[:80]
    j = s.index(son, i)
    s = s[:i] + yeni + s[j:]

# ---------- CSS ----------
rep('</style>\n</head>', """/* ses ekranı (25 Kas) */
.sgovde{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:22px;align-items:start}
.sgovde.tek{grid-template-columns:minmax(0,1fr)}
.sops{min-width:0}
.sekr{margin:2px 0 0}
.sekv{position:relative;aspect-ratio:16/9;border-radius:8px;overflow:hidden;background:#000;box-shadow:inset 0 0 0 1px var(--c2)}
.sekv video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.sekb{position:absolute;inset:0;width:100%;border:0;padding:0;background:linear-gradient(to top,rgba(0,0,0,.55),rgba(0,0,0,0) 55%);color:#fff;display:flex;align-items:flex-end;justify-content:flex-start;cursor:pointer}
.sekb svg{width:30px;height:30px;margin:0 0 10px 10px;padding:9px;border-radius:50%;background:rgba(5,5,5,.62);box-shadow:inset 0 0 0 1px rgba(255,255,255,.3)}
.sekr.calan .sekb{background:none}
.sekr.calan .sekv{box-shadow:inset 0 0 0 1px var(--ink2)}
.sekcz{position:relative;height:3px;margin-top:9px;border-radius:2px;background:var(--c2)}
.sekcz em{position:absolute;left:0;top:0;bottom:0;width:0;border-radius:2px;background:var(--sis)}
.sekcz i{position:absolute;top:-3px;width:2px;height:9px;margin-left:-1px;border-radius:1px;background:var(--ink)}
.sekc{display:flex;justify-content:space-between;gap:10px;margin-top:7px;font-size:12px;color:var(--sol)}
.sekc b{font-weight:600;color:var(--ink);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.sekc span{flex:none;max-width:60%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.smod{display:inline-flex;gap:4px;margin-left:auto}
.smod + .hsb{margin-left:0}
.sipucu{margin:12px 0 0;font-size:12px;color:var(--sol)}
#sHizli .sekr{max-width:560px;margin:2px 0 16px}
@media (max-width:900px){.sgovde{grid-template-columns:1fr;gap:12px}.sgovde>.sekr{order:-1;max-width:520px}.smod{margin-left:0}}
</style>
</head>""")

# ---------- HTML: görüntünün sesi tek ses öğesinden ----------
rep('<audio id="ses" preload="none"></audio>', '<audio id="ses" preload="none"></audio>\n<audio id="ekrSes" preload="none"></audio>')

# ---------- JS ----------
# ham sesin durumu ekranla çalan düğmelere dokunmasın
rep("  $$('#sGruplar .cal').forEach(b => b.setAttribute('aria-pressed', String(!!calan && calan.tur === 'ses' && b.dataset.src === calan.anah && !au.paused)));",
    "  $$('#sGruplar .cal[data-src]').forEach(b => { if (b.dataset.ekk && sesMod === 'goruntu') return; b.setAttribute('aria-pressed', String(!!calan && calan.tur === 'ses' && b.dataset.src === calan.anah && !au.paused)); });")

# üst satır: görüntüyle / yalnız ses
rep("$('#sFiltre').innerHTML = (hizli ? '' : [['hepsi', 'Hepsi']].concat(Object.entries(S.gruplar)).map(([k, a]) => `<button class=\"d2 kucuk\" data-filtre=\"${k}\" aria-pressed=\"${sesFiltre === k}\">${esc(a)}</button>`).join('')) + hb;",
    "$('#sFiltre').innerHTML = (hizli ? '' : [['hepsi', 'Hepsi']].concat(Object.entries(S.gruplar)).map(([k, a]) => `<button class=\"d2 kucuk\" data-filtre=\"${k}\" aria-pressed=\"${sesFiltre === k}\">${esc(a)}</button>`).join('')) + smodHtml(S) + hb;")

# liste: her türde seçenekler ve yanında ekran
bolge('function sesGruplar(S, kilit) {', 'function sesYaz(k, alan) {', r"""function sesGruplar(S, kilit) {
  const ekr = sesMod === 'goruntu';
  const dugme = (k, id, on, ad) => `<button class="d2 kucuk" data-sesk="${esc(k)}" data-secim="${id}" aria-pressed="${on}" ${kilit ? 'disabled' : ''}>${on ? 'Seçildi' : ad}</button>`;
  const ipucu = ekrVar(S) && ekr ? '<p class="sipucu">Her türün yanında o sesin videodaki anı var. «Videoda» videonun kendi sesi; adaylar aynı anlarda ve aynı yükseklikte, konuşmanın üstünde çalar.</p>' : '';
  $('#sGruplar').innerHTML = ipucu + S.turler.filter(t => sesFiltre === 'hepsi' || t.grup === sesFiltre).map(t => {
    const d = sesDoc(t.k), sc = d ? d.secim : null, m = t.mevcut, ek = !!t.ekran;
    const calB = (o, id, dosya) => {
      const ekk = ek && ekrCalinir(t, id), src = dosya || '';
      if (!ekk && !src) return '<span class="cal yok" aria-hidden="true"></span>';
      return `<button class="cal"${src ? ` data-src="${esc(src)}"` : ''}${ekk ? ` data-ekk="${esc(t.k)}" data-eks="${id}"` : ''} aria-label="${esc(o.ad)}: ${ekk && (ekr || !src) ? 'videodaki anın üstünde ' : ''}dinle" aria-pressed="false">${UC}</button>`;
    };
    const mevCal = ek && (ekr || !m.some(o => o.dosya)) ? calB({ ad: 'Videodaki ses' }, 'mevcut', null) : m.map(o => calB(o, 'mevcut', o.dosya)).join('');
    const mev = `<div class="sop${sc === 'mevcut' ? ' on' : ''}"><span class="cals">${mevCal}</span><span class="sad"><b>${esc(m.map(o => o.ad).join(', '))}</b><small>${m.length > 1 ? m.length + ' ses sırayla dönüyor' : esc(m[0].kaynak)}</small></span><span class="setk">Videoda</span>${dugme(t.k, 'mevcut', sc === 'mevcut', 'Kalsın')}</div>`;
    const sira = t.aday.map((o, i) => ({ o, i })).sort((a, b) => (!!(b.o.dosya || b.o.ekranSes)) - (!!(a.o.dosya || a.o.ekranSes)));
    const adaylar = sira.map(({ o, i }) => `<div class="sop${sc === 'a' + i ? ' on' : ''}">${calB(o, 'a' + i, o.dosya)}<span class="sad"><b>${esc(o.ad)}</b><small>${esc(o.kaynak)}${o.not ? ', ' + esc(o.not) : ''}</small></span><span class="setk">${esc(o.benzerlik || '')}</span>${dugme(t.k, 'a' + i, sc === 'a' + i, 'Bunu kullan')}</div>`).join('');
    const calmayan = (ek ? t.aday : m.concat(t.aday)).some(o => !o.dosya && !o.ekranSes);
    const pk = calmayan ? `<p class="snot2">${ek ? 'Editör paketinden gelen adaylar' : 'Editör paketinin sesleri'} burada çalınmaz. <a href="${esc(S.eskiSayfa)}" target="_blank" rel="noopener noreferrer">Eski sayfada dinle</a></p>` : '';
    const nt = d && d.not ? `<input class="snot" data-snot="${esc(t.k)}" value="${esc(d.not)}" placeholder="Not" aria-label="${esc(t.ad)} notu" ${kilit ? 'disabled' : ''}>` : (kilit ? '' : `<button class="notekle" data-notac="${esc(t.k)}">Not ekle</button>`);
    return `<section class="sgrup" data-sgrup="${esc(t.k)}"><div class="sgb"><h3>${esc(t.ad)}</h3><span>${t.n} yerde</span></div><p class="syer">${esc(t.yer)}</p>` +
      `<div class="sgovde${ek ? '' : ' tek'}"><div class="sops">${pk}${mev}${adaylar}${nt}</div>${ek ? `<div data-ekyer="${esc(t.k)}"></div>` : ''}</div></section>`;
  }).join('');
  ekrYerlestir($('#sGruplar')); ekrDurum();
}
""")

# ham ses çalınca ekran durur
rep("function sesCal(src) {\n", "function sesCal(src) {\n  ekrDur();\n")

# ekranın kendisi
rep("// hızlı seçim: seçilmemiş türleri sırayla çalar; rakamla seçilir, R tekrar çalar, G geçer\n", r"""// ---------- ses ekranı (25 Kas, Murathan: "her detay için seçenekler olsun. SS ya da video için ekran da olsun") ----------
// Her türün yanında o sesin videodaki anı. Bütün ses #ekrSes'ten çalar, video hep sessiz: «Videoda» klibin kendi sesi, aday konuşmanın üstünde aynı anlarda.
let sesMod = (() => { try { return localStorage.getItem('pano.sesMod') === 'yalniz' ? 'yalniz' : 'goruntu'; } catch (e) { return 'goruntu'; } })();
const ekrSes = document.getElementById('ekrSes');
const EKR = new Map();
let ekrCal = null, ekrJeton = 0;
const ekrZaman = s => Math.floor(s / 60) + ':' + String(Math.floor(s % 60)).padStart(2, '0');
const ekrKisa = ad => { let s = String(ad || '').split(',').map(x => x.trim()).filter(Boolean).slice(0, 3).join(', '); if (s.length > 42) s = s.slice(0, 40) + '…'; return s; };
function ekrVar(S) { return !!(S && S.turler && S.turler.some(t => t.ekran)); }
function ekrCalinir(t, id) { if (!t || !t.ekran) return false; if (id === 'mevcut') return true; const o = t.aday[+String(id).slice(1)]; return !!(o && o.ekranSes); }
function ekrEl(t) {
  let f = EKR.get(t.k); if (f) return f;
  const e = t.ekran; f = document.createElement('figure'); f.className = 'sekr'; f.dataset.ekr = t.k; f.dataset.kare = e.kareT || 0;
  f.innerHTML = `<div class="sekv"><video playsinline muted preload="none" poster="${esc(e.kare)}"></video><button class="sekb" data-ekoyna="${esc(t.k)}" aria-label="${esc(t.ad)}: videodaki anı oynat ya da durdur">${UC}</button></div>` +
    `<div class="sekcz" aria-hidden="true"><em></em>${e.olay.map(o => `<i style="left:${Math.min(100, 100 * o / e.sure).toFixed(2)}%"></i>`).join('')}</div>` +
    `<figcaption class="sekc"><b class="seki">Videodaki an</b><span>${ekrZaman(e.t)}${e.etiket ? ' · ' + esc(e.etiket) : ''}</span></figcaption>`;
  f.querySelector('video').addEventListener('ended', () => { if (ekrCal && ekrCal.f === f) ekrDur(); });
  EKR.set(t.k, f); return f;
}
function ekrYerlestir(kok) { kok.querySelectorAll('[data-ekyer]').forEach(y => { const t = cur.ses && cur.ses.turler.find(x => x.k === y.dataset.ekyer); if (t && t.ekran) y.replaceWith(ekrEl(t)); else y.remove(); }); }
function ekrDur() {
  ekrJeton++; const c = ekrCal; ekrCal = null;
  if (c) {
    const v = c.f.querySelector('video'); if (!v.paused) v.pause(); try { if (v.readyState) v.currentTime = +c.f.dataset.kare || 0; } catch (x) {}   // durunca anın karesi
    c.f.classList.remove('calan'); const l = c.f.querySelector('.seki'); if (l) l.textContent = 'Videodaki an';
    const p = c.f.querySelector('.sekcz em'); if (p) p.style.width = '0';
  }
  if (!ekrSes.paused) ekrSes.pause();
  ekrDurum(); if (c && c.res) c.res();
}
const ekrHazir = el => new Promise(r => {
  if (el.readyState >= 3) return r();
  let z = null; const f = () => { clearTimeout(z); ['canplay', 'canplaythrough', 'error'].forEach(n => el.removeEventListener(n, f)); r(); };
  ['canplay', 'canplaythrough', 'error'].forEach(n => el.addEventListener(n, f)); z = setTimeout(f, 6000);
});
function ekrOyna(k, id) {
  const t = cur.ses && cur.ses.turler.find(x => x.k === k);
  if (!ekrCalinir(t, id)) return Promise.resolve();
  ekrDur(); if (!au.paused) au.pause();
  const jeton = ++ekrJeton, f = ekrEl(t), v = f.querySelector('video'), o = id === 'mevcut' ? null : t.aday[+String(id).slice(1)];
  const kaynak = o ? o.ekranSes : t.ekran.klip;
  if (!v.getAttribute('src')) v.src = t.ekran.klip;
  v.muted = true;
  if (ekrSes.getAttribute('src') !== kaynak) ekrSes.src = kaynak;
  // dokunuşun içinde bir kez çal-dur: ses öğesinin kilidi açılır, yükleme başlar
  for (const el of [ekrSes, v]) { const p = el.play(); if (p && p.catch) p.catch(() => {}); el.pause(); }
  return new Promise(res => {
    ekrCal = { k, id, f, res };
    f.classList.add('calan'); f.querySelector('.seki').textContent = o ? ekrKisa(o.ad) : 'Videoda';
    ekrDurum();
    Promise.all([ekrHazir(v), ekrHazir(ekrSes)]).then(() => {
      if (jeton !== ekrJeton) return;
      try { v.currentTime = 0; ekrSes.currentTime = 0; } catch (e) {}
      Promise.all([v.play(), ekrSes.play()]).catch(() => { if (jeton === ekrJeton) ekrDur(); });
      const ad = () => {
        if (jeton !== ekrJeton) return;
        const em = f.querySelector('.sekcz em'); if (em) em.style.width = Math.min(100, 100 * v.currentTime / t.ekran.sure).toFixed(2) + '%';
        if (!v.paused && !ekrSes.paused && Math.abs(ekrSes.currentTime - v.currentTime) > 0.12) ekrSes.currentTime = v.currentTime;
        requestAnimationFrame(ad);
      };
      requestAnimationFrame(ad);
    });
    setTimeout(() => { if (jeton === ekrJeton) ekrDur(); }, (t.ekran.sure + 8) * 1000);
  });
}
function ekrTik(k, id) { if (ekrCal && ekrCal.k === k && ekrCal.id === id) { ekrDur(); return; } ekrOyna(k, id); }
function ekrBuyuk(k) {
  if (ekrCal && ekrCal.k === k) { ekrDur(); return; }
  const t = cur.ses && cur.ses.turler.find(x => x.k === k), d = sesDoc(k);
  ekrOyna(k, d && d.secim && ekrCalinir(t, d.secim) ? d.secim : 'mevcut');
}
function ekrDurum() {
  $$('.cal[data-ekk]').forEach(b => { if (sesMod !== 'goruntu' && b.dataset.src) return; const on = !!ekrCal && ekrCal.k === b.dataset.ekk && ekrCal.id === b.dataset.eks; b.setAttribute('aria-pressed', String(on)); b.innerHTML = on ? DUR_IKON : UC; });
  $$('.sekb').forEach(b => { b.innerHTML = ekrCal && ekrCal.k === b.dataset.ekoyna ? DUR_IKON : UC; });
}
function smodHtml(S) {
  if (!ekrVar(S)) return '';
  return `<span class="smod" role="group" aria-label="Seçenekler nasıl çalsın"><button class="d2 kucuk" data-smod="goruntu" aria-pressed="${sesMod === 'goruntu'}">Görüntüyle</button><button class="d2 kucuk" data-smod="yalniz" aria-pressed="${sesMod === 'yalniz'}">Yalnız ses</button></span>`;
}

// hızlı seçim: seçilmemiş türleri sırayla çalar; rakamla seçilir, R tekrar çalar, G geçer
""")

# hızlı seçim: seçenek sırası listeyle aynı, ekranla çalanlar işaretli
bolge('function hsSecenekler(t) {', 'function hsBasla() {', r"""function hsSecenekler(t) {
  const sira = t.aday.map((o, i) => ({ o, i })).sort((a, b) => (!!(b.o.dosya || b.o.ekranSes)) - (!!(a.o.dosya || a.o.ekranSes)));
  return [{ id: 'mevcut', ad: 'Videodaki', alt: t.mevcut.map(o => o.ad).join(', '), dosyalar: t.mevcut.map(o => o.dosya).filter(Boolean), ekran: !!t.ekran }]
    .concat(sira.map(({ o, i }) => ({ id: 'a' + i, ad: o.ad, alt: [o.kaynak, o.benzerlik, o.not].filter(Boolean).join(', '), dosyalar: o.dosya ? [o.dosya] : [], ekran: !!(t.ekran && o.ekranSes) })));
}
const hsEkrIle = o => o.ekran && (sesMod === 'goruntu' || !o.dosyalar.length);
""")
rep("  const d = sesDoc(t.k), sc = d ? d.secim : null, ops = hsSecenekler(t), calmaz = ops.some(o => !o.dosyalar.length);",
    "  const d = sesDoc(t.k), sc = d ? d.secim : null, ops = hsSecenekler(t), calmaz = ops.some(o => !o.dosyalar.length && !hsEkrIle(o));")
rep("  el.innerHTML = `<div class=\"hsust\"><h3>${esc(t.ad)}</h3><span>${kalan} tür kaldı</span></div><p class=\"hsyer\">${esc(t.yer)}, ${t.n} yerde</p>` +",
    "  el.innerHTML = `<div class=\"hsust\"><h3>${esc(t.ad)}</h3><span>${kalan} tür kaldı</span></div><p class=\"hsyer\">${esc(t.yer)}, ${t.n} yerde</p>` + (t.ekran ? `<div data-ekyer=\"${esc(t.k)}\"></div>` : '') +")
rep("<span class=\"setk\">${o.dosyalar.length ? '' : 'Burada çalınmaz'}</span></button>`).join('') +",
    "<span class=\"setk\">${o.dosyalar.length || hsEkrIle(o) ? '' : 'Burada çalınmaz'}</span></button>`).join('') +")
rep("Rakamla seç; R tekrar çalar, G geçer, Esc listeye döner.</p>`;\n}",
    "Rakamla seç; R tekrar çalar, G geçer, Esc listeye döner.</p>`;\n  ekrYerlestir(el); ekrDurum();\n}")
rep("function hsDur() { hsJeton++; hsIsik(-1); if (!au.paused) au.pause(); }",
    "function hsDur() { hsJeton++; hsIsik(-1); if (!au.paused) au.pause(); ekrDur(); }")
rep("""  const ops = hsSecenekler(t);
  for (let i = 0; i < ops.length; i++) {
    if (!ops[i].dosyalar.length) continue;""", """  const ops = hsSecenekler(t), k = t.k;
  for (let i = 0; i < ops.length; i++) {
    if (hsEkrIle(ops[i])) {
      if (jeton !== hsJeton) return;
      hsIsik(i); await ekrOyna(k, ops[i].id);
      if (jeton !== hsJeton) return;
      await bekle(350); continue;
    }
    if (!ops[i].dosyalar.length) continue;""")

# durunca ve ekrandan çıkınca
rep("  if (!v.paused) v.pause(); if (!au.paused) au.pause(); if (!kv.paused) kv.pause();\n  $$('#gTarz video, #gPipe video, #sHarita video')",
    "  if (!v.paused) v.pause(); if (!au.paused) au.pause(); if (!kv.paused) kv.pause(); ekrDur();\n  $$('#gTarz video, #gPipe video, #sHarita video')")
rep("  if (gr !== 'inceleme') { if (!v.paused) v.pause(); if (!au.paused) au.pause(); if (!kv.paused) kv.pause(); }",
    "  if (gr !== 'inceleme') { if (!v.paused) v.pause(); if (!au.paused) au.pause(); if (!kv.paused) kv.pause(); ekrDur(); }")

# olaylar
rep("$('#sFiltre').addEventListener('click', e => { const h = e.target.closest('[data-hs]');",
    "$('#sFiltre').addEventListener('click', e => { const sm = e.target.closest('[data-smod]'); if (sm) { sesMod = sm.dataset.smod; try { localStorage.setItem('pano.sesMod', sesMod); } catch (x) {} ekrDur(); if (calan && calan.tur === 'ses' && !au.paused) au.pause(); sesCiz(); return; } const h = e.target.closest('[data-hs]');")
rep("  const c = e.target.closest('.cal[data-src]'); if (c) { sesCal(c.dataset.src); return; }",
    "  const eo = e.target.closest('[data-ekoyna]'); if (eo) { ekrBuyuk(eo.dataset.ekoyna); return; }\n"
    "  const c = e.target.closest('.cal'); if (c && (c.dataset.src || c.dataset.ekk)) { if (c.dataset.ekk && (sesMod === 'goruntu' || !c.dataset.src)) ekrTik(c.dataset.ekk, c.dataset.eks); else sesCal(c.dataset.src); return; }")
rep("$('#sHizli').addEventListener('click', e => {\n",
    "$('#sHizli').addEventListener('click', e => {\n  const eo = e.target.closest('[data-ekoyna]'); if (eo) { hsDur(); ekrBuyuk(eo.dataset.ekoyna); return; }\n")

# deneme kancası
rep("window.__pano.asm = ", "window.__pano.ekr = () => ({ cal: ekrCal && { k: ekrCal.k, id: ekrCal.id }, mod: sesMod, ses: (ekrSes.getAttribute('src') || '').split('/').pop(), sesCalar: !ekrSes.paused, video: ekrCal ? (ekrCal.f.querySelector('video').getAttribute('src') || '').split('/').pop() : null, videoSessiz: ekrCal ? ekrCal.f.querySelector('video').muted : null, t: ekrCal ? ekrCal.f.querySelector('video').currentTime : null, ekranSayisi: $$('#sGruplar .sekr, #sHizli .sekr').length });\nwindow.__pano.asm = ")

open('sablon.html', 'w', encoding='utf-8').write(s)
print('yama_ses_ekran tamam')
