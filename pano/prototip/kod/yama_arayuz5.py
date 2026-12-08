#!/usr/bin/env python3
"""2 Ara yaması 3 (arayüz 5): İnceleme'nin aşama sayfası yeni düzende (Murathan, 2 Ara: "solunda video ve aşamalar
olsun sağ kısımda da o aşamaya ait çalışma ve sağın altında da sohbet olsun"; "videoyu da küçült, sağa animasyonların
önizlemesi lazım"; tuvaldeki Asama-Sohbet ve Durak* ekranları, "al canlıya").
- Solda ağaç: bütün uzun videolar; seçili video açık, altında Genel bakış ve aşamaları, uzun videonun altında shortları
  (seçili short açık, aşamalarıyla). Durum işaretleri: Sende kırmızı, Claude'da gri, bitti onay işareti.
- Sağ üstte aşamanın başlığı (video adı, aşama, durum, sürüm, açıklama) ve onay düğmesi; altında solda aşamanın kendisi,
  sağda paneli. Önizleme, Video ve Short'ta oynatıcı yere sığacak kadar küçülür; sağ panelde eksik malzeme ve
  «Animasyonlar»: zaman çizgisindeki Berk dışı öğelerin kareleri, tıklayınca o an oynar, oynarken o anın karesi işaretli.
- Sağ altta sohbet: videonun notları (her aşamadan), Claude'un cevapları ve soruları (cevap kutusuyla), onaylar,
  duraktaki mesajı ve son bakışın özeti; altta not kutusu (bu an ya da genel, kareye çizim, dikte). Büyüt, küçült.
- Konum satırı gizli (yerini ağaç ve başlık aldı); üst barda Sıradaki düğmesi sıradaki işin adını yazar.
Notlar eskisi gibi `notlar` belgesine yazılır; Claude sohbette "devam" yazınca okur.
yama_script.py'den sonra, kur.py'den önce. Veri: kod/veri_arayuz5.py (Ajan v17'nin kareleri, `img`)."""
import os, re
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(K, 'sablon.html')
s = open(P, encoding='utf-8').read()
if 'duzen5' in s:
    raise SystemExit('yama_arayuz5 zaten uygulanmış')

def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:90])
    s = s.replace(old, new)

def kes(bas, son):
    """bas ile başlayıp son ile biten tek parçayı döndürür (son dahil)."""
    a = s.index(bas)
    b = s.index(son, a) + len(son)
    assert s.count(bas) == 1, bas[:80]
    return s[a:b]

# ---------- HTML ----------
rep("""<nav class="liste" id="liste" aria-label="Videolar"></nav>
<main class="orta" id="orta">
<nav class="kirinti gizli" id="kirinti" aria-label="Konum"></nav>
<div class="asm-bas gizli" id="asamaBas"></div>
""", """<nav class="liste" id="liste" aria-label="Videolar ve aşamalar"></nav>
<div class="sag5" id="sag5">
<div class="is5" id="is5">
<header class="bas5" id="bas5"><nav class="kirinti gizli" id="kirinti" aria-label="Konum"></nav><div class="asm-bas gizli" id="asamaBas"></div><div class="bas5-dug" id="bas5Dug"><button class="onay" id="onay" aria-pressed="false">Onayla</button></div></header>
<div class="gov5" id="gov5">
<main class="orta" id="orta">
""")
rep('<aside class="sag" aria-label="Seçimler">', '<aside class="sag" aria-label="Aşamanın paneli">')

eski = kes('<div id="eksik" style="display:flex;flex-direction:column;gap:16px"></div>\n<div id="notKutu">',
           '<button class="onay" id="onay" aria-pressed="false">Onayla</button>\n</aside>\n</div>')
dug = {k: re.search(r'<button class="ib[^"]*" id="%s".*?</button>' % k, eski, re.S).group(0) for k in ('silCiz', 'kalem', 'mik')}
GONDER = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg>'
rep(eski, f"""<h3 class="eks5-bas gizli" id="eksikBas"></h3>
<div id="eksik" style="display:flex;flex-direction:column;gap:16px"></div>
<section class="anim5 gizli" id="anim5" aria-label="Animasyonlar"></section>
</aside>
</div>
</div>
<section class="soh5" id="soh5" aria-label="Sohbet">
<div class="soh5-bas"><h2>Sohbet</h2><span class="soh5-bag" id="sohBag"></span><span class="soh5-ip">Yazdığın Claude'a gider; sohbette «devam» yazınca okur</span><button class="ib soh5-boy" id="sohBoy" aria-expanded="false" aria-label="Sohbeti büyüt"></button></div>
<div class="soh5-akis" id="sohAkis"><ol class="notlar soh5-l" id="notlar" aria-label="Notlar ve cevaplar"></ol></div>
<div id="notKutu" class="soh5-yaz">
<div class="kutu">
<span class="cps" role="group" aria-label="Not nereye"><button class="cp" id="notTc" aria-pressed="true" aria-label="Notu bu ana bağla">0:00</button><button class="cp" id="notGenel" aria-pressed="false">Genel</button></span>
<textarea id="notMetin" rows="1" placeholder="Not yaz" aria-label="Not"></textarea>
<span class="soh5-ara">{dug['silCiz']}{dug['kalem']}{dug['mik']}</span>
<button class="soh5-gon" id="gonder" aria-label="Notu gönder" title="Gönder (⌘↵)">{GONDER}</button>
</div>
<p class="uyari gizli" id="uyari">Notlar ve seçimler şu an kaydedilmiyor.</p>
</div>
</section>
</div>
</div>""")

