#!/usr/bin/env python3
"""22 Kas gece yaması 3: üst barda Takvim (İnceleme, Marka, Takvim).

Murathan: "bide takvim ekle 3. bölüm olarak oraya takvimlendireceğiz", sonra "takvimi üst bara alalım maranın yanına".
Bütün videoların long ve shortları takvimde değil tepsisinden günlere sürüklenir (ya da seçilip güne tıklanır).
Yayın günü `takvim/<öğe id>` belgesine yazılır: {video, tur, gun, saat, zaman}; gun '' takvimden çıkarıldı demek.
Video ekranında short kartının altında ve Long rayının Yayın durağında gün görünür.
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
rep(".kirinti b{color:var(--ink);font-weight:600}",
r""".kirinti b{color:var(--ink);font-weight:600}
/* takvim: üst barın üçüncü ekranı */
.tkb{display:flex;align-items:center;gap:10px 16px;flex-wrap:wrap;margin-bottom:16px}
.sayfa .tkb h1{margin:0}
.tknav{margin-left:auto;display:flex;align-items:center;gap:8px}
.tknav .ar{min-width:128px;font-size:14px;font-weight:600;color:var(--ink2);text-align:center;font-variant-numeric:tabular-nums;white-space:nowrap}
.tkok{position:relative;width:32px;height:32px;padding:0;border:1px solid var(--c3);border-radius:16px;background:transparent;color:var(--ink2);display:grid;place-items:center}
.tkok:hover{border-color:var(--ink2);color:var(--ink)}
.tkok .ts{position:absolute;top:-7px;right:-7px;min-width:18px;height:18px;padding:0 5px;border-radius:9px;background:var(--ink);color:var(--bg);font-size:11px;font-weight:700;line-height:18px;text-align:center}
.tepsi{display:flex;flex-direction:column;gap:10px;padding:10px 12px 12px;border:1px dashed var(--c3);border-radius:8px;background:var(--yuz)}
.tepsi .tl{font-size:12px;color:var(--sol)}
.tepsi .tbos{font-size:13px;color:var(--sol)}
.tepsi.uzerinde{border-color:var(--ink2);background:var(--sec)}
.tgrup{display:grid;grid-template-columns:112px minmax(0,1fr);gap:8px;align-items:start}
.tgrup .tva{font-size:13px;font-weight:600;line-height:50px;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tks{display:flex;gap:8px;flex-wrap:wrap}
.tk{display:flex;align-items:center;gap:9px;height:50px;padding:0 12px 0 4px;border:1px solid var(--c2);border-radius:6px;background:var(--sec);font-size:13px;font-weight:600;cursor:grab}
.tk:hover{border-color:var(--c4)}
.tk[aria-pressed=true]{border-color:var(--kir);background:var(--kirK);color:var(--kir)}
.tkk{flex:none;display:block;border-radius:3px;background:#000 center/cover no-repeat;box-shadow:0 0 0 1px rgba(249,249,249,.06)}
.tkk.long{width:72px;height:40px}.tkk.short{width:23px;height:40px}
.tkipucu{display:flex;align-items:center;gap:10px;flex-wrap:wrap;min-height:30px;margin:10px 0 12px;font-size:13px;color:var(--sol)}
.tkipucu b{color:var(--kir);font-weight:600}
.tkg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px}
.tkh{padding:0 4px;font-size:12px;color:var(--sol)}
.tgun{display:flex;flex-direction:column;align-items:stretch;gap:4px;min-height:96px;padding:6px;border:1px solid var(--c1);border-radius:6px;background:var(--yuz)}
.tgun.gecmis{background:transparent}
.tno{align-self:flex-start;height:22px;min-width:22px;padding:0 4px;border:0;border-radius:11px;background:none;color:var(--ink2);font-size:12px;font-weight:600;line-height:22px;font-variant-numeric:tabular-nums;white-space:nowrap;cursor:default}
.tno .ay{margin-left:3px}
.tgun.gecmis .tno{color:var(--sis)}
.tgun.bugun{border-color:var(--c4)}
.tgun.bugun .tno{padding:0 8px;background:var(--ink);color:var(--bg)}
.tkg.sec .tgun{cursor:copy}.tkg.sec .tno{cursor:copy}
.tkg.sec .tgun:hover,.tgun.uzerinde{border-color:var(--ink2);border-style:dashed;background:var(--sec)}
.tkc{display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;gap:8px;width:100%;padding:3px 6px 3px 3px;border:1px solid var(--c2);border-radius:5px;background:var(--sec);text-align:left;cursor:grab}
.tkc:hover{border-color:var(--c4)}
.tkc .tkk.short{width:30px;height:53px}
.tkc.long{display:block;padding:3px}
.tkc.long .tkk{width:100%;height:auto;aspect-ratio:16/9}
.tkc.long>span:last-child{display:block;padding:5px 3px 1px}
.tkc b{display:block;font-size:12px;font-weight:600;line-height:1.25;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tkc small{display:block;font-size:11px;line-height:1.3;color:var(--sol);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tkc .vad{color:var(--ink2)}
.tkc.sende{border-color:var(--kirKc)}
.tkc.sende .dur{color:var(--kir)}
.tk.surukle,.tkc.surukle{opacity:.35}
.tkpop{position:fixed;z-index:31;width:min(296px,calc(100vw - 16px));padding:14px;border:1px solid var(--c2);border-radius:10px;background:var(--yuz);box-shadow:0 20px 60px rgba(0,0,0,.65)}
.tpb{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:12px;align-items:start}
.tpb .tkk.short{width:36px;height:64px}.tpb .tkk.long{width:80px;height:45px}
.tpb b{display:block;font-size:14px;line-height:1.3}
.tpb small{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;margin-top:2px;font-size:12px;line-height:1.35;color:var(--sol)}
.tpg{margin:12px 0 0;font-size:14px;font-weight:600}
.tpd{margin:2px 0 0;font-size:12px;font-weight:600;color:var(--sol)}.tpd.sende{color:var(--kir)}
.tpa{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:8px;margin-top:12px}
.tpa label{display:flex;flex-direction:column;gap:5px;font-size:12px;color:var(--sol)}
.tpa input{width:100%;height:36px;margin:0;padding:0 8px;border:1px solid var(--c3);border-radius:6px;background:var(--bg);color:var(--ink);font:inherit;font-size:13px}
.tpdug{display:flex;gap:8px;margin-top:12px}
.skart .sgun{display:block;margin-top:3px;font-size:12px;color:var(--sol)}
.sizg{align-items:start}
.ray small{margin-top:-4px;font-size:11px;font-weight:600;color:var(--ink2);white-space:nowrap}
body{background-repeat:no-repeat}""")

rep("@media (max-width:340px){.kutub .kisa{display:none}.kutub{padding-left:5px}}",
r"""@media (max-width:600px){.tknav{margin-left:0;width:100%;justify-content:space-between}.tknav .ar{min-width:0}.tgrup{grid-template-columns:minmax(0,1fr);gap:6px}.tgrup .tva{line-height:1.3}.tkg{gap:3px}.tkh{padding:0 1px;font-size:11px}.tgun{min-height:60px;padding:3px;gap:3px}.tno{height:18px;min-width:18px;padding:0 2px;font-size:11px;line-height:18px}.tgun.bugun .tno{padding:0 5px}.tno .ay{margin-left:2px;font-size:10px}.tkc,.tkc.long{display:flex;justify-content:center;padding:2px}.tkc>span:last-child,.tkc.long>span:last-child{display:none}.tkc .tkk.short{width:24px;height:43px}.tk{height:44px;padding-right:9px;font-size:12px}.tk .tkk.long{width:56px;height:31px}.tk .tkk.short{width:20px;height:35px}}
@media (max-width:340px){.kutub .kisa{display:none}.kutub{padding-left:5px}}""")

# ---------- HTML ----------
rep('<button data-ekran="inceleme">İnceleme</button><button data-ekran="marka">Marka</button></nav>',
    '<button data-ekran="inceleme">İnceleme</button><button data-ekran="marka">Marka</button><button data-ekran="takvim">Takvim</button></nav>')
rep('<div class="kpop gizli" id="kpop" role="dialog" aria-label="Claude\'a gidecekler"></div>',
    '<div class="kpop gizli" id="kpop" role="dialog" aria-label="Claude\'a gidecekler"></div>\n<div class="tkpop gizli" id="tkpop" role="dialog" aria-label="Yayın günü"></div>')
rep('<section class="ekran gizli" id="ek-marka" aria-label="Marka"><div class="sayfa genis">',
    '<section class="ekran gizli" id="ek-takvim" aria-label="Takvim"><div class="sayfa genis" id="takvimSayfa"></div></section>\n<section class="ekran gizli" id="ek-marka" aria-label="Marka"><div class="sayfa genis">')

# ---------- JS: koleksiyon ----------
rep("const KOL = ['notlar', 'kararlar', 'malzeme', 'onaylar', 'harita', 'kesim', 'ses', 'referanslar', 'tarz', 'yeni'];",
    "const KOL = ['notlar', 'kararlar', 'malzeme', 'onaylar', 'harita', 'kesim', 'ses', 'referanslar', 'tarz', 'yeni', 'takvim'];")
rep("  else if (kol === 'yeni') videolariYenile();\n  kutuCiz();",
    "  else if (kol === 'yeni') videolariYenile();\n  if (kol === 'takvim') tkYenile(); else if (takvimAcik()) takvimCiz();\n  kutuCiz();")
rep("function canliVideolar(docs) {\n  if (!docs.length) return;\n  VIDEOS_DB = birlestir(docs); videolariYenile();\n}",
    "function canliVideolar(docs) {\n  if (!docs.length) return;\n  VIDEOS_DB = birlestir(docs); videolariYenile();\n  if (takvimAcik()) takvimCiz();\n}")

# ---------- JS: video ekranında yayın günü ----------
rep("""  const ray = `<ol class="ray">${durakSira(x).map(([d, ad]) => { const st = durakDurum(x, d); return `<li class="${st}"><button data-gor="${d}" aria-label="${ad}: ${DURUM_AD[st]}"><i></i><span>${ad}</span></button></li>`; }).join('')}</ol>`;""",
    """  const yg = tkKayit(x.id);
  const ray = `<ol class="ray">${durakSira(x).map(([d, ad]) => { const st = durakDurum(x, d), gn = d === 'yayin' && yg ? gunKisa(yg.gun) : ''; return `<li class="${st}"><button data-gor="${d}" aria-label="${ad}: ${DURUM_AD[st]}${gn ? ', ' + gunUzun(yg.gun) : ''}"><i></i><span>${ad}</span>${gn ? `<small>${esc(gn)}</small>` : ''}</button></li>`; }).join('')}</ol>`;""")
rep("""<span class="no2">${esc(v.no || '')}</span></div><b>${esc(v.alt || v.ad)}</b></button>`;""",
    """<span class="no2">${esc(v.no || '')}</span></div><b>${esc(v.alt || v.ad)}</b>${tkKayit(v.id) ? `<small class="sgun">${esc(gunKisaG(tkKayit(v.id).gun))}</small>` : ''}</button>`;""")

# ---------- JS: takvim işlevleri ----------
rep("// ---------- durak bilgisi ve yol ----------",
r"""// ---------- takvim: bütün videoların long ve shortlarının yayın günü ----------
const AY_K = ['Oca', 'Şub', 'Mar', 'Nis', 'May', 'Haz', 'Tem', 'Ağu', 'Eyl', 'Eki', 'Kas', 'Ara'];
const AY_U = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık'];
const GN_K = ['Paz', 'Pzt', 'Sal', 'Çar', 'Per', 'Cum', 'Cmt'];
const GN_U = ['Pazar', 'Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi'];
const TK_HAFTA = 5, TK_ADIM = 4;
const SOL_OK = '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 3L5 8l5 5"/></svg>';
const SAG_OK = '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3l5 5-5 5"/></svg>';
let tkKaydir = 0, tkSecili = null, tkPop = null, tkSurukle = null;
const gunK = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
const gunD = k => { const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(k || '')); return m ? new Date(+m[1], +m[2] - 1, +m[3]) : null; };
const gunEkle = (d, n) => new Date(d.getFullYear(), d.getMonth(), d.getDate() + n);
const gunKisa = k => { const d = gunD(k); return d ? d.getDate() + ' ' + AY_K[d.getMonth()] : ''; };
const gunKisaG = k => { const d = gunD(k); return d ? d.getDate() + ' ' + AY_K[d.getMonth()] + ' ' + GN_K[d.getDay()] : ''; };
const gunUzun = k => { const d = gunD(k); return d ? d.getDate() + ' ' + AY_U[d.getMonth()] + ' ' + GN_U[d.getDay()] : ''; };
const bugunD = () => { const b = new Date(); return new Date(b.getFullYear(), b.getMonth(), b.getDate()); };
const haftaBasi = d => gunEkle(d, -((d.getDay() + 6) % 7));
function tkBas() { return gunEkle(haftaBasi(bugunD()), tkKaydir * 7); }
function tkOge(id) {
  const x = vbul(id); if (!x || x.yerel) return null;
  const ana = x.ana ? vbul(x.ana) : x;
  return { id: x.id, x, tur: x.ana ? 'short' : 'long', ana: ana ? ana.id : x.ana, video: ana || null, ad: x.ana ? 'Short ' + (x.no || '') : 'Long', alt: x.ana ? (x.alt || '') : '', resim: x.thumb || x.kapak || '' };
}
function tkOgeler(x) { return [x].concat(shortlari(x)).map(v => tkOge(v.id)).filter(Boolean); }
function tkKayit(id) { const t = bul('takvim', id); return t && gunD(t.gun) ? t : null; }
function tkDurum(o) {
  const x = o.x;
  if (o.tur === 'short') { const sd = ilkSende(x); return sd ? { y: SDUR[sd], sende: true } : { y: x.bitti ? 'Hazır' : "Claude'da" }; }
  const n = durakSira(x).filter(([d]) => durakDurum(x, d) === 'sende').length;
  return n ? { y: n + ' iş sende', sende: true } : { y: x.bitti ? 'Hazır' : x.taslak ? 'Claude bakacak' : "Claude'da" };
}
const tkResim = o => `<span class="tkk ${o.tur}"${o.resim ? ` style="background-image:url('${esc(o.resim)}')"` : ''}></span>`;
const takvimAcik = () => !$('#ek-takvim').classList.contains('gizli');
function takvimHtml() {
  const bas = tkBas(), son = gunEkle(bas, TK_HAFTA * 7 - 1), bk = gunK(bas), sk = gunK(son), bugun = gunK(bugunD());
  const sira = new Map(), gruplar = VIDEOS.filter(x => !x.ana && !x.yerel).map(x => ({ x, l: tkOgeler(x) }));
  gruplar.forEach(g => g.l.forEach(o => sira.set(o.id, sira.size)));
  const yerli = veri.takvim.filter(t => gunD(t.gun)).map(t => ({ t, o: tkOge(t.id) })).filter(r => r.o && sira.has(r.o.id));
  const once = yerli.filter(r => r.t.gun < bk).length, sonra = yerli.filter(r => r.t.gun > sk).length;
  const gunde = new Map();
  for (const r of yerli) { if (r.t.gun < bk || r.t.gun > sk) continue; if (!gunde.has(r.t.gun)) gunde.set(r.t.gun, []); gunde.get(r.t.gun).push(r); }
  const kart = r => {
    const o = r.o, ds = tkDurum(o), vad = o.video ? o.video.ad : '';
    const ust = o.tur === 'long' ? vad : o.ad, dur = (r.t.saat ? r.t.saat + ', ' : '') + ds.y;
    return `<button class="tkc ${o.tur}${ds.sende ? ' sende' : ''}" draggable="true" data-tko="${esc(o.id)}" aria-label="${esc(vad + ', ' + o.ad + ', ' + gunUzun(r.t.gun) + (r.t.saat ? ' ' + r.t.saat : '') + ', ' + ds.y)}">${tkResim(o)}<span><b>${esc(ust)}</b><small class="vad">${esc(o.tur === 'short' ? vad : 'Long')}</small><small class="dur">${esc(dur)}</small></span></button>`;
  };
  let hucre = ['Pzt', 'Sal', 'Çar', 'Per', 'Cum', 'Cmt', 'Paz'].map(g => `<span class="tkh" aria-hidden="true">${g}</span>`).join('');
  for (let i = 0; i < TK_HAFTA * 7; i++) {
    const d = gunEkle(bas, i), k = gunK(d), l = (gunde.get(k) || []).sort((a, b) => (a.t.saat || '99').localeCompare(b.t.saat || '99') || sira.get(a.o.id) - sira.get(b.o.id));
    const cls = 'tgun' + (k < bugun ? ' gecmis' : '') + (k === bugun ? ' bugun' : '');
    const ay = d.getDate() === 1 || i === 0 ? `<span class="ay">${AY_K[d.getMonth()]}</span>` : '';
    hucre += `<div class="${cls}" data-gun="${k}"><button class="tno" tabindex="${tkSecili ? 0 : -1}" aria-label="${esc(gunUzun(k))}${k === bugun ? ', bugün' : ''}">${d.getDate()}${ay}</button>${l.map(kart).join('')}</div>`;
  }
  const yil = son.getFullYear() !== bugunD().getFullYear() ? ' ' + son.getFullYear() : '';
  const aralik = gunKisa(bk) + ' – ' + gunKisa(sk) + yil;
  const tepsi = gruplar.map(g => { const t = g.l.filter(o => !tkKayit(o.id)); return t.length ? `<div class="tgrup"><span class="tva">${esc(g.x.ad)}</span><div class="tks">${t.map(o => `<button class="tk" draggable="true" data-tko="${esc(o.id)}" aria-pressed="${tkSecili === o.id}" aria-label="${esc(g.x.ad + ', ' + o.ad)}">${tkResim(o)}<span>${esc(o.ad)}</span></button>`).join('')}</div></div>` : ''; }).join('');
  const sc = tkSecili && tkOge(tkSecili);
  return `<div class="tkb"><h1>Takvim</h1><div class="tknav">` +
    `<button class="abas${tkKaydir ? '' : ' gizli'}" data-tk="bugun">Bugün</button>` +
    `<button class="tkok" data-tk="geri" aria-label="Önceki dört hafta${once ? ', ' + once + ' yayın' : ''}">${SOL_OK}${once ? `<span class="ts">${once}</span>` : ''}</button>` +
    `<span class="ar">${esc(aralik)}</span>` +
    `<button class="tkok" data-tk="ileri" aria-label="Sonraki dört hafta${sonra ? ', ' + sonra + ' yayın' : ''}">${SAG_OK}${sonra ? `<span class="ts">${sonra}</span>` : ''}</button></div></div>` +
    `<div class="tepsi" role="group" aria-label="Takvimde değil"><span class="tl">Takvimde değil</span>${tepsi || '<span class="tbos">Hepsi takvimde.</span>'}</div>` +
    `<p class="tkipucu" role="status">${sc ? `<span><b>${esc((sc.video ? sc.video.ad + ', ' : '') + sc.ad)}</b> seçili. Bir güne tıkla.</span><button class="d2 kucuk" data-tk="vazgec">Vazgeç</button>` : (tepsi ? 'Kartı bir güne sürükle ya da seçip güne tıkla. Saat vermek ya da çıkarmak için takvimdeki karta tıkla.' : 'Saat vermek, günü değiştirmek ya da çıkarmak için karta tıkla; sürükleyerek de taşıyabilirsin.')}</p>` +
    `<div class="tkg${tkSecili ? ' sec' : ''}">${hucre}</div>`;
}
function takvimCiz() { $('#takvimSayfa').innerHTML = takvimHtml(); }
function tkYenile() {
  if (G && G.tip === 'pipeline' && !$('#ek-inceleme').classList.contains('gizli')) pipeCiz();
  if (takvimAcik()) takvimCiz();
  if (!tkPop) return;
  if (!tkOge(tkPop)) { tkPopKapat(); return; }
  if (!$('#tkpop').contains(document.activeElement)) tkPopCiz();
  tkPopKonum(tkPopEl());
}
function tkGoster(gun) {
  const d = gunD(gun); if (!d) return;
  const bas = tkBas(), son = gunEkle(bas, TK_HAFTA * 7 - 1);
  if (d < bas || d > son) tkKaydir = Math.round((haftaBasi(d) - haftaBasi(bugunD())) / 864e5 / 7);
}
async function tkYaz(o, gun, saat) {
  if (gun) tkGoster(gun);
  return yaz('takvim', o.id, { video: o.ana, tur: o.tur, gun: gun || '', saat: saat || '', zaman: simdiISO() });
}
function tkKoy(id, gun) {
  const o = tkOge(id); if (!o) return;
  const t = bul('takvim', id) || {};
  if ((t.gun || '') === (gun || '')) { if (tkSecili) { tkSecili = null; takvimCiz(); } return; }
  tkSecili = null;
  return tkYaz(o, gun, t.saat || '');
}
const tkPopEl = () => tkPop ? ($$('#takvimSayfa .tkc').find(b => b.dataset.tko === tkPop) || null) : null;
function tkPopAc(id, el) { tkPop = id; tkPopCiz(); tkPopKonum(el); }
function tkPopKapat() { if (!tkPop) return; tkPop = null; $('#tkpop').classList.add('gizli'); }
function tkPopCiz() {
  const p = $('#tkpop'), o = tkPop && tkOge(tkPop);
  if (!o) { tkPop = null; p.classList.add('gizli'); return; }
  const t = bul('takvim', o.id) || {}, ds = tkDurum(o);
  p.innerHTML = `<div class="tpb">${tkResim(o)}<span><b>${esc((o.video ? o.video.ad + ', ' : '') + o.ad)}</b>${o.alt ? `<small>${esc(o.alt)}</small>` : ''}</span><button class="ib" data-tkp="kapat" aria-label="Kapat">${CARPI}</button></div>` +
    (gunD(t.gun) ? `<p class="tpg">${esc(gunUzun(t.gun))}${t.saat ? ', ' + esc(t.saat) : ''}</p>` : '') +
    `<p class="tpd${ds.sende ? ' sende' : ''}">${esc(ds.y)}</p>` +
    `<div class="tpa"><label>Gün<input type="date" id="tkGun" value="${esc(t.gun || '')}"></label><label>Saat<input type="time" id="tkSaat" value="${esc(t.saat || '')}"></label></div>` +
    `<div class="tpdug"><button class="d2 kucuk" data-tkp="ac">Aç</button>${tkKayit(o.id) ? '<button class="d2 kucuk" data-tkp="cikar">Takvimden çıkar</button>' : ''}</div>`;
  p.classList.remove('gizli');
}
function tkPopKonum(el) {
  const p = $('#tkpop'); if (!el || p.classList.contains('gizli')) return;
  const r = el.getBoundingClientRect(), w = p.offsetWidth || 296, h = p.offsetHeight || 250, W = window.innerWidth, H = window.innerHeight;
  let y = r.bottom + 6; if (y + h > H - 8) y = Math.max(8, r.top - h - 6);
  p.style.left = Math.round(Math.min(Math.max(8, r.left), W - w - 8)) + 'px'; p.style.top = Math.round(y) + 'px';
}
function tkAc(o) { if (!o) return; git('inceleme'); sec(o.x, o.tur === 'long' ? 'pipeline' : (ilkSende(o.x) || undefined)); }
function tkTikla(e) {
  const n = e.target.closest('[data-tk]');
  if (n) {
    const a = n.dataset.tk, eski = tkSecili;
    if (a === 'vazgec') tkSecili = null;
    else { tkKaydir = a === 'bugun' ? 0 : tkKaydir + (a === 'ileri' ? TK_ADIM : -TK_ADIM); tkPopKapat(); }
    takvimCiz();
    const f = a === 'vazgec' ? $$('#takvimSayfa .tk').find(x => x.dataset.tko === eski) : $('#takvimSayfa [data-tk="' + (a === 'bugun' ? 'ileri' : a) + '"]');
    if (f) f.focus();
    return;
  }
  const g = e.target.closest('[data-gun]');
  if (tkSecili && g) { tkKoy(tkSecili, g.dataset.gun); return; }
  const t = e.target.closest('.tk[data-tko]');
  if (t) { tkSecili = tkSecili === t.dataset.tko ? null : t.dataset.tko; tkPopKapat(); takvimCiz(); const b = $$('#takvimSayfa .tk').find(x => x.dataset.tko === t.dataset.tko); if (b) b.focus(); return; }
  const c = e.target.closest('.tkc[data-tko]');
  if (c) { if (tkPop === c.dataset.tko) tkPopKapat(); else tkPopAc(c.dataset.tko, c); }
}

// ---------- durak bilgisi ve yol ----------""")

# ---------- JS: Claude'a gidecek ----------
rep("const KUTU_KOL = ['notlar', 'onaylar', 'kararlar', 'malzeme', 'harita', 'kesim', 'ses', 'tarz', 'yeni', 'referanslar'];",
    "const KUTU_KOL = ['notlar', 'onaylar', 'kararlar', 'malzeme', 'harita', 'kesim', 'ses', 'tarz', 'yeni', 'referanslar', 'takvim'];")
rep("tarz: 'tarz seçimi', yeni: 'yeni video', referanslar: 'referans' };",
    "tarz: 'tarz seçimi', yeni: 'yeni video', referanslar: 'referans', takvim: 'yayın günü' };")
rep("  if (it.kol === 'tarz') return d.short;\n",
    "  if (it.kol === 'tarz') return d.short;\n  if (it.kol === 'takvim') return 'takvim';\n")
rep("  if (h === 'marka') return 'Marka';\n  if (h === 'tarz2')",
    "  if (h === 'marka') return 'Marka';\n  if (h === 'takvim') return 'Takvim';\n  if (h === 'tarz2')")
rep("  if (h === 'marka') { git('marka'); return; }\n",
    "  if (h === 'marka') { git('marka'); return; }\n  if (h === 'takvim') { git('takvim'); return; }\n")

# ---------- JS: olaylar ----------
rep("$('#kirinti').addEventListener('click', e => { const b = e.target.closest('[data-genel]'); if (b) sec(vbul(b.dataset.genel), 'pipeline'); });",
r"""$('#kirinti').addEventListener('click', e => { const b = e.target.closest('[data-genel]'); if (b) sec(vbul(b.dataset.genel), 'pipeline'); });
// takvim: tıklama ve sürükle bırak
const tkE = $('#ek-takvim');
tkE.addEventListener('click', tkTikla);
const tkHedef = e => e.target.closest && e.target.closest('#takvimSayfa [data-gun], #takvimSayfa .tepsi');
const tkIsikSil = () => $$('#takvimSayfa .uzerinde').forEach(x => x.classList.remove('uzerinde'));
tkE.addEventListener('dragstart', e => {
  const o = e.target.closest && e.target.closest('#takvimSayfa [data-tko]'); if (!o) return;
  tkSurukle = o.dataset.tko; tkPopKapat();
  if (e.dataTransfer) { e.dataTransfer.effectAllowed = 'move'; try { e.dataTransfer.setData('text/plain', tkSurukle); } catch (err) {} }
  o.classList.add('surukle');
});
tkE.addEventListener('dragend', () => { tkSurukle = null; tkIsikSil(); $$('#takvimSayfa .surukle').forEach(x => x.classList.remove('surukle')); });
tkE.addEventListener('dragover', e => {
  if (!tkSurukle) return; const h = tkHedef(e); if (!h) return;
  e.preventDefault(); if (e.dataTransfer) e.dataTransfer.dropEffect = 'move';
  if (!h.classList.contains('uzerinde')) { tkIsikSil(); h.classList.add('uzerinde'); }
});
tkE.addEventListener('dragleave', e => { const h = tkHedef(e); if (h && !h.contains(e.relatedTarget)) h.classList.remove('uzerinde'); });
tkE.addEventListener('drop', e => {
  const h = tkHedef(e), id = tkSurukle; if (!h || !id) return;
  e.preventDefault(); tkSurukle = null; tkIsikSil();
  tkKoy(id, h.dataset.gun || '');
});
window.addEventListener('scroll', () => { if (tkPop) tkPopKonum(tkPopEl()); }, { passive: true });
window.addEventListener('resize', () => { if (tkPop) tkPopKonum(tkPopEl()); });
$('#tkpop').addEventListener('click', e => {
  const b = e.target.closest('[data-tkp]'); if (!b) return;
  const a = b.dataset.tkp, id = tkPop, o = tkOge(id);
  if (a === 'kapat') { tkPopKapat(); const c = $$('#takvimSayfa .tkc').find(x => x.dataset.tko === id); if (c) c.focus(); }
  else if (a === 'cikar') { tkPopKapat(); tkKoy(id, ''); }
  else if (a === 'ac') { tkPopKapat(); tkAc(o); }
});
$('#tkpop').addEventListener('change', e => {
  const o = tkPop && tkOge(tkPop); if (!o) return;
  const t = bul('takvim', o.id) || {};
  if (e.target.id === 'tkGun') { const g = e.target.value || ''; if (g && !gunD(g)) return; tkYaz(o, g, t.saat || ''); }
  else if (e.target.id === 'tkSaat') { if (!gunD(t.gun)) return; tkYaz(o, t.gun, e.target.value || ''); }
});
document.addEventListener('click', e => { if (tkPop && !e.target.closest('#tkpop, .tkc')) tkPopKapat(); });""")

rep("""  if (e.key === 'Escape' && !$('#kpop').classList.contains('gizli')) { kpopAc(false); $('#kutuBtn').focus(); return; }""",
"""  if (e.key === 'Escape' && !$('#kpop').classList.contains('gizli')) { kpopAc(false); $('#kutuBtn').focus(); return; }
  if (e.key === 'Escape' && tkPop) { const id = tkPop; tkPopKapat(); const c = $$('#takvimSayfa .tkc').find(x => x.dataset.tko === id); if (c) c.focus(); return; }
  if (e.key === 'Escape' && tkSecili && takvimAcik()) { const id = tkSecili; tkSecili = null; takvimCiz(); const b = $$('#takvimSayfa .tk').find(x => x.dataset.tko === id); if (b) b.focus(); return; }""")

# ---------- JS: ekranlar ----------
rep("const EKRANLAR = ['inceleme', 'marka'];", "const EKRANLAR = ['inceleme', 'marka', 'takvim'];")
rep("  if (ad === 'inceleme') ciz();\n}",
    "  if (ad !== 'takvim') { tkPopKapat(); tkSecili = null; }\n  if (ad === 'takvim') takvimCiz();\n  if (ad === 'inceleme') { ciz(); if (G && G.tip === 'pipeline') pipeCiz(); }\n}")

# test kancası
rep("git: (id, d) => sec(vbul(id), d), hizli: () => hizli && { k: hizli.k } };",
    "git: (id, d) => sec(vbul(id), d), hizli: () => hizli && { k: hizli.k }, takvim: () => ({ kaydir: tkKaydir, secili: tkSecili, pop: tkPop }), ekran: ad => goster(ad) };")

open(P, 'w', encoding='utf-8').write(s)
print('sablon.html', len(s.encode('utf-8')), 'bayt')
