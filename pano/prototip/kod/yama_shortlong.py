#!/usr/bin/env python3
"""23 Kas yaması (Marka Beyni 1.22): shortlar Long gibi incelenir ve Shorts bölümünde açılır.
Murathan (23 Kas): "tamam da ben ayrı ayrı shorts editlenirken onu da long gibi incelemem lazım"; iki sorudan "Long'un ekranları
shortta da" ve "Shorts bölümünde" [K]; "sen yap burada". Düzen ve katman adları Claude'un [V].

- Shortun yolu Kesit → Tarz → Kareler → Pilot → Short → Yayın (`DURAK_S`); Kareler ve Yayın Long'un ekranları, shortun verisiyle.
- Short açılınca (Shorts bölümünden, video ekranındaki short kartından, "Claude'a gidecek"ten) İnceleme'nin ekranları Shorts
  bağlamında açılır: üst barda Shorts işaretli, solda uzun videolar ve altlarında shortları, hash `#short`. Shortun ilk ekranı
  Long'daki gibi genel bakış: 9:16 kapak videosu, durak rayı, sende olanlar, kesit aralığı, tarz, yayın günü.
- Konum satırı: <video> › Shorts › Short NN › <durak>; video ve Shorts Shorts bölümüne, Short NN genel bakışa götürür.
- İnceleme'ye geçince açık short varsa onun uzun videosu açılır.
Veri: shortlarda `duraklar.yayin`; Short 11'de `kareler`, `duraklar.kareler` ve `duraklar.short.serit` (veri_shorts.py).
Sıra: yama_shorts.py, yama_pgyukle.py'den sonra.
"""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(K, 'sablon.html')
s = open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:90])
    s = s.replace(old, new)


# ---------- CSS ----------
rep(".sbos-y{", """.sgb{grid-template-columns:auto minmax(0,1fr);gap:36px}
.lkart.dikey{width:auto;height:min(64vh,620px);aspect-ratio:9/16}
.sbilgi{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px 18px;margin:24px 0 0;font-size:13px}
.sbilgi div{display:contents}.sbilgi dt{color:var(--sol)}.sbilgi dd{margin:0;color:var(--ink2)}
.sbilgi .bag{padding:0;border:0;background:none;color:var(--ink);text-decoration:underline;text-underline-offset:3px}
.vid.shana{margin-top:10px}
.vid.shalt{grid-template-columns:28px minmax(0,1fr);padding:6px 8px 6px 22px}
.vid.shalt .k{width:28px;height:44px;background-size:cover}
.vid.shalt b{font-size:12px;font-weight:600}
#gKare.dikey .kizg{grid-template-columns:repeat(auto-fill,minmax(118px,1fr))}#gKare.dikey .kkv{aspect-ratio:9/16}
#gKare.dikey .kek{align-self:flex-start;flex:none;width:auto;height:min(58vh,560px);aspect-ratio:9/16;max-width:100%}#gKare.dikey .kzt{align-self:flex-start;width:min(100%,640px)}
@media (max-width:900px){.sgb{grid-template-columns:1fr}.lkart.dikey{height:56vh;margin:0 auto}}
.sbos-y{""")

# ---------- yol ----------
rep("const DURAK_S = [['kesit', 'Kesit'], ['tarz', 'Tarz'], ['pilot', 'Pilot'], ['short', 'Short']];",
    "const DURAK_S = [['kesit', 'Kesit'], ['tarz', 'Tarz'], ['kareler', 'Kareler'], ['pilot', 'Pilot'], ['short', 'Short'], ['yayin', 'Yayın']];")
rep("const SDUR = { kesit: 'Kesit seç', tarz: 'Tarz seç', pilot: 'Pilotu onayla', short: 'Onayla' };",
    "const SDUR = { kesit: 'Kesit seç', tarz: 'Tarz seç', kareler: 'Kareleri incele', pilot: 'Pilotu onayla', short: 'Onayla', yayin: 'Yayın' };")
