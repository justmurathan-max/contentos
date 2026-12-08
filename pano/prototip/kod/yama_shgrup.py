"""Shorts listelerinde uzun videonun shortları açılıp kapanır (23 Kas; Murathan panodan: "bu kısım açılıp kapanabilir olsun").
Shorts bölümünün solundaki "Uzun videolar" ve short açıkken İnceleme'nin solundaki ağaç: uzun videonun satırında ok düğmesi,
shortlar onun altında açılır ya da kapanır. Açılışta kapalı; açık short varsa onun uzun videosu açık. Durum bu tarayıcıda hatırlanır.
Sıra: yama_shorts.py, yama_pgyukle.py, yama_shortlong.py, yama_seritux.py, yama_shcalis.py, bu dosya, sonra kur.py.
"""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
s = open('sablon.html', encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)

# ---------- CSS ----------
rep('</style>\n</head>', r'''.vgrup,.valt{display:contents}
.vsat{position:relative;flex:none}
.vsat.ust{margin-top:10px}.vsat .vid.shana{margin-top:0}
.vsat .vid{padding-right:38px}
.katla{position:absolute;top:50%;right:6px;transform:translateY(-50%);width:28px;height:28px;padding:0;border:0;border-radius:6px;background:none;color:var(--sol);display:grid;place-items:center;cursor:pointer}
.katla:hover,.katla:focus-visible{background:var(--c2);color:var(--ink);outline:none}
.katla svg{transition:transform .15s}
.katla[aria-expanded=true] svg{transform:rotate(90deg)}
</style>
</head>''')

# ---------- Shorts bölümünün listesi ----------
rep('''    return `<button class="vid" data-shvid="${esc(x.id)}" aria-current="${x.id === shVid}">${th}<span><b>${esc(x.ad)}</b>${alt}</span></button>` + shortlari(x).map(v => shAltBtn(v, 'data-shac')).join('');''',
    '''    return shGrupHtml(x, `<button class="vid" data-shvid="${esc(x.id)}" aria-current="${x.id === shVid}">${th}<span><b>${esc(x.ad)}</b>${alt}</span></button>`, shortlari(x), 'data-shac', '');''')
# ---------- short açıkken İnceleme'nin ağacı ----------
rep('''    return `<button class="vid shana" data-shgit="${esc(x.id)}">${th}<span><b>${esc(x.ad)}</b><span class="${n ? 'sende' : ''}">${n ? n + ' aday seni bekliyor' : S.length + ' short'}</span></span></button>` + S.map(v => shAltBtn(v, 'data-id')).join('');''',
    '''    return shGrupHtml(x, `<button class="vid shana" data-shgit="${esc(x.id)}">${th}<span><b>${esc(x.ad)}</b><span class="${n ? 'sende' : ''}">${n ? n + ' aday seni bekliyor' : S.length + ' short'}</span></span></button>`, S, 'data-id', ' ust');''')
# short açılınca onun uzun videosunun grubu açılır
rep("{ const ekr = location.hash.slice(1); if (x.ana && ekr !== 'short') git('short');",
    "{ const ekr = location.hash.slice(1); if (x.ana) shGrupAc(x.ana); if (x.ana && ekr !== 'short') git('short');")

# ---------- yeni kod ----------
rep('''
shSayac();

// ---------- shortlar Long gibi (23 Kas, Marka Beyni 1.22) ----------''', r'''
// ---------- uzun videonun shortları açılır, kapanır (23 Kas) ----------
const OK_IKON = '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3.5 10.5 8 6 12.5"/></svg>';
let shGrup = {}; try { shGrup = JSON.parse(localStorage.getItem('pano.shGrup') || '{}') || {}; } catch (e) { shGrup = {}; }
const shGrupAcik = id => !!shGrup[id];
function shGrupKaydet() { try { localStorage.setItem('pano.shGrup', JSON.stringify(shGrup)); } catch (e) {} }
function shGrupAc(id) { try { if (!shGrup[id]) { shGrup[id] = true; shGrupKaydet(); } } catch (e) {} }   // sec() erken çağrılırsa shGrup henüz yok
function shGrupHtml(x, satir, S, nit, ek) {   // satir: uzun videonun düğmesi; S: shortları; nit: short düğmesinin özniteliği
  if (!S.length) return satir;
  const ac = shGrupAcik(x.id), ad = `${x.ad}: ${S.length} short, ${ac ? 'gizle' : 'göster'}`;
  return `<div class="vgrup"><div class="vsat${ek}">${satir}<button class="katla" data-shkatla="${esc(x.id)}" aria-expanded="${ac}" aria-label="${esc(ad)}" title="Shortları ${ac ? 'gizle' : 'göster'}">${OK_IKON}</button></div><div class="valt${ac ? '' : ' gizli'}">${S.map(v => shAltBtn(v, nit)).join('')}</div></div>`;
}
document.addEventListener('click', e => {
  const k = e.target.closest('[data-shkatla]'); if (!k) return;
  const id = k.dataset.shkatla, x = vbul(id); shGrup[id] = !shGrupAcik(id); shGrupKaydet();
  const ac = shGrupAcik(id), n = x ? shortlari(x).length : 0;
  document.querySelectorAll('[data-shkatla]').forEach(b => {
    if (b.dataset.shkatla !== id) return;
    b.setAttribute('aria-expanded', String(ac)); b.title = 'Shortları ' + (ac ? 'gizle' : 'göster'); if (x) b.setAttribute('aria-label', `${x.ad}: ${n} short, ${ac ? 'gizle' : 'göster'}`);
    const g = b.closest('.vgrup'), a = g && g.querySelector('.valt'); if (a) a.classList.toggle('gizli', !ac);
  });
});
shSayac();

// ---------- shortlar Long gibi (23 Kas, Marka Beyni 1.22) ----------''')

open('sablon.html', 'w', encoding='utf-8').write(s)
print('yama_shgrup tamam', len(s))
