"""Panonun Shorts akışı toparlandı (23 Kas; Murathan: "şimdi genel olarak burayı bir toparlamak lazım akışın daha iyi olması lazım",
dört öneriye "hepsini yap kararların").
1) Shortun yolu tek çizgide: Shorts'ta seçili adayın ayrıntısının başında yol rayı (Kesit → Tarz → Kareler → Pilot → Short → Yayın);
   short açılmışsa duraklara tıklanır, açılmamışsa ne olacağı yazar. Short açıkken İnceleme'deki ray da üstte; "Shorts" konumundan
   dönünce o shortun adayı seçili gelir; iki yerde sol liste aynı ("Uzun videolar").
2) Üst barda "Sıradaki": Murathan'ı bekleyen her şey (uzun videonun durakları, kesit adayları, shortların durakları) tek sırada;
   düğme bir sonrakini açar; sıra bitince ne yapılacağını söyler.
3) Hızlı karar: aday seçilince kendiliğinden oynar; Boşluk oynat, O onayla, S sonra bak, E ele, sol ve sağ ok önceki ve sonraki.
4) Sadeleşme: başlıktaki sayı hapları kalktı (sayılar şeridin açıklamasında ve solda); "Kendi aralığını ekle" ve "Videoyu aç" ⋯
   menüsünde; alttaki "Bu videonun shortları" kalktı, soldaki short satırında mini yol ve sıradaki iş.
Sıra: yama_shorts.py, yama_pgyukle.py, yama_shortlong.py, yama_seritux.py, yama_shcalis.py, yama_shgrup.py, bu dosya, sonra kur.py.
"""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
s = open('sablon.html', encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)

def fonk(bas, yeni):   # bas ile başlayan fonksiyonu (ilk "\n}\n"ye kadar) değiştirir
    global s
    assert s.count(bas) == 1, (s.count(bas), bas)
    i = s.index(bas); j = s.index('\n}\n', i) + 3
    s = s[:i] + yeni + '\n' + s[j:]