rep("const pipeVar = x => !!x && !x.ana && !x.yerel;", "const pipeVar = x => !!x && !x.yerel;   // short da genel bakışla açılır (23 Kas)")
# BILGI: shortta Kareler ve Yayın'ın anlamı
i = s.index('const BILGI = {'); j = s.index('\n};\n', i) + 4
s = s[:j] + """const BILGI_S = {
  kareler: { o: 'Shortun sahneleri', c: 'Tarzın diliyle shortun sahnelerini kurar; her sahnenin duran karesini ve videodaki halini panoya koyar.', s: 'Sahnelere not bırakır, onaylarsın.', k: 'Kareler onaylanmadan pilot çizilmez.' },
  yayin: { o: 'Yayın ve izleyici tutma', c: 'Yayın günü Takvim\\'den; yayından sonra izleyici tutmayı okur, dersini çıkarır.', s: 'Yayınlarsın, tutma verisini bırakırsın.' },
};
const bilgi = (x, d) => (x && x.dikey && BILGI_S[d]) || BILGI[d] || {};
let shortMod = false;   // İnceleme'nin ekranları Shorts bölümünde (#short)
""" + s[j:]
rep("  if (!g) return BILGI[d].o;", "  if (!g) return bilgi(x, d).o;")
rep("return p.join(', ') || BILGI[d].o;", "return p.join(', ') || bilgi(x, d).o;")
rep("<small>${esc(BILGI[d].o)}</small>", "<small>${esc(bilgi(cur, d).o)}</small>")
rep("  const b = BILGI[gor] || {}, s = durakDurum(cur, gor);", "  const b = bilgi(cur, gor), s = durakDurum(cur, gor);")
rep("Shortlar bu yolun yanında ayrı yürür: Kesit, Tarz, Pilot, Short.", "Shortlar bu yolun yanında ayrı yürür: Kesit, Tarz, Kareler, Pilot, Short, Yayın.")

# ---------- short Shorts bölümünde ----------
rep("function sec(x, durak) {\n  if (!x) return;\n",
    "function sec(x, durak) {\n  if (!x) return;\n"
    "  { const ekr = location.hash.slice(1); if (x.ana && ekr !== 'short') git('short'); else if (!x.ana && !x.yerel && ekr === 'short') git('inceleme'); $('#gKare').classList.toggle('dikey', !!x.dikey); }\n")
rep("function liste() {\n  const vid = x => {", "function liste() {\n  if (shortMod) { shListeAgac(); return; }\n  const vid = x => {")
# ekranlar: goster baştan
i = s.index('function goster(ad) {'); j = s.index('\nfunction git(ad)', i)
eski = s[i:j]
for parca in ["for (const e of EKRANLAR) $('#ek-' + e).classList.toggle('gizli', e !== ad);", "if (ad === 'shorts') shCiz();", "if (ad === 'inceleme') { ciz(); if (G && G.tip === 'pipeline') pipeCiz(); }"]:
    assert parca in eski, parca
s = s[:i] + r"""function goster(ad) {
  if (!EKRANLAR.includes(ad)) ad = 'inceleme';
  const gr = ad === 'short' ? 'inceleme' : ad;   // short: İnceleme'nin ekranları Shorts bölümünde
  for (const e of EKRANLAR) if (e !== 'short') $('#ek-' + e).classList.toggle('gizli', e !== gr);
  const sk = ad === 'short' ? 'shorts' : ad;
  $$('.sek button').forEach(b => { if (b.dataset.ekran === sk) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current'); });
  if (gr !== 'inceleme') { if (!v.paused) v.pause(); if (!au.paused) au.pause(); if (!kv.paused) kv.pause(); }
  if (ad !== 'marka') $$('#izgara video').forEach(x => { if (!x.paused) x.pause(); });
  if (ad !== 'takvim') { tkPopKapat(); tkSecili = null; }
  if (ad === 'takvim') takvimCiz();
  if (ad === 'playground') pgCiz(); else $$('#pgSayfa video').forEach(x => { if (!x.paused) x.pause(); });
  if (ad === 'shorts') shCiz(); else if (!shv.paused) shv.pause();
  const sm = ad === 'short';
  if (sm !== shortMod) { shortMod = sm; $('#ek-inceleme').classList.toggle('shmod', sm); }
  if (ad === 'short' && !(cur && cur.ana)) { const s0 = shIlkShort(); if (s0) { sec(s0); return; } git('shorts'); return; }
  if (ad === 'inceleme' && cur && cur.ana) { const a = vbul(cur.ana); if (a) { sec(a, 'pipeline'); return; } }
  if (gr === 'inceleme') { liste(); kirintiCiz(); ciz(); if (G && G.tip === 'pipeline') pipeCiz(); }
}""" + s[j:]
rep("const EKRANLAR = ['inceleme', 'shorts', 'marka', 'takvim', 'playground'];",
    "const EKRANLAR = ['inceleme', 'shorts', 'short', 'marka', 'takvim', 'playground'];")