# ---------- CSS ----------
CSS = r"""/* ---------- arayüz 5 (2 Ara): solda videolar ve aşamalar, sağ üstte aşamanın işi, sağ altta sohbet ---------- */
#ek-inceleme.asm,#ek-inceleme.asm.genis{grid-template-columns:272px minmax(0,1fr)}
#ek-inceleme.asm .liste{padding:16px 12px 14px;gap:2px}
#ek-inceleme.asm #kirinti{display:none!important}
#ek-inceleme.asm .oyn{max-height:none}
.sr5{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.ag-bas{margin:0 10px 8px;font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--sol)}
.ag-v{display:flex;align-items:flex-start;gap:10px;width:100%;padding:9px 10px;border:0;border-radius:10px;background:none;color:var(--ink);text-align:left}
.ag-v:hover{background:var(--yuz2)}
.ag-v[aria-expanded=true],.ag-v[aria-current=true]{background:var(--sec)}
.ag-v:disabled{opacity:1;cursor:default}
.ag-v .nk{flex:none;width:8px;height:8px;margin-top:7px;border-radius:50%;background:var(--sis)}
.ag-v .nk.sende{background:var(--kir)}
.ag-v .nk.claude{background:var(--sol)}
.ag-v .y{flex:1;min-width:0;display:flex;flex-direction:column;gap:1px}
.ag-v b{font-size:14px;font-weight:600;line-height:1.3}
.ag-v small{font-size:12px;line-height:1.35;color:var(--sol);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ag-v small.sende{color:var(--kir);font-weight:600}
.ag-v>svg{flex:none;margin-top:4px;color:var(--sis);transition:transform .15s}
.ag-v[aria-expanded=true]>svg{transform:rotate(90deg);color:var(--ink2)}
.ag-v.kisa{padding:6px 10px}
.ag-v.kisa b{font-size:13px}
.ag-ds{margin:2px 0 10px 14px;padding-left:10px;border-left:1px solid var(--c2);display:flex;flex-direction:column;gap:1px}
.ag-ds .ag-ds{margin:0 0 6px 12px;padding-left:8px}
.ag-d{display:flex;align-items:center;gap:10px;width:100%;min-height:38px;padding:0 10px;border:0;border-radius:8px;background:none;color:var(--sol);font-size:13px;text-align:left}
.ag-d:hover{background:var(--yuz2)}
.ag-d[aria-current=step]{background:var(--c2);color:var(--ink);font-weight:600}
.ag-d.sende,.ag-d.simdi{color:var(--ink)}
.ag-d.gecti,.ag-d.onay{color:var(--ink2)}
.ag-d i{flex:none;width:14px;height:14px;border:2px solid var(--c4);border-radius:50%;display:grid;place-items:center}
.ag-d.gecti i,.ag-d.onay i,.ag-d.gb i{border:0;color:var(--ink2)}
.ag-d.gb i{color:var(--sol)}
.ag-d.sende i{border-color:var(--kir)}
.ag-d.sende i::after,.ag-d.simdi i::after{content:'';width:6px;height:6px;border-radius:50%;background:var(--kir)}
.ag-d.simdi i{border-color:var(--sol)}
.ag-d.simdi i::after{background:var(--sol)}
.ag-d span{flex:1;min-width:0}
.ag-d small{flex:none;max-width:100px;font-size:12px;font-weight:400;color:var(--sol);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-variant-numeric:tabular-nums}
.ag-d:disabled{opacity:.5;cursor:default;background:none}
.ag-kb{margin:12px 0 4px 10px;font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--sol)}
.ag-yeni{flex:none;margin-top:10px;min-height:44px;border:1px dashed var(--c4);border-radius:10px;background:none;color:var(--ink2);font-size:14px}
.ag-yeni:hover{border-color:var(--sis);color:var(--ink)}
.ag-lej{margin-top:auto;padding:16px 10px 0;display:flex;flex-wrap:wrap;gap:14px;font-size:12px;color:var(--sol)}
.ag-lej span{display:flex;align-items:center;gap:6px}
.ag-lej i{width:8px;height:8px;border-radius:50%;background:var(--sis)}
.ag-lej i.sende{background:var(--kir)}
.ag-lej i.claude{background:var(--sol)}
.sag5{min-width:0;min-height:0;display:flex;flex-direction:column}
.is5{flex:1 1 0;min-height:0;display:flex;flex-direction:column}
.bas5{flex:none;display:flex;align-items:flex-start;gap:16px;padding:12px 24px 10px;border-bottom:1px solid var(--c1)}
.bas5 .asm-bas{flex:1;min-width:0;margin:0}
.bas5 .asm-bas h1{font-size:22px}
.bas5 .asm-bas h1 .on{font-weight:500;color:var(--sol)}
.bas5 .asm-bas p{margin:2px 0 0;font-size:13px;max-width:860px}
.bas5 .srm{display:inline-flex;align-items:center;height:24px;padding:0 10px;border:1px solid var(--c3);border-radius:12px;color:var(--ink2);font-size:12px;font-weight:600;white-space:nowrap}
.bas5-dug{flex:none;display:flex;align-items:center;gap:8px}
.bas5 .onay{margin:0;width:auto;min-height:44px;padding:0 22px;border-radius:22px;font-size:14px;white-space:nowrap}
#ek-inceleme.t-oyn .tas,#ek-inceleme.t-dik .tas{margin-top:10px;gap:10px}
#ek-inceleme.t-oyn .serit,#ek-inceleme.t-dik .serit{margin-top:12px}
.gov5{flex:1 1 0;min-height:0;display:grid;grid-template-columns:minmax(0,1fr) 360px}
.gov5>.orta,.gov5>.sag{min-height:0}
#ek-inceleme.genis .gov5{grid-template-columns:minmax(0,1fr)}
#ek-inceleme.t-oyn .gov5{grid-template-columns:minmax(360px,600px) minmax(320px,1fr)}
#ek-inceleme.t-dik .gov5{grid-template-columns:minmax(280px,440px) minmax(320px,1fr)}
.gov5 .orta{padding:14px 20px 16px}
.gov5 .sag{padding:16px 18px 20px;gap:14px}
#ek-inceleme.anim-var #asmIs{display:none!important}
.eks5-bas{margin:0 0 -4px;font-size:13px;font-weight:700;color:var(--ink2)}
.anim5{display:flex;flex-direction:column;gap:10px}
.anim5-bas{display:flex;align-items:baseline;justify-content:space-between;gap:8px}
.anim5-bas h3{margin:0;font-size:14px;font-weight:700}
.anim5-bas h3 span{font-weight:400;color:var(--sol)}
.anim5-bas small{font-size:12px;color:var(--sol)}
.anim5-iz{display:grid;grid-template-columns:repeat(auto-fill,minmax(118px,1fr));gap:12px 10px}
.anim5-iz.dikey{grid-template-columns:repeat(auto-fill,minmax(86px,1fr))}
.anim5-k{display:flex;flex-direction:column;gap:3px;min-width:0;padding:0;border:0;background:none;color:var(--ink);text-align:left}
.anim5-k .g{position:relative;display:block;width:100%;aspect-ratio:16/9;border-radius:7px;overflow:hidden;background:var(--yuz2);outline:2px solid transparent;outline-offset:2px}
.anim5-iz.dikey .anim5-k .g{aspect-ratio:9/16}
.anim5-k img{display:block;width:100%;height:100%;object-fit:cover}
.anim5-k .g em{position:absolute;left:8px;bottom:6px;font-style:normal;font-size:11px;color:var(--sol)}
.anim5-k b{font-size:12px;font-weight:600;line-height:1.3;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.anim5-k small{font-size:11.5px;color:var(--sol);font-variant-numeric:tabular-nums}
.anim5-k:hover .g{outline-color:var(--c4)}
.anim5-k.aktif .g{outline-color:var(--kir)}
.anim5-k.aktif small{color:var(--kir)}
.anim5-k:focus-visible{outline:none}
.anim5-k:focus-visible .g{outline-color:var(--ink)}
.soh5{--soh-h:min(240px,28vh);flex:none;height:var(--soh-h);display:flex;flex-direction:column;border-top:1px solid var(--c2);background:#0A0908}
.soh5.buyuk{--soh-h:min(520px,60vh)}
#ek-inceleme.yerel5 .soh5{display:none}
.soh5-bas{flex:none;display:flex;align-items:center;gap:12px;min-height:44px;padding:0 8px 0 24px;border-bottom:1px solid var(--c1)}
.soh5-bas h2{margin:0;font-size:14px;font-weight:700}
.soh5-bag{min-width:0;font-size:12px;color:var(--sol);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.soh5-ip{margin-left:auto;font-size:12px;color:var(--sis);white-space:nowrap}
.soh5-boy{flex:none;width:40px;height:40px;border:0}
.soh5-akis{flex:1 1 0;min-height:0;overflow-y:auto;padding:12px 24px 8px;display:flex;flex-direction:column}
.soh5-l{margin-top:auto!important;max-width:920px;gap:10px}
.soh5-l li{display:flex;align-items:flex-start;gap:10px;padding:0;border:0;flex-wrap:nowrap}
.soh5-l li.sen{justify-content:flex-end;align-items:center}
.soh5-l li.sen .git,.soh5-l li.sen .balon{flex:0 1 auto;max-width:min(560px,80%);display:flex;flex-direction:column;align-items:flex-start;gap:4px;padding:8px 14px;border-radius:14px 14px 4px 14px;background:var(--c1);color:var(--ink);font-size:14px;line-height:1.45;text-align:left}
.soh5-l li.sen .git:hover{background:var(--c2)}
.soh5-l .cipler{display:flex;flex-wrap:wrap;gap:6px}
.soh5-l li.sen small{font-size:11.5px;color:var(--sol);font-variant-numeric:tabular-nums}
.soh5-l li.sen .sil{flex:none;width:32px;height:32px;display:grid;place-items:center;border:0;border-radius:8px;background:none;color:var(--sis)}
.soh5-l li.sen .sil:hover{color:var(--ink2);background:var(--yuz2)}
.soh5-l li.claude .av{flex:none;width:26px;height:26px;border-radius:50%;background:var(--ink);color:var(--bg);font-size:12px;font-weight:800;display:grid;place-items:center}
.soh5-l li.claude .ic{min-width:0;max-width:min(640px,86%);display:flex;flex-direction:column;gap:4px;padding-top:2px;font-size:14px;line-height:1.5;color:var(--ink2)}
.soh5-l li.claude .ic p{margin:0}
.soh5-l li.claude .ic small{font-size:11.5px;color:var(--sol)}
.soh5-l li.claude.soru .ic p{color:var(--ink)}
.soh5-l li.gun{justify-content:center;padding:4px 0;font-size:12px;color:var(--sol)}
.soh5-l li.olay{align-items:center;gap:8px;font-size:12.5px;color:var(--sol)}
.soh5-l li.olay i{flex:none;width:20px;height:20px;border-radius:50%;background:var(--c1);color:var(--ink2);display:grid;place-items:center}
.soh5-l li.durum{justify-content:flex-end;margin-top:-6px;font-size:11.5px;color:var(--sis)}
.soh5-l li.bos{font-size:13px;color:var(--sol)}
.soh5-l .yanit{display:flex;gap:8px;margin-top:4px}
.soh5-l .yanit input{flex:1;min-width:0;height:38px;padding:0 12px;border:1px solid var(--c3);border-radius:10px;background:var(--bg);color:var(--ink);font:inherit;font-size:13.5px}
#ek-inceleme.asm .soh5 #notKutu{order:0;flex:none;padding:6px 24px 12px;border:0;border-radius:0;background:none}
#ek-inceleme.asm .soh5 #notKutu .kutu{max-width:920px;display:flex;align-items:flex-end;gap:8px;padding:6px 6px 6px 10px;border:1px solid var(--c4);border-radius:14px;background:var(--yuz)}
#ek-inceleme.asm .soh5 #notKutu .kutu:focus-within{border-color:var(--sis);box-shadow:0 0 0 1px var(--sis)}
.soh5-yaz .cps{flex:none;align-self:center}
.soh5-yaz textarea{flex:1;min-width:0;height:40px;min-height:40px;max-height:140px;padding:9px 4px;border:0;background:none;color:var(--ink);font:inherit;font-size:14px;line-height:1.5;resize:none}
.soh5-yaz textarea:focus-visible{outline:none}
.soh5-ara{flex:none;display:flex;gap:4px;align-self:center}
.soh5-gon{flex:none;width:40px;height:40px;padding:0;border:0;border-radius:11px;background:var(--ink);color:var(--bg);display:grid;place-items:center}
.soh5-gon:hover{background:#fff}
.soh5-yaz .uyari{margin:6px 0 0}
.sirab .uzun{max-width:300px;overflow:hidden;text-overflow:ellipsis}
@media (max-width:1180px){.gov5,#ek-inceleme.t-oyn .gov5,#ek-inceleme.t-dik .gov5{grid-template-columns:minmax(0,1fr) 300px}.soh5-ip{display:none}.sirab .uzun{max-width:200px}}
@media (max-width:900px){
#ek-inceleme.asm,#ek-inceleme.asm.genis{display:flex;flex-direction:column;height:auto}
#ek-inceleme.asm .liste{flex-direction:column;max-height:46vh;padding:14px 12px;border-right:0;border-bottom:1px solid var(--c1)}
.sag5,.is5{display:block}
.gov5,#ek-inceleme.t-oyn .gov5,#ek-inceleme.t-dik .gov5{display:block}
.gov5 .orta{padding:16px}
.gov5 .sag{border-left:0;border-top:1px solid var(--c1)}
.bas5{padding:14px 16px;flex-wrap:wrap}
.bas5 .asm-bas h1{font-size:21px}
.soh5,.soh5.buyuk{height:auto}
.soh5-akis{max-height:52vh;padding:12px 16px 8px}
.soh5-bas{padding-left:16px}
.soh5-boy{display:none}
#ek-inceleme.asm .soh5 #notKutu{padding:6px 16px 14px}
}
"""
rep('</style>\n<script type="application/json" id="claude-artifacts-manifest">',
    CSS + '</style>\n<script type="application/json" id="claude-artifacts-manifest">')