# ---------- CSS ----------
rep('</style>\n</head>', r'''.sirab{margin-left:auto;flex:none;display:flex;align-items:center;gap:8px;height:34px;padding:0 5px 0 12px;border:1px solid var(--kirD);border-radius:17px;background:rgba(224,5,0,.12);color:var(--ink);font-size:13px;font-weight:600;white-space:nowrap;cursor:pointer}
.sirab:hover{background:rgba(224,5,0,.22)}
.sirab .say{min-width:24px;height:24px;padding:0 7px;border-radius:12px;background:var(--kirD);color:#fff;font-size:12px;display:grid;place-items:center;font-variant-numeric:tabular-nums}
.sirab.bos{border-color:var(--c2);background:transparent;color:var(--sol);padding-right:12px}.sirab.bos .say{display:none}
.sirab .kisa{display:none}
.sirab + .kutub{margin-left:8px}
.sirabilgi{position:fixed;top:58px;right:12px;z-index:31;max-width:min(380px,calc(100vw - 24px));padding:12px 14px;border:1px solid var(--c2);border-radius:10px;background:var(--yuz);box-shadow:0 20px 60px rgba(0,0,0,.65);font-size:13px;line-height:1.45;color:var(--ink2)}
@media (max-width:900px){.bar{gap:14px;padding:0 12px}.bar .sek{flex:1 1 auto;min-width:0;overflow-x:auto;scrollbar-width:none}.bar .sek::-webkit-scrollbar{display:none}.kutub .uzun{display:none}.kutub .kisa{display:inline}.kutub{flex:none}}
@media (max-width:600px){.sirab .uzun{display:none}.sirab .kisa{display:inline}.sirab{padding-left:10px}.bar .logo{display:none}.bar .sek{flex:1 1 auto;min-width:0}.kutub{flex:none}}
.sh-yol{margin:2px 0 2px}
.sh-yol .s,.sh-yol .l{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));column-gap:4px}
.sh-yol .s span{height:6px;border-radius:3px;background:var(--c1)}
.sh-yol .s .g{background:var(--ink2)}.sh-yol .s .n{background:var(--kirD)}.sh-yol .s .gor{outline:1px solid var(--ink);outline-offset:2px}
.sh-yol .l{margin-top:7px;font-size:12px;color:var(--sis)}
.sh-yol .l>*{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;text-align:left}
.sh-yol .l .g{color:var(--sol)}.sh-yol .l .n{color:var(--ink);font-weight:600}
.sh-yol .l button{padding:0;border:0;background:none;font:inherit;color:inherit;cursor:pointer;text-decoration:underline dotted var(--c4);text-underline-offset:4px}
.sh-yol .l button:hover{color:var(--ink)}
.sh-yol .l [aria-current=step]{color:var(--ink);font-weight:600;text-decoration:underline solid var(--ink);text-decoration-thickness:2px}
.sh-yol .not{margin:6px 0 0;font-size:12px;color:var(--sol)}
#ek-inceleme.shmod #kirinti{order:-2}
#ek-inceleme.shmod #akis{order:-1;margin-top:0;padding-top:0;margin-bottom:20px}
.sh-kisa{flex-basis:100%;font-size:11px;color:var(--sis)}
.sh-kisa kbd{font:inherit;padding:0 5px;border:1px solid var(--c3);border-radius:4px;color:var(--sol)}
@media (hover:none){.sh-kisa{display:none}}
.sh-menu{position:relative}
.sh-mpop{position:absolute;top:calc(100% + 6px);right:0;z-index:25;min-width:230px;padding:6px;border:1px solid var(--c2);border-radius:10px;background:var(--yuz);box-shadow:0 16px 40px rgba(0,0,0,.6);display:flex;flex-direction:column}
.sh-mpop button{display:flex;align-items:center;gap:8px;padding:9px 10px;border:0;border-radius:6px;background:none;color:var(--ink2);font-size:13px;text-align:left;cursor:pointer}
.sh-mpop button:hover,.sh-mpop button:focus-visible{background:var(--c1);color:var(--ink);outline:none}
.sh-bitti{font-size:12px;color:var(--sol)}
.vid.shalt .mray{display:flex;gap:3px;margin-top:5px}
.vid.shalt .mray i{width:12px;height:3px;border-radius:2px;background:var(--c2)}
.vid.shalt .mray i.g{background:var(--ink2)}.vid.shalt .mray i.n{background:var(--kirD)}
.sh-shortlar{display:none}
</style>
</head>''')

# ---------- üst bar: Sıradaki ----------
rep('<button class="kutub" id="kutuBtn"', '<button class="sirab bos" id="siraBtn" aria-describedby="siraBilgi"><span class="uzun">Sıradaki</span><span class="kisa">Sıra</span><span class="say" id="siraSay"></span></button><button class="kutub" id="kutuBtn"')
rep('''  kutuCiz();
}

// ---------- inceleme: video ve durak ----------''', '''  kutuCiz(); siraSay();
}

// ---------- inceleme: video ve durak ----------''')
rep('function shSayac() {', 'function shSayac() { siraSay();')

# ---------- Shorts başlığı: sade, ⋯ menüsü, adaylar bitince ne olacağı ----------
fonk('function shBasCiz(x, A) {', r'''function shBasCiz(x, A) {
  const n = A.filter(a => a.durum === 'bekliyor').length, on = A.filter(a => a.durum === 'onay' || a.durum === 'senin').length;
  const bitti = A.some(a => a.tur !== 'short') && !n ? `<span class="sh-bitti">${on ? `Adaylar bitti: ${on} onaylı aday Claude'da. Sohbete "devam" yazınca shortları açılır.` : 'Adaylar bitti.'}</span>` : '';
  $('#shBas').innerHTML = `<h2>${esc(x.ad)}</h2>${x.sure ? `<span class="tc">${esc(x.sure)}</span>` : ''}${bitti}` +
    `<span class="sag2">${A.length ? '<button class="d2 kucuk" data-shliste aria-controls="shAday"></button>' : ''}<span class="sh-menu"><button class="d2 kucuk" data-shmenu aria-haspopup="menu" aria-expanded="false" aria-label="Diğer işler">⋯</button><div class="sh-mpop gizli" id="shMpop" role="menu">${x.dokum && x.vekil916 ? `<button role="menuitem" data-yenikesit="${esc(x.id)}">${ARTI}Kendi aralığını ekle</button>` : ''}<button role="menuitem" data-shinc="${esc(x.id)}">Videoyu İnceleme'de aç</button></div></span></span>`;
}''')
rep('shAyrCiz(); shShortlarCiz(x); shListeYaz();', 'shAyrCiz(); shListeYaz();')

