"""Shorts bölümü, bir aday üzerinde çalışma (23 Kas; Murathan panodan iki yorum).
1) "burası çok yer kaplıyor bir shortsta çalışacağım zaman bunların kalkması lazım" (aday listesi):
   liste kapalı açılır; başlıktaki "Aday listesi" düğmesi açar, listeden aday seçince kendiliğinden kapanır.
   Liste kapalıyken önizleme ve ayrıntı yan yana; ayrıntının başında "‹ 2 / 13 ›" ile önceki ve sonraki aday.
2) "buradan kendim ayarladığımda alttaki text de artsın azalsın" (kesit aralığı çubuğu):
   baş ya da son sürüklenirken scriptteki işaret, süre, "Videoda" aralığı, Başı ve Sonu ve şeritteki blok o anda değişir;
   script sürüklenen ucu görünür tutar.
Sıra: yama_shorts.py, yama_pgyukle.py, yama_shortlong.py, yama_seritux.py, bu dosya, sonra kur.py.
"""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
s = open('sablon.html', encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)

# ---------- CSS ----------
rep('</style>\n</head>', r'''.sh-govde.lk{grid-template-columns:auto minmax(0,1fr)}
.sh-govde.lk .sh-adaylar{display:none}
.sh-gez{margin-left:auto;display:inline-flex;align-items:center;gap:4px;font-size:12px;color:var(--sol)}
.sh-gez button{width:30px;height:30px;border:1px solid var(--c2);border-radius:6px;background:none;color:var(--ink2);font-size:17px;line-height:1;cursor:pointer}
.sh-gez button:hover:not(:disabled){border-color:var(--c4);color:var(--ink)}
.sh-gez button:disabled{opacity:.3;cursor:default}
.sh-gez span{min-width:46px;text-align:center}
.sh-bas [data-shliste][aria-pressed=true]{border-color:var(--ink2);background:var(--c2)}
.kst-ince output{font:inherit;color:inherit}
@media (max-width:1280px){.sh-govde.lk .sh-oynk{grid-column:1;grid-row:1}.sh-govde.lk .sh-ayr{grid-column:2}}
@media (max-width:700px){.sh-govde.lk{grid-template-columns:minmax(0,1fr)}.sh-govde.lk .sh-oynk,.sh-govde.lk .sh-ayr{grid-column:auto;grid-row:auto}}
</style>
</head>''')

# ---------- başlık: liste düğmesi ----------
rep('''`<span class="sag2">${x.dokum && x.vekil916 ? `<button class="d2 kucuk" data-yenikesit=''',
    '''`<span class="sag2">${A.length ? '<button class="d2 kucuk" data-shliste aria-controls="shAday"></button>' : ''}${x.dokum && x.vekil916 ? `<button class="d2 kucuk" data-yenikesit=''')
rep('  shBasCiz(x, A); shSeritCiz(x, A); shAdayCiz(A); shAyrCiz(); shShortlarCiz(x);',
    '  shBasCiz(x, A); shSeritCiz(x, A); shAdayCiz(A); shAyrCiz(); shShortlarCiz(x); shListeYaz();')

# ---------- ayrıntı: önceki ve sonraki aday; canlı alanların adları ----------
rep('''  let h = `<div class="ust3"><h2>${esc(a.baslik)}</h2><span class="sh-etiket durum d-${a.durum}">${esc(durum)}</span></div>`;''',
    '''  const AL = shA(x), ai = AL.findIndex(q => q.id === a.id);
  let h = `<div class="ust3"><h2>${esc(a.baslik)}</h2><span class="sh-etiket durum d-${a.durum}">${esc(durum)}</span>${AL.length > 1 ? `<span class="sh-gez"><button data-shgez="-1" aria-label="Önceki aday"${ai <= 0 ? ' disabled' : ''}>‹</button><span>${ai + 1} / ${AL.length}</span><button data-shgez="1" aria-label="Sonraki aday"${ai >= AL.length - 1 ? ' disabled' : ''}>›</button></span>` : ''}</div>`;''')
rep('<div class="sh-meta"><span>Süre <b>', '<div class="sh-meta"><span id="shSureZ">Süre <b>')
rep('</span><span>Videoda ${kz(shd.bas)} – ${kz(shd.son)}</span>${a.tur', '</span><span id="shAraZ">Videoda ${kz(shd.bas)} – ${kz(shd.son)}</span>${a.tur')
rep('<span>Başı ${kz(shd.bas)} <button data-shin="bas:-0.2"', '<span>Başı <output id="shBasZ">${kz(shd.bas)}</output> <button data-shin="bas:-0.2"')
rep('<span>Sonu ${kz(shd.son)} <button data-shin="son:-0.2"', '<span>Sonu <output id="shSonZ">${kz(shd.son)}</output> <button data-shin="son:-0.2"')