# ---------- JS: ağaç (asmSol'un yerine) ----------
eski = kes('// aşama sayfası: solda videonun kartı ve aşamaları\nfunction asmSol() {',
           "  if (e.target.closest('[data-asmgenel]') && gor !== 'pipeline') sec(cur, 'pipeline');\n});\n")
rep(eski, r"""// aşama sayfası (arayüz 5, 2 Ara): solda bütün videolar ağaç halinde; seçili video açık, altında aşamaları ve shortları
function agacDurak(x, d, ad) {
  const st = x.yerel ? (d === 'ham' ? 'sende' : 'sirada') : durakDurum(x, d), bu = !!cur && x.id === cur.id && d === gor;
  const g = !x.yerel && x.duraklar && x.duraklar[d], not = g && g.surum && !['ham', 'bilgi'].includes(g.tip) ? g.surum : '';
  return `<button class="ag-d ${st}" data-asmgor="${d}" data-asmvid="${esc(x.id)}" aria-current="${bu ? 'step' : 'false'}"${x.yerel && d !== 'ham' ? ' disabled' : ''}><i aria-hidden="true">${st === 'gecti' || st === 'onay' ? AG_OK : ''}</i><span>${esc(ad)}<span class="sr5">, ${DURUM_AD[st] || ''}</span></span>${not ? `<small>${esc(not)}</small>` : ''}</button>`;
}
function agacGenel(x) {
  if (!pipeVar(x)) return '';
  const bu = !!cur && x.id === cur.id && gor === 'pipeline';
  return `<button class="ag-d gb" data-asmgor="pipeline" data-asmvid="${esc(x.id)}" aria-current="${bu ? 'step' : 'false'}"><i aria-hidden="true">${AG_GB}</i><span>Genel bakış</span></button>`;
}
function agacSatir(x, acik) {
  const [k, a] = altYazi(x), nk = k === 'sende' ? 'sende' : x.bitti ? '' : 'claude', bu = !!cur && x.id === cur.id;
  const ad = x.ana ? 'Short ' + (x.no || '') : x.ad, alt = x.ana ? (x.alt || '') : a;
  return `<button class="ag-v${x.ana ? ' kisa' : ''}" data-agacv="${esc(x.id)}" aria-expanded="${acik}" aria-current="${bu}"><span class="nk ${nk}" aria-hidden="true"></span><span class="y"><b>${esc(ad)}</b>${alt ? `<small class="${x.ana ? '' : k}">${esc(alt)}</small>` : ''}${x.ana && k === 'sende' ? `<span class="sr5">, ${esc(a)}</span>` : ''}</span>${AG_OK_V}</button>`;
}
function asmSol() {
  const el = $('#liste'); if (!el) return;
  if (!agacKapali) agacKapali = new Set();
  const anaId = cur ? (cur.ana || cur.id) : null, anahtar = cur ? cur.id + '|' + gor : '';
  if (cur && anahtar !== agacSon) { agacKapali.delete(cur.id); if (cur.ana) agacKapali.delete(cur.ana); }
  let h = '<p class="ag-bas">Videolar</p>';
  if (cur && cur.yerel) h += `<button class="ag-v" aria-current="true" aria-expanded="true" disabled><span class="nk sende" aria-hidden="true"></span><span class="y"><b>Yeni video</b><small class="sende">Formu doldur</small></span></button><div class="ag-ds" role="group" aria-label="Yeni video: aşamalar">${durakSira(cur).map(([d, ad]) => agacDurak(cur, d, ad)).join('')}</div>`;
  h += VIDEOS.filter(x => !x.ana).map(x => {
    const acik = x.id === anaId && !agacKapali.has(x.id), satir = agacSatir(x, acik);
    if (!acik) return satir;
    let ic = agacGenel(x) + durakSira(x).map(([d, ad]) => agacDurak(x, d, ad)).join('');
    const S = shortlari(x);
    if (S.length) ic += `<p class="ag-kb">Shorts · ${S.length}</p>` + S.map(y => {
      const ac2 = !!cur && y.id === cur.id && !agacKapali.has(y.id);
      return agacSatir(y, ac2) + (ac2 ? `<div class="ag-ds" role="group" aria-label="Short ${esc(y.no || '')}: aşamalar">${agacGenel(y)}${durakSira(y).map(([d, ad]) => agacDurak(y, d, ad)).join('')}</div>` : '');
    }).join('');
    return satir + `<div class="ag-ds" role="group" aria-label="${esc(x.ad)}: aşamalar">${ic}</div>`;
  }).join('');
  h += '<button class="ag-yeni" id="yeniBtn">+ Yeni video</button>';
  h += `<div class="ag-lej" aria-hidden="true"><span><i class="sende"></i>Sende</span><span><i class="claude"></i>Claude'da</span><span><i></i>Bitti</span></div>`;
  el.innerHTML = h;
  if (anahtar !== agacSon) { agacSon = anahtar; const b = el.querySelector('[aria-current=step]'); if (b && !incGizli() && b.scrollIntoView) b.scrollIntoView({ block: 'nearest' }); }
}
$('#liste').addEventListener('click', e => {
  const g = e.target.closest('[data-asmgor]');
  if (g) {
    if (g.disabled) return;
    const id = g.dataset.asmvid, x = !id || (cur && id === cur.id) ? cur : vbul(id), d = g.dataset.asmgor;
    if (x && (x !== cur || d !== gor)) sec(x, d);
    return;
  }
  const r = e.target.closest('[data-agacv]'); if (!r) return;
  const x = vbul(r.dataset.agacv); if (!x) return;
  if (cur && (x.id === cur.id || x.id === cur.ana)) {   // açık videonun satırı: aç ya da kapa
    if (r.getAttribute('aria-expanded') === 'true') agacKapali.add(x.id); else agacKapali.delete(x.id);
    asmSol(); return;
  }
  sec(x, ilkSende(x) || undefined);
});
""")