# ---------- ayrıntı: yol rayı, kısayol ipucu ----------
rep('  h += `<div class="sh-meta">', '  h += shYolHtml(x, a);\n  h += `<div class="sh-meta">')
rep('''<span class="kst-durum" id="shDurum"></span></div>`;''', '''<span class="kst-durum" id="shDurum"></span><span class="sh-kisa"><kbd>Boşluk</kbd> oynat · <kbd>O</kbd> onayla · <kbd>S</kbd> sonra bak · <kbd>E</kbd> ele · <kbd>←</kbd> <kbd>→</kbd> önceki, sonraki</span></div>`;''')

# ---------- hızlı karar: seçince oynar ----------
rep('  if (!shv.paused) shv.pause(); shSecKur(x, a); shCiz();\n}', '  if (!shv.paused) shv.pause(); shSecKur(x, a); shCiz();\n  if (shd && x.vekil916) shOyna(shd.bas, shd.son);   // seçince kendiliğinden oynar (23 Kas)\n}')
rep('''  if (n) { if (!shv.paused) shv.pause(); shSecKur(x, n); } else shSecKur(x, A[i]);
  shCiz();
}''', '''  if (n) { if (!shv.paused) shv.pause(); shSecKur(x, n); } else shSecKur(x, A[i]);
  shCiz();
  if (n && shd && x.vekil916) shOyna(shd.bas, shd.son);
}''')

# ---------- sol liste: short satırında mini yol ve sıradaki iş; ağacın başlığı ----------
fonk('function shAltBtn(v, nit) {', r'''function shAltBtn(v, nit) {
  const [k, a] = altYazi(v), sd = ilkSende(v), th = v.thumb ? `<span class="k" style="background-image:url('${esc(v.thumb)}')"></span>` : `<span class="k no">${esc(v.no || '')}</span>`;
  const dk = durakSira(v).map(([d]) => `<i class="${BAR[durakDurum(v, d)]}"></i>`).join('');
  return `<button class="vid shalt" ${nit}="${esc(v.id)}" aria-current="${!!cur && shortMod && v.id === cur.id}">${th}<span><b>Short ${esc(v.no || '')} · ${esc(v.alt || v.ad)}</b><span class="${k}">${esc(sd ? SDUR[sd] || a : a)}</span><span class="mray" aria-hidden="true">${dk}</span></span></button>`;
}''')
rep("""  $('#liste').innerHTML = '<p class="lg">Shorts</p>' + shUzunlar()""", """  $('#liste').innerHTML = '<p class="lg">Uzun videolar</p>' + shUzunlar()""")
rep("const g = e.target.closest('[data-shgit]'); if (g) shAc(g.dataset.shgit);", "const g = e.target.closest('[data-shgit]'); if (g) { shGeriSec(g.dataset.shgit); shAc(g.dataset.shgit); }")