# konum satırı
i = s.index("  el.innerHTML = `<button data-genel=", s.index('function kirintiCiz()')); j = s.index("  el.classList.remove('gizli');\n}", i)
eski = s[i:j]
assert "(cur.ana ? `<span>Shorts</span>" in eski
s = s[:i] + r"""  const ok = '<span aria-hidden="true">›</span>';
  if (cur.ana) { el.innerHTML = `<button data-shgit="${esc(ana ? ana.id : '')}">${esc(ana ? ana.ad : '')}</button>${ok}<button data-shgit="${esc(ana ? ana.id : '')}">Shorts</button>${ok}<button data-shov="1">Short ${esc(cur.no || '')}</button>${ok}<b>${esc(DAD[gor] || gor)}</b>`; el.classList.remove('gizli'); return; }
""" + eski + s[j:]
rep("const b = e.target.closest('[data-genel]'); if (b) sec(vbul(b.dataset.genel), 'pipeline'); });",
    "const b = e.target.closest('[data-genel]'); if (b) { sec(vbul(b.dataset.genel), 'pipeline'); return; } if (e.target.closest('[data-shov]')) sec(cur, 'pipeline'); });")
# genel bakış: short için
rep("function pipeCiz() {\n  const x = cur, a = akisK(x), sh = shortlari(x), shS = sh.filter(sendeMi).length;",
    "function pipeCiz() {\n  if (cur && cur.ana) { shPipeCiz(); return; }\n  const x = cur, a = akisK(x), sh = shortlari(x), shS = sh.filter(sendeMi).length;")
# Shorts bölümü: solda shortlar da; shortu açınca Shorts bağlamında
rep("    return `<button class=\"vid\" data-shvid=\"${esc(x.id)}\" aria-current=\"${x.id === shVid}\">${th}<span><b>${esc(x.ad)}</b>${alt}</span></button>`;\n  }).join('');",
    "    return `<button class=\"vid\" data-shvid=\"${esc(x.id)}\" aria-current=\"${x.id === shVid}\">${th}<span><b>${esc(x.ad)}</b>${alt}</span></button>` + shortlari(x).map(v => shAltBtn(v, 'data-shac')).join('');\n  }).join('');")
rep("if (ac) { const v = vbul(ac.dataset.shac); if (v) { if (!shv.paused) shv.pause(); git('inceleme'); sec(v, ac.dataset.durak || undefined); } return; }",
    "if (ac) { const v = vbul(ac.dataset.shac); if (v) { if (!shv.paused) shv.pause(); sec(v, ac.dataset.durak || undefined); } return; }")
rep("sec(cur); markaCiz(); refCiz(); kutuCiz(); goster(location.hash.slice(1));",
    "sec(location.hash === '#short' && shIlkShort() ? shIlkShort() : cur); markaCiz(); refCiz(); kutuCiz(); goster(location.hash.slice(1));")
rep("window.__pano = { veri, yenile,", "window.__pano = { veri, yenile, mod: () => shortMod,")