rep("$('#asmDug').insertBefore($('#onay'), $('#asmGit'));", "// onay düğmesi aşamanın başlığında (#bas5Dug, arayüz 5)")

# başlık: video adı, aşama, durum, sürüm
eski = kes('function asmBasCiz() {', '\n}\n')
rep(eski, r"""function asmBasCiz() {
  const el = $('#asamaBas'), bas = $('#bas5'); if (!el) return;
  if (!G || !cur || G.tip === 'pipeline') { el.classList.add('gizli'); if (bas) bas.classList.add('gizli'); return; }
  if (bas) bas.classList.remove('gizli');
  const st = cur.yerel ? 'sende' : durakDurum(cur, gor), ad = gor === 'kesitler' ? 'Yeni kesit' : (DAD[gor] || gor);
  const rozet = gor === 'kesitler' ? '' : `<span class="asm-dur ${st}">${{ sende: 'Sende', onay: 'Onaylandı', simdi: "Claude'da", gecti: 'Bitti', sirada: 'Sırada' }[st]}</span>`;
  const on = cur.yerel ? 'Yeni video' : cur.ana ? 'Short ' + (cur.no || '') : cur.ad;
  const srm = G.surum && !['bilgi', 'ham', 'kesit'].includes(G.tip) ? `<span class="srm">${esc(G.surum)}</span>` : '';
  el.innerHTML = `<div class="s1"><h1><span class="on">${esc(on)} · </span>${esc(ad)}</h1>${rozet}${srm}</div><p>${esc(asmAcik(cur, gor, st))}</p>`;
  el.classList.remove('gizli');
}
""")