# ---------- sürüklerken canlı ----------
rep('''  shv.currentTime = shd[shTut];
});''', '''  shCanli();
  shv.currentTime = shd[shTut];
});''')

# ---------- yeni kod ----------
rep('''
shSayac();

// ---------- shortlar Long gibi (23 Kas, Marka Beyni 1.22) ----------''', r'''
// ---------- bir aday üzerinde çalışma (23 Kas): liste kapanır, önceki ve sonraki, sürüklerken canlı ----------
const LISTE_IKON = '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M5.5 4h8M5.5 8h8M5.5 12h8M2.5 4h.01M2.5 8h.01M2.5 12h.01"/></svg>';
let shListeAcik = false;
function shListeYaz() {
  const g = $('#shGovde'); if (g) g.classList.toggle('lk', !shListeAcik);
  const b = $('#shBas [data-shliste]'); if (b) { b.setAttribute('aria-pressed', String(shListeAcik)); b.innerHTML = LISTE_IKON + (shListeAcik ? 'Listeyi gizle' : 'Aday listesi'); }
}
// listeden aday seçilince liste kapanır (seçimden önce: seçim çizimi kapalı haliyle yapar)
$('#ek-shorts').addEventListener('click', e => { if (shListeAcik && e.target.closest('#shAday [data-shsec]')) { shListeAcik = false; shListeYaz(); } }, true);
$('#ek-shorts').addEventListener('click', e => {
  const lb = e.target.closest('[data-shliste]');
  if (lb) { shListeAcik = !shListeAcik; shListeYaz(); if (shListeAcik) { const l = $('#shAday'), s2 = $('#shAday [aria-current="true"]'); if (l && s2) l.scrollTop += s2.getBoundingClientRect().top - l.getBoundingClientRect().top - 8; } return; }
  const gz = e.target.closest('[data-shgez]');
  if (gz) { const x = vbul(shVid); if (!x) return; const A = shA(x), i = A.findIndex(q => q.id === shSec), q = A[i + (+gz.dataset.shgez)]; if (q) shSecim(q.id); const n = $(`#shAyr [data-shgez="${gz.dataset.shgez}"]`); if (n && !n.disabled) n.focus({ preventScroll: true }); }
});
function shCanli() {   // baş ya da son sürüklenirken: scriptteki işaret, süre, aralık, Başı ve Sonu, şeritteki blok
  if (!shd) return;
  const d = shd.x.dokum, m = $('#shMetin');
  if (d && m) {
    let ilk = null, son = null;
    m.querySelectorAll('[data-shkw]').forEach(el => { const w = d[+el.dataset.shkw], ic = w[1] >= shd.bas - 0.05 && w[2] <= shd.son + 0.05; el.classList.toggle('ic', ic); if (ic) { if (!ilk) ilk = el; son = el; } });
    const uc = shTut === 'bas' ? ilk : son;
    if (uc) { const er = uc.getBoundingClientRect(), mr = m.getBoundingClientRect(); if (er.top < mr.top + 6) m.scrollTop -= mr.top + 6 - er.top; else if (er.bottom > mr.bottom - 6) m.scrollTop += er.bottom - mr.bottom + 6; }
  }
  const L = shd.son - shd.bas, df = Math.round((L - (shd.cS - shd.cB)) * 10) / 10;
  const su = $('#shSureZ'); if (su) su.innerHTML = `Süre <b>${shSn(L)} sn</b>${shDuzenlenir() && Math.abs(df) >= 0.1 ? ` <span class="fark">(${df > 0 ? '+' : ''}${shSn(df)} sn)</span>` : ''}`;
  const ar = $('#shAraZ'); if (ar) ar.textContent = `Videoda ${kz(shd.bas)} – ${kz(shd.son)}`;
  const bz = $('#shBasZ'); if (bz) bz.textContent = kz(shd.bas);
  const sz = $('#shSonZ'); if (sz) sz.textContent = kz(shd.son);
  const sb = $('#shUzun .sh-blok.d-secili'); if (sb && shT) { sb.style.left = (shd.bas / shT * 100).toFixed(3) + '%'; sb.style.width = `calc(${((shd.son - shd.bas) / shT * 100).toFixed(3)}% - 2px)`; }
  const bt = $('#shSecBant'); if (bt && shT) { bt.style.left = (shd.bas / shT * 100).toFixed(3) + '%'; bt.style.width = ((shd.son - shd.bas) / shT * 100).toFixed(3) + '%'; }
}
shSayac();

// ---------- shortlar Long gibi (23 Kas, Marka Beyni 1.22) ----------''')

open('sablon.html', 'w', encoding='utf-8').write(s)
print('yama_shcalis tamam', len(s))