rep("// ---------- ekranlar ----------", r"""// ---------- shortlar Long gibi (23 Kas, Marka Beyni 1.22) ----------
function shIlkShort() { const l = VIDEOS.filter(v => v.ana); return (shVid && l.find(v => v.ana === shVid)) || l[0] || null; }
function shAltBtn(v, nit) {
  const [k, a] = altYazi(v), th = v.thumb ? `<span class="k" style="background-image:url('${esc(v.thumb)}')"></span>` : `<span class="k no">${esc(v.no || '')}</span>`;
  return `<button class="vid shalt" ${nit}="${esc(v.id)}" aria-current="${!!cur && shortMod && v.id === cur.id}">${th}<span><b>Short ${esc(v.no || '')} · ${esc(v.alt || v.ad)}</b><span class="${k}">${esc(a)}</span></span></button>`;
}
function shListeAgac() {
  $('#liste').innerHTML = '<p class="lg">Shorts</p>' + shUzunlar().map(x => {
    const S = shortlari(x), n = shBekleyen(x);
    const th = x.thumb ? `<span class="k" style="background-image:url('${esc(x.thumb)}')"></span>` : `<span class="k no">${esc(String(x.ad || '?').slice(0, 1).toLocaleUpperCase('tr'))}</span>`;
    return `<button class="vid shana" data-shgit="${esc(x.id)}">${th}<span><b>${esc(x.ad)}</b><span class="${n ? 'sende' : ''}">${n ? n + ' aday seni bekliyor' : S.length + ' short'}</span></span></button>` + S.map(v => shAltBtn(v, 'data-id')).join('');
  }).join('');
}
function shPipeCiz() {
  const x = cur, ana = vbul(x.ana), a = akisK(x), sendeL = durakSira(x).filter(([d]) => durakDurum(x, d) === 'sende');
  const ag = x.duraklar && a && x.duraklar[a];
  const hedef = ag ? a : (ilkSende(x) || (x.duraklar ? Object.keys(x.duraklar)[0] : 'kesit'));
  const et = a ? (DAD[a] || a) + (ag && ag.surum && ag.tip !== 'ham' ? ' ' + ag.surum : '') : '';
  const kl = klipBul(x), kp = x.kapak || x.thumb || '';
  const g = x.duraklar && x.duraklar.kesit, kk = bul('kesit', x.id), b0 = kk ? kk.bas : g && g.bas, b1 = kk ? kk.son : g && g.son;
  const tz = x.duraklar && x.duraklar.tarz, tk = tz && (tz.secili || tz.oneri), tzAd = tk ? (SH_TARZ[tk] || tk) + (tz.secili ? '' : ' önerisi') : '';
  const yg = tkKayit(x.id);
  const ray = `<ol class="ray">${durakSira(x).map(([d, ad]) => { const st = durakDurum(x, d), gn = d === 'yayin' && yg && yg.gun ? gunKisa(yg.gun) : ''; return `<li class="${st}"><button data-gor="${d}" aria-label="${ad}: ${DURUM_AD[st]}${gn ? ', ' + gunUzun(yg.gun) : ''}"><i></i><span>${ad}</span>${gn ? `<small>${esc(gn)}</small>` : ''}</button></li>`; }).join('')}</ol>`;
  const eylem = sendeL.length
    ? `<ul class="eylemler">${sendeL.map(([d, ad]) => `<li><button class="eylem" data-gor="${d}"><span class="nk"></span><span><b>${ad}</b><small>${esc(durakDetay(x, d))}</small></span><span class="git2">${eylemAd(x, d)}</span></button></li>`).join('')}</ul>`
    : `<p class="bekbilgi">${x.bitti ? 'Bu short bitti.' : a ? "Şu an Claude'da: " + esc(DAD[a] || a) : ''}</p>`;
  const kart = `<button class="lkart dikey" data-ac="${esc(hedef)}" aria-label="${esc(et || 'Short')} aç">${kl ? `<video muted loop playsinline preload="none"${kp ? ` poster="${esc(kp)}"` : ''} src="${esc(kl)}"></video>` : (kp ? `<img src="${esc(kp)}" alt="">` : '')}${et ? `<span class="et2">${esc(et)}</span>` : ''}<span class="oy">${UC}</span></button>`;
  const bil = (ana ? `<div><dt>Uzun video</dt><dd><button class="bag" data-shgit="${esc(ana.id)}">${esc(ana.ad)}</button></dd></div>` : '') +
    (b0 != null && b1 != null ? `<div><dt>Kesit</dt><dd>${kisa(b0)}–${kisa(b1)} · ${shSn(b1 - b0)} sn</dd></div>` : '') +
    (tzAd ? `<div><dt>Tarz</dt><dd>${esc(tzAd)}</dd></div>` : '') +
    (yg && yg.gun ? `<div><dt>Yayın</dt><dd>${esc(gunUzun(yg.gun))}</dd></div>` : '');
  $('#gPipe').innerHTML = `<div class="gbas"><h2>Short ${esc(x.no || '')} · ${esc(x.alt || x.ad)}</h2>${x.sure ? `<span class="tc">${esc(x.sure)}</span>` : ''}</div>` +
    `<div class="gb sgb">${kart}<section class="bolum" aria-label="Shortun yolu"><h3>Yolu${sendeL.length ? `<span class="spill">${sendeL.length} sende</span>` : ''}</h3>${ray}${eylem}${bil ? `<dl class="sbilgi">${bil}</dl>` : ''}</section></div>`;
}

// ---------- ekranlar ----------""")

open(P, 'w', encoding='utf-8').write(s)
print('shortlar Long gibi yaması uygulandı:', len(s), 'bayt')