# ---------- JS: sohbet (notlar() eskiden yalnız bu aşamanın notlarını sağ sütunda listelerdi) ----------
rep("""function notlar() {
  if (!G) return;
  const bu = notlarBu(), eski = notlarEski();
  $('#notlar').innerHTML = bu.map(notSatir).join('') + (eski.length ? '<li class="ara">Önceki sürümdeki notların</li>' + eski.map(notSatir).join('') : '');
  isaretler();
}""", r"""// sohbet (arayüz 5): videonun bütün notları, Claude'un cevapları ve soruları, onaylar, duraktaki mesaj, son bakışın özeti
function sohClaude(ic, alt, sinif) { return `<li class="sm claude${sinif ? ' ' + sinif : ''}"><span class="av" aria-hidden="true">C</span><div class="ic"><span class="sr5">Claude: </span>${ic}${alt ? `<small>${alt}</small>` : ''}</div></li>`; }
function sohCip(n) {
  const c = [], g = durakG(cur, n.durak || gor);
  if (n.durak && n.durak !== gor) c.push(`<span class="chip gri">${esc(n.durak === 'pipeline' ? 'Genel bakış' : (DAD[n.durak] || n.durak))}</span>`);
  const ho2 = n.oge && cur.haritaMetin && cur.haritaMetin.ogeler.find(q => q.id === n.oge);
  const t = n.surum !== g.surumId && n.yeni && n.yeni.t != null ? n.yeni.t : n.t;
  c.push(ho2 ? `<span class="chip">${kisa(ho2.t0)}</span>` : n.genel || t == null ? '<span class="chip gri">Genel</span>' : `<span class="chip">${kisa(t)}</span>`);
  return c.join('');
}
function sohNot(n, son) {
  const g = durakG(cur, n.durak || gor), z = zd(n.zaman);
  const ciz = n.cizim ? ' <svg width="12" height="12" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-label="çizimli"><path d="M10.5 2.5l3 3L6 13H3v-3z"/></svg>' : '';
  const eskiS = n.surum && g.surumId && n.surum !== g.surumId && !['-', 'pipeline'].includes(g.surumId) ? 'önceki sürümde' : '';
  const alt = [eskiS, z ? SOH_SAAT(z) : ''].filter(Boolean).join(' · ');
  let h = `<li class="sm sen">${n.durum ? '' : `<button class="sil" data-sil="${esc(n.id)}" aria-label="Notu sil">${CARPI}</button>`}<button class="git" data-not="${esc(n.id)}"><span class="cipler">${sohCip(n)}</span><span class="m">${esc(n.metin || '')}${ciz}</span>${alt ? `<small>${alt}</small>` : ''}</button></li>`;
  (n.konusma || []).forEach(k => { h += sohClaude(`<p>${esc(k.soru)}</p>`, 'Sorum', 'soru') + `<li class="sm sen"><div class="balon">${esc(k.yanit)}</div></li>`; });
  if (n.durum === 'soru') {
    h += sohClaude(`<p>${esc(n.cevap || '')}</p>${n.yanit ? '' : YANIT(n.id)}`, 'Sorum var', 'soru');
    if (n.yanit) h += `<li class="sm sen"><div class="balon">${esc(n.yanit)}</div></li>` + (zd(n.yanitZaman) > son ? `<li class="sm durum">Cevabın Claude'a gidecek</li>` : '');
  } else if (n.durum === 'yapildi') h += sohClaude(`<p>Yapıldı${n.yeni && n.yeni.t != null ? ': ' + (n.yeni.surum ? esc(n.yeni.surum) + ', ' : '') + kisa(n.yeni.t) : ''}.${n.cevap ? ' ' + esc(n.cevap) : ''}</p>`);
  else if (n.durum === 'yapilmadi') h += sohClaude(`<p>Yapılmadı${n.cevap ? ': ' + esc(n.cevap) : '.'}</p>`);
  else if (n.durum === 'alindi') h += `<li class="sm durum">Claude aldı</li>`;
  else h += `<li class="sm durum">Claude'a gidecek</li>`;
  return h;
}
function notlar() {
  if (!G) return;
  const el = $('#notlar'), ak = $('#sohAkis'); if (!el) return;
  const x = cur;
  if (!x || x.yerel) { el.innerHTML = ''; isaretler(); return; }
  const son = KONTROL && KONTROL.son ? zd(KONTROL.son) : 0, L = [];
  for (const [d, g] of Object.entries(x.duraklar || {})) if (g && g.mesaj) L.push({ z: zd(x.guncellendi), tur: 'mesaj', d, g });
  for (const n of veri.notlar) if (n.video === x.id) L.push({ z: zd(n.zaman), tur: 'not', n });
  for (const o of veri.onaylar) if (o.video === x.id && o.zaman) L.push({ z: zd(o.zaman), tur: 'onay', o });
  if (KONTROL && KONTROL.son && KONTROL.ozet) L.push({ z: son, tur: 'ozet' });
  L.sort((a, b) => a.z - b.z);
  let h = '', gun = '';
  for (const it of L) {
    if (it.z) { const g = SOH_GUN(it.z); if (g !== gun) { gun = g; h += `<li class="sm gun"><span>${esc(g)}</span></li>`; } }
    if (it.tur === 'mesaj') h += sohClaude(`<p>${esc(it.g.mesaj)}</p>`, esc(DAD[it.d] || it.d));
    else if (it.tur === 'onay') {
      const o = it.o, d = o.durak || String(o.id).split('__')[1] || '', g = x.duraklar && x.duraklar[d];
      const sr = g && g.surum && g.surumId === o.surum && !['kesim', 'ham'].includes(g.tip) ? ', ' + g.surum : '';
      h += `<li class="sm olay"><i aria-hidden="true">${AG_OK}</i><span>${esc((DAD[d] || d) + sr)} onaylandı · ${SOH_SAAT(it.z)}</span></li>`;
    } else if (it.tur === 'ozet') h += sohClaude(`<p>${esc(KONTROL.ozet)}</p>`, 'Son bakışım · ' + esc(tarihYaz(KONTROL.son)));
    else h += sohNot(it.n, son);
  }
  const altta = !ak || ak.scrollHeight - ak.scrollTop - ak.clientHeight < 120;
  el.innerHTML = h || `<li class="sm bos">Bu videoda henüz mesaj yok. Notunu aşağıya yaz; Claude sohbette «devam» yazınca okur.</li>`;
  if (ak && (altta || sohSon !== x.id)) ak.scrollTop = ak.scrollHeight;
  sohSon = x.id;
  isaretler();
}""")