# ---------- yeni kod ----------
rep('''
shSayac();

// ---------- shortlar Long gibi (23 Kas, Marka Beyni 1.22) ----------''', r'''
// ---------- akış (23 Kas): yol rayı, Sıradaki, hızlı karar, menü ----------
function shYolHtml(x, a) {   // seçili adayın shortunun yolu; short açıldıysa duraklar tıklanır
  const v = a.tur === 'short' ? a.v : (a.k && a.k.short && vbul(a.k.short)) || null;
  let s = '', l = '', not = '';
  if (v) {
    DURAK_S.forEach(([d, ad]) => { const c = BAR[durakDurum(v, d)]; s += `<span class="${c}${d === 'kesit' ? ' gor' : ''}"></span>`; l += `<button class="${c}" data-shyol="${esc(v.id)}" data-durak="${d}"${d === 'kesit' ? ' aria-current="step"' : ''}>${ad}</button>`; });
    const sd = ilkSende(v), no = esc(v.no || '');
    not = sd ? `Short ${no}: sıradaki iş sende, ${esc((SDUR[sd] || '').toLocaleLowerCase('tr'))}.` : v.bitti ? `Short ${no} bitti.` : `Short ${no} Claude'da.`;
  } else {
    const d0 = a.durum, kc = d0 === 'bekliyor' || d0 === 'sonra' ? 'n' : d0 === 'ele' ? '' : 'g';
    DURAK_S.forEach(([d, ad], i) => { const c = i === 0 ? kc : ''; s += `<span class="${c}${i === 0 ? ' gor' : ''}"></span>`; l += `<span class="${c}"${i === 0 ? ' aria-current="step"' : ''}>${ad}</span>`; });
    not = d0 === 'onay' || d0 === 'senin' ? 'Onaylandı: Claude "devam"da shortu açar, sonra Tarz sende.' : d0 === 'acildi' ? 'Short açıldı; panoya gelince durakları buradan açılır.' : d0 === 'ele' ? 'Elendi.' : 'Onaylarsan Claude shortu açar; Tarz, Kareler, Pilot, Short ve Yayın bu yoldan gelir.';
  }
  return `<div class="sh-yol" role="group" aria-label="Shortun yolu"><div class="s" aria-hidden="true">${s}</div><div class="l">${l}</div><p class="not">${not}</p></div>`;
}
function shGeriSec(id) {   // shorttan Shorts'a dönünce o shortun adayı seçili gelir
  if (!cur || !cur.ana || cur.ana !== id) return;
  const x = vbul(id); if (!x) return;
  const a = shAdaylar(x).find(q => (q.tur === 'short' && q.v && q.v.id === cur.id) || (q.k && q.k.short === cur.id));
  if (a) { if (!shv.paused) shv.pause(); shVid = x.id; shSec = a.id; shd = null; }
}
$('#ek-shorts').addEventListener('click', e => {
  const y = e.target.closest('[data-shyol]'); if (y) { const v = vbul(y.dataset.shyol); if (v) { if (!shv.paused) shv.pause(); sec(v, y.dataset.durak); } return; }
  const m = e.target.closest('[data-shmenu]');
  if (m) { const p = $('#shMpop'), ac = p.classList.contains('gizli'); p.classList.toggle('gizli', !ac); m.setAttribute('aria-expanded', String(ac)); if (ac) { const b = p.querySelector('button'); if (b) b.focus({ preventScroll: true }); } return; }
  if (e.target.closest('#shMpop button')) { const p = $('#shMpop'); if (p) p.classList.add('gizli'); }
});
document.addEventListener('pointerdown', e => { const p = $('#shMpop'); if (p && !p.classList.contains('gizli') && !e.target.closest('.sh-menu')) { p.classList.add('gizli'); const b = $('[data-shmenu]'); if (b) b.setAttribute('aria-expanded', 'false'); } });
// hızlı karar: Boşluk oynat, O onayla, S sonra bak, E ele, sol ve sağ ok önceki ve sonraki
document.addEventListener('keydown', e => {
  if (!shAcik() || !shd || e.defaultPrevented || e.ctrlKey || e.metaKey || e.altKey) return;
  const t = e.target, k = e.key, kl = k && k.length === 1 ? k.toLocaleLowerCase('tr') : k;
  if (t && t.closest && t.closest('input,textarea,select,[contenteditable="true"],[role="slider"],.sh-mpop')) return;
  if (kl === 'Escape') { const p = $('#shMpop'); if (p) p.classList.add('gizli'); return; }
  if (kl === ' ') { if (t && t.closest && t.closest('button,a')) return; e.preventDefault(); $('#shOyn').click(); return; }
  if (kl === 'o' || kl === 's' || kl === 'e') { if (!shDuzenlenir()) return; e.preventDefault(); shKararYaz({ o: 'onay', s: 'sonra', e: 'ele' }[kl]); return; }
  if ((k === 'ArrowLeft' || k === 'ArrowRight') && !(t && t.closest && t.closest('#shSerit'))) {
    e.preventDefault(); const x = vbul(shVid); if (!x) return;
    const A = shA(x), i = A.findIndex(a => a.id === shSec), q = A[i + (k === 'ArrowRight' ? 1 : -1)]; if (q) shSecim(q.id);
  }
});
// Sıradaki: Murathan'ı bekleyen her şey tek sırada (uzun videonun durakları, kesit adayları, shortların durakları)
function siraListe() {
  const L = [];
  VIDEOS.filter(x => !x.ana && !x.taslak).forEach(x => {
    durakSira(x).forEach(([d, ad]) => { if (durakDurum(x, d) === 'sende') L.push({ tur: 'durak', x, d, ad: `${x.ad} · ${ad}` }); });
    const n = x.yerel ? 0 : shBekleyen(x); if (n) L.push({ tur: 'kesit', x, n, ad: `${x.ad} · ${n} kesit adayı` });
    shortlari(x).forEach(v => durakSira(v).forEach(([d, ad]) => { if (durakDurum(v, d) === 'sende') L.push({ tur: 'durak', x: v, d, ad: `Short ${v.no || ''} · ${SDUR[d] || ad}` }); }));
  });
  return L;
}
function siraSimdi(L) {
  const ekr = location.hash.slice(1);
  if (ekr === 'shorts') return L.findIndex(q => q.tur === 'kesit' && q.x.id === shVid);
  if (cur && ekr !== 'marka' && ekr !== 'takvim' && ekr !== 'playground') return L.findIndex(q => q.tur === 'durak' && q.x.id === cur.id && q.d === gor);
  return -1;
}
function siraSay() {
  const b = $('#siraBtn'); if (!b) return;
  const L = siraListe(), n = L.reduce((t, q) => t + (q.tur === 'kesit' ? q.n : 1), 0);
  b.classList.toggle('bos', !n); $('#siraSay').textContent = n ? String(n) : '';
  const i = siraSimdi(L); b.title = n ? 'Sıradaki: ' + L[(i + 1) % L.length].ad : 'Sende bekleyen iş yok';
  b.setAttribute('aria-label', n ? `Sıradaki iş, sende ${n} iş var` : 'Sıradaki iş: sende bekleyen yok');
}
let siraBilgiT = null;
function siraBilgi(metin) {
  let el = $('#siraBilgi'); if (!el) { el = document.createElement('div'); el.id = 'siraBilgi'; el.className = 'sirabilgi gizli'; el.setAttribute('role', 'status'); document.body.appendChild(el); }
  el.textContent = metin; el.classList.remove('gizli'); clearTimeout(siraBilgiT); siraBilgiT = setTimeout(() => el.classList.add('gizli'), 5000);
}
function siraGit() {
  const L = siraListe();
  if (!L.length) { const k = ($('#kutuSay') && $('#kutuSay').textContent.trim()) || ''; siraBilgi('Sende bekleyen iş kalmadı.' + (k && k !== '0' ? ` Claude'a gidecek ${k} şey var: sohbete "devam" yaz, Claude işlesin.` : ' Claude yeni sürümü getirince burada görünür.')); return; }
  const i = siraSimdi(L);
  if (i >= 0 && L[i].tur === 'kesit') {   // aynı videoda sıradaki bekleyen aday
    const A = shAdaylar(L[i].x), j = A.findIndex(a => a.id === shSec);
    const n = A.slice(j + 1).concat(A.slice(0, Math.max(0, j + 1))).find(a => a.durum === 'bekliyor' && a.id !== shSec);
    if (n) { shSecim(n.id); return; }
  }
  const q = L[(i + 1) % L.length];
  siraBilgi('Sıradaki: ' + q.ad);
  if (q.tur === 'kesit') { if (!shv.paused) shv.pause(); if (q.x.id !== shVid || !shd || shd.a.durum !== 'bekliyor') { shVid = q.x.id; shSec = null; shd = null; } git('shorts'); return; }
  if (q.x.ana) sec(q.x, q.d); else { git('inceleme'); sec(q.x, q.d); }
}
$('#siraBtn').addEventListener('click', siraGit);
shSayac();

// ---------- shortlar Long gibi (23 Kas, Marka Beyni 1.22) ----------''')

open('sablon.html', 'w', encoding='utf-8').write(s)
print('yama_akis tamam', len(s))