# sohbette başka aşamanın notuna basınca önce o aşama
rep("""  const n = bul('notlar', g.dataset.not); if (n && n.oge && G.tip === 'harita') { if (hSecili !== n.oge) hSec(n.oge); return; }""",
    """  const n = bul('notlar', g.dataset.not); if (!n) return;
  if (n.durak && n.durak !== gor && cur && !cur.yerel) {   // sohbette başka aşamanın notu: önce o aşama (arayüz 5)
    const d = n.durak; if (d === 'pipeline' || d === 'kesitler' || durakSira(cur).some(([k]) => k === d)) sec(cur, d); else return;
  }
  if (n.oge && G.tip === 'harita') { if (hSecili !== n.oge) hSec(n.oge); return; }""")

# ---------- JS: çağrılar ----------
rep("  liste(); akis(); eksik(); haritaSag(); notlar(); onay(); notAnCiz(); ciz(); guncelle();\n}",
    "  liste(); akis(); eksik(); haritaSag(); notlar(); onay(); notAnCiz(); ciz(); guncelle(); duzen5();\n}")
rep("  if (gr === 'inceleme') { liste(); kirintiCiz(); ciz(); if (G && G.tip === 'pipeline') pipeCiz(); asmCiz(); }",
    "  if (gr === 'inceleme') { liste(); kirintiCiz(); ciz(); if (G && G.tip === 'pipeline') pipeCiz(); asmCiz(); duzen5(); }")
rep("  baslikYaz(); liste(); akis(); eksik(); onay();\n  if (G.tip === 'tarz') tarzCiz(); else gorunumYenile();",
    "  baslikYaz(); liste(); akis(); eksik(); onay(); notlar();\n  if (G.tip === 'tarz') tarzCiz(); else gorunumYenile();")
rep("else if (kol === 'onaylar') { onay(); akis(); liste(); baslikYaz();",
    "else if (kol === 'onaylar') { onay(); akis(); liste(); baslikYaz(); notlar();")
rep("  if (G && G.serit) seritBas(t);\n", "  if (G && G.serit) { seritBas(t); animAktif(t); }\n")
rep("  const i = siraSimdi(L); b.title = n ? 'Sıradaki: ' + L[(i + 1) % L.length].ad : 'Sende bekleyen iş yok';",
    "  const i = siraSimdi(L); b.title = n ? 'Sıradaki: ' + L[(i + 1) % L.length].ad : 'Sende bekleyen iş yok';\n"
    "  { const u = b.querySelector('.uzun'); if (u) u.textContent = n ? 'Sıradaki: ' + L[(i + 1) % L.length].ad : 'Sıradaki'; }   // arayüz 5")
rep("db.collection('pano').onSnapshot(s => { KONTROL = al(s).find(x => x.id === 'kontrol') || null; kontrolGeldi = true; kutuCiz(); }, () => {});",
    "db.collection('pano').onSnapshot(s => { KONTROL = al(s).find(x => x.id === 'kontrol') || null; kontrolGeldi = true; kutuCiz(); if (G) notlar(); }, () => {});")
rep("kontrol: k => { KONTROL = k; kontrolGeldi = true; kutuCiz(); }", "kontrol: k => { KONTROL = k; kontrolGeldi = true; kutuCiz(); if (G) notlar(); }")
rep("dk2.onPartial(({ text }) => { metin.value = taban + text; });", "dk2.onPartial(({ text }) => { metin.value = taban + text; sohUzat(); });")
rep("dk2.onFinal(({ text }) => { taban = (taban + text).replace(/\\s*$/, ' '); metin.value = taban; });",
    "dk2.onFinal(({ text }) => { taban = (taban + text).replace(/\\s*$/, ' '); metin.value = taban; sohUzat(); });")

# ---------- JS: düzen, oynatıcının boyu, animasyon kareleri, sohbetin boyu ----------
rep("window.__pano = { veri, yenile,", r"""// ---------- arayüz 5 (2 Ara): düzen, oynatıcının boyu, animasyon kareleri, sohbetin boyu ----------
var agacKapali, agacSon = '', sohSon = '', animL = [], animAkt = -1, sohBuyuk = false;
var AG_OK = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>';
var AG_OK_V = '<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M4.5 2.5L8 6l-3.5 3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
var AG_GB = '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="2" y="2" width="5" height="5" rx="1"/><rect x="9" y="2" width="5" height="5" rx="1"/><rect x="2" y="9" width="5" height="5" rx="1"/><rect x="9" y="9" width="5" height="5" rx="1"/></svg>';
var SOH_YUKARI = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 15l6-6 6 6"/></svg>';
var SOH_ASAGI = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>';
function SOH_GUN(z) { return new Date(z).toLocaleDateString('tr-TR', { day: 'numeric', month: 'short' }); }
function SOH_SAAT(z) { return new Date(z).toLocaleTimeString('tr-TR', { hour: '2-digit', minute: '2-digit' }); }
function duzen5() {
  const e = $('#ek-inceleme'); if (!e || !G || !cur) return;
  const o5 = G.tip === 'oynatici';
  e.classList.toggle('t-oyn', o5 && !cur.dikey);
  e.classList.toggle('t-dik', o5 && !!cur.dikey);
  e.classList.toggle('yerel5', !!cur.yerel);
  const b = $('#sohBag'); if (b) b.textContent = cur.yerel ? '' : `${cur.ana ? 'Short ' + (cur.no || '') : cur.ad} · ${gor === 'pipeline' ? 'Genel bakış' : (DAD[gor] || gor)}`;
  const n = ['oynatici', 'ham', 'yayin'].includes(G.tip) ? (G.eksik || []).length : 0, eb = $('#eksikBas');
  if (eb) { eb.textContent = n ? `Eksik malzeme · ${n}` : ''; eb.classList.toggle('gizli', !n); }
  animCiz(); siraSay(); requestAnimationFrame(oynSigdir);
}
// oynatıcı aşamanın sol sütununa sığar: katmanlar ve düğmeler görünür kalır (dar ekranda eski boy)
function oynSigdir() {
  if (!G || G.tip !== 'oynatici' || !cur || incGizli()) return;
  const o = $('#orta'), go = $('#gOyn'); if (!o || !go || go.classList.contains('gizli')) return;
  if (matchMedia('(max-width:900px)').matches) { if (cur.dikey) { oyn.style.height = 'min(56vh, 620px)'; oyn.style.width = 'auto'; } else { oyn.style.width = '100%'; oyn.style.height = ''; } return; }
  const cs = getComputedStyle(o), H = o.clientHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom), W = o.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
  if (H <= 0 || W <= 0) return;
  let diger = 0;
  for (const c of go.children) { if (c === oyn) continue; const st = getComputedStyle(c); if (st.display === 'none') continue; diger += c.offsetHeight + parseFloat(st.marginTop) + parseFloat(st.marginBottom); }
  const h = Math.max(cur.dikey ? 260 : 180, H - diger - 2);
  if (cur.dikey) { oyn.style.height = Math.min(h, 680, W * 16 / 9) + 'px'; oyn.style.width = 'auto'; }
  else { oyn.style.width = Math.max(240, Math.min(W, h * 16 / 9)) + 'px'; oyn.style.height = ''; }
}
if (window.ResizeObserver) new ResizeObserver(() => oynSigdir()).observe($('#orta'));
window.addEventListener('resize', () => requestAnimationFrame(oynSigdir));
// Animasyonlar: zaman çizgisinde Berk dışındaki öğeler (shortta altyazı hariç), karesiyle; aynı kare bir kez
function animOgeler() {
  if (!G || G.tip !== 'oynatici' || !G.serit || !cur) return [];
  const disla = new Set(['berk', 'zoom', 'efekt', 'ses']); if (cur.dikey) disla.add('alt');
  const L = [], gorulen = new Set();
  (G.serit.katmanlar || []).forEach(k => {
    if (disla.has(k.id)) return;
    (k.ogeler || []).forEach((o, i) => {
      const kr = o.kare && cur.kareler ? cur.kareler.find(q => q.id === o.kare) : null, img = o.img || (kr && kr.kare) || '';
      if (o.tur === 'berk' && !img) return;
      if (o.kare) { if (gorulen.has(o.kare)) return; gorulen.add(o.kare); }
      L.push({ k: k.id, i, a: o.a, b: o.b, ad: o.ad, tur: o.tur, img });
    });
  });
  return L.sort((p, q) => p.a - q.a);
}
function animCiz() {
  const el = $('#anim5'), e = $('#ek-inceleme'); if (!el || !e) return;
  animL = animOgeler(); animAkt = -1;
  e.classList.toggle('anim-var', animL.length > 0);
  if (!animL.length) { el.classList.add('gizli'); el.innerHTML = ''; return; }
  el.classList.remove('gizli');
  el.innerHTML = `<div class="anim5-bas"><h3>Animasyonlar <span>· ${animL.length}</span></h3><small>Tıklayınca o an oynar</small></div>` +
    `<div class="anim5-iz${cur.dikey ? ' dikey' : ''}">${animL.map((o, j) => `<button class="anim5-k" data-anim="${j}" aria-label="${esc(o.ad)}, ${kisa(o.a)}"><span class="g">${o.img ? `<img src="${esc(o.img)}" alt="" loading="lazy" decoding="async">` : `<em>${esc(SRT_TUR[o.tur] || '')}</em>`}</span><b>${esc(o.ad)}</b><small>${kisa(o.a)} · ${esc(SRT_TUR[o.tur] || o.tur || '')}</small></button>`).join('')}</div>`;
  animAktif(v.currentTime || 0);
}
function animAktif(t) {
  if (!animL || !animL.length) return;
  let j = -1;
  for (let q = 0; q < animL.length; q++) { const o = animL[q]; if (o.a > t) break; if (t < o.b) j = q; }
  if (j === animAkt) return;
  const el = $('#anim5'); if (!el) return;
  const eski = el.querySelector('.anim5-k.aktif'); if (eski) eski.classList.remove('aktif');
  animAkt = j; if (j < 0) return;
  const b = el.querySelector(`[data-anim="${j}"]`); if (!b) return;
  b.classList.add('aktif');
  if (!v.paused && !el.matches(':hover') && !el.contains(document.activeElement) && b.scrollIntoView) b.scrollIntoView({ block: 'nearest' });
}
$('#anim5').addEventListener('click', e => {
  const b = e.target.closest('[data-anim]'); if (!b) return;
  const o = animL[+b.dataset.anim]; if (!o) return;
  srtSecili = { k: o.k, i: o.i }; v.currentTime = o.a; gosterilen = null;
  if (G && G.serit) seritCiz(); ciz(); guncelle(); animAkt = -2; animAktif(o.a);
  v.play().catch(() => {});
});
// sohbetin boyu ve not kutusunun yüksekliği
function sohBoyKur(b) {
  const s5 = $('#soh5'), k = $('#sohBoy'); if (!s5 || !k) return;
  s5.classList.toggle('buyuk', b); k.setAttribute('aria-expanded', String(b)); k.setAttribute('aria-label', b ? 'Sohbeti küçült' : 'Sohbeti büyüt'); k.innerHTML = b ? SOH_ASAGI : SOH_YUKARI;
  requestAnimationFrame(oynSigdir);
}
function sohUzat() { const t = $('#notMetin'); if (!t) return; t.style.height = 'auto'; t.style.height = Math.min(140, Math.max(40, t.scrollHeight)) + 'px'; }
try { sohBuyuk = localStorage.getItem('cos.sohbet') === 'buyuk'; } catch (e) {}
sohBoyKur(sohBuyuk);
$('#sohBoy').addEventListener('click', () => { sohBuyuk = !sohBuyuk; sohBoyKur(sohBuyuk); try { localStorage.setItem('cos.sohbet', sohBuyuk ? 'buyuk' : 'kucuk'); } catch (e) {} });
$('#notMetin').addEventListener('input', sohUzat);
$('#notMetin').addEventListener('keydown', e => { if (e.key === 'Enter' && (e.metaKey || e.ctrlKey)) setTimeout(sohUzat, 0); });
$('#gonder').addEventListener('click', () => setTimeout(sohUzat, 0));

window.__pano = { veri, yenile,""")
rep("window.__pano.asm = ", r"""window.__pano.arayuz5 = () => ({ agac: $$('#liste .ag-v').map(b => b.querySelector('b').textContent + (b.getAttribute('aria-expanded') === 'true' ? ' (açık)' : '')),
  durak: $$('#liste .ag-d').map(b => b.dataset.asmvid + ':' + b.dataset.asmgor + (b.getAttribute('aria-current') === 'step' ? '*' : '')),
  anim: animL.length, animAkt, sohbet: $$('#notlar > li').length, buyuk: $('#soh5').classList.contains('buyuk'), duzen: ['t-oyn', 't-dik', 'anim-var', 'genis', 'yerel5'].filter(c => $('#ek-inceleme').classList.contains(c)),
  oyn: [oyn.offsetWidth, oyn.offsetHeight], onay: $('#onay').classList.contains('gizli') ? null : $('#onay').textContent, sira: ($('#siraBtn .uzun') || {}).textContent });
window.__pano.asm = """)

open(P, 'w', encoding='utf-8').write(s)
print('yama_arayuz5 uygulandı')
