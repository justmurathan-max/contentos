#!/usr/bin/env python3
"""30 Kas 2026: Shorts bölümünün sağında Instagram profil önizlemesi.
Murathan: "shorts kısmına instagram profili gibi bir tasarım istiyorum sağda. haftalık shortsları planladığımda
cuma gününe bastığımda insta profilde nasıl görüneceğini görmem lazım ona göre kapak fotoğrafı yapacağım".

Haftanın günleri (takvimdeki shortlar), seçili günün profili (en yeni başta, 3:4 ızgara; Reels sekmesi 9:16),
kapak yükleme (kapak/<short>), profilde görünen kısmın ayarı (y), profil bilgileri ve profildeki eski gönderiler
(instagram/profil, instagram/onceki).
Sıra: yama_pano, yama_kaydet, yama_ses_ekran, yama_mac, yama_insta, kur."""
import os

K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(K, 'sablon.html')
s = open(P, encoding='utf-8').read()
assert 'id="shIg"' not in s, 'yama_insta zaten uygulanmış'


def degis(eski, yeni, n=1):
    global s
    assert s.count(eski) == n, (eski[:90], s.count(eski))
    s = s.replace(eski, yeni)


CSS = r'''
/* Instagram önizlemesi (30 Kas): Shorts bölümünün sağında */
.sh.ig{grid-template-columns:220px minmax(0,1fr) clamp(330px,26vw,400px)}
.sh.igk{grid-template-columns:220px minmax(0,1fr) 46px}
@media (max-width:1700px){.sh.ig .sh-govde{grid-template-columns:minmax(230px,300px) minmax(0,1fr)}.sh.ig .sh-oynk{grid-column:2;grid-row:1}.sh.ig .sh-ayr{grid-column:1/-1}.sh.ig .sh-govde.lk{grid-template-columns:auto minmax(0,1fr)}.sh.ig .sh-govde.lk .sh-oynk{grid-column:1;grid-row:1}.sh.ig .sh-govde.lk .sh-ayr{grid-column:2}}
@media (max-width:1250px) and (min-width:1101px){.sh.ig .sh-govde,.sh.ig .sh-govde.lk{grid-template-columns:minmax(0,1fr)}.sh.ig .sh-oynk,.sh.ig .sh-ayr,.sh.ig .sh-govde.lk .sh-oynk,.sh.ig .sh-govde.lk .sh-ayr{grid-column:auto;grid-row:auto}}
.sh-ig{min-width:0;border-left:1px solid var(--c1);background:var(--yuz);overflow:auto;padding:14px 16px 36px;display:flex;flex-direction:column;gap:12px;scrollbar-width:thin}
.sh.igk .sh-ig{padding:10px 5px;align-items:center;overflow:hidden}
.ig-ac{display:flex;flex-direction:column;align-items:center;gap:10px;width:36px;padding:10px 0;border:1px solid var(--c2);border-radius:10px;background:var(--yuz2);color:var(--ink2)}
.ig-ac span{writing-mode:vertical-rl;transform:rotate(180deg);font-size:12px;font-weight:600;letter-spacing:.04em}
.ig-ac:hover{border-color:var(--c4);color:var(--ink)}
.ig-ust{display:flex;align-items:center;gap:8px;min-height:30px}
.ig-ust h3{margin:0;font-size:11.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--sol)}
.ig-ust .ig-sag{margin-left:auto;display:flex;align-items:center;gap:2px}
.ig-ib{width:28px;height:28px;display:grid;place-items:center;padding:0;border:0;border-radius:6px;background:none;color:var(--sol)}
.ig-ib:hover{background:var(--c2);color:var(--ink)}
.ig-ib[aria-pressed=true]{color:var(--kir);background:var(--kirK)}
.ig-ar{min-width:92px;text-align:center;font-size:12.5px;color:var(--ink2);font-variant-numeric:tabular-nums;white-space:nowrap}
.ig-bugun{height:24px;margin-right:4px;padding:0 9px;border:1px solid var(--c3);border-radius:12px;background:none;font-size:11.5px;color:var(--ink2);white-space:nowrap}
.ig-hafta{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:3px}
.ig-g{position:relative;display:flex;flex-direction:column;align-items:center;gap:4px;min-width:0;padding:6px 0 7px;border:1px solid transparent;border-radius:8px;background:none;color:var(--ink2)}
.ig-g:hover{background:var(--yuz2)}
.ig-g .gn{font-size:10.5px;color:var(--sol)}
.ig-g .no{font-size:14px;font-weight:700;line-height:1;font-variant-numeric:tabular-nums}
.ig-g.bugun .no{color:var(--kir)}
.ig-g.gecmis{opacity:.5}
.ig-g .ig-kk{position:relative;width:min(30px,80%);aspect-ratio:3/4;border-radius:3px;background:#1c1b19 50% 50%/cover no-repeat}
.ig-g .ig-kk.ig-bos{background:none;border:1px dashed var(--c3)}
.ig-g .ig-kk i{position:absolute;right:-5px;bottom:-5px;min-width:15px;height:15px;padding:0 3px;border-radius:8px;background:var(--ink);color:#111;font-size:10px;font-style:normal;font-weight:700;line-height:15px;text-align:center}
.ig-g .ek{position:absolute;top:6px;right:5px;width:6px;height:6px;border-radius:50%;background:var(--kir)}
.ig-g[aria-pressed=true]{border-color:var(--kir);background:var(--kirK);opacity:1}
.ig-g:focus-visible{outline:2px solid var(--ink);outline-offset:1px}
.ig-ozet{display:flex;align-items:baseline;gap:8px;margin:-2px 2px 0;font-size:12px;color:var(--sol)}
.ig-ozet b{font-weight:600;color:var(--kir)}
.ig-ozet .ig-ne{margin-left:auto;color:var(--ink2);white-space:nowrap}
.ig-mesaj{margin:0;padding:8px 10px;border-radius:8px;background:var(--sec);font-size:12.5px;color:var(--ink2)}
.ig-link{border:0;padding:0;background:none;color:var(--ink);font-size:12.5px;font-weight:600;text-decoration:underline;text-underline-offset:2px}
.ig-tel{flex:none;align-self:center;box-sizing:border-box;width:min(100%,max(270px,calc((100vh - 232px) * 393 / 852)));aspect-ratio:393/852;min-height:0;overflow:hidden;padding:5px;border:1px solid var(--c3);border-radius:38px;background:#050608;box-shadow:0 22px 60px rgba(0,0,0,.6)}
.ig-ic{--u:calc(100cqw / 393);container-type:inline-size;height:100%;overflow:auto;border-radius:33px;background:#0C0F14;color:#F8F8F8;font:13px/1.3 -apple-system,BlinkMacSystemFont,"SF Pro Text","SF Pro Display","Segoe UI",Roboto,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased;scrollbar-width:none;overscroll-behavior:contain}
.ig-ic::-webkit-scrollbar{display:none}
.ig-tepe{position:sticky;top:0;z-index:4;background:#0C0F14}
.ig-durum{position:relative;display:flex;align-items:center;height:calc(var(--u)*54);padding:calc(var(--u)*5) calc(var(--u)*30) 0 calc(var(--u)*40)}
.ig-saat{font-size:calc(var(--u)*17);font-weight:600;letter-spacing:-.01em;font-variant-numeric:tabular-nums}
.ig-dsag{margin-left:auto;display:flex;align-items:center;gap:calc(var(--u)*6)}
.ig-dsag svg{width:auto;height:calc(var(--u)*12)}
.ig-dsag svg.pil{height:calc(var(--u)*13)}
.ig-bar{display:flex;align-items:center;height:calc(var(--u)*60);padding:0 calc(var(--u)*31)}
.ig-bar .geri{flex:none;display:flex}
.ig-bar .geri svg{width:calc(var(--u)*12);height:calc(var(--u)*21)}
.ig-bar b{min-width:0;margin-left:calc(var(--u)*30);font-size:calc(var(--u)*20.5);font-weight:700;letter-spacing:-.012em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ig-bar .ig-tik{flex:none;width:calc(var(--u)*15.5);height:calc(var(--u)*15.5);margin-left:calc(var(--u)*3)}
.ig-bar .ig-sag{flex:none;margin-left:auto;padding-left:calc(var(--u)*12);display:flex;align-items:center;gap:calc(var(--u)*36)}
.ig-bar .ig-sag .zil{width:calc(var(--u)*20);height:calc(var(--u)*22)}
.ig-bar .ig-sag .daha{width:calc(var(--u)*15.5);height:calc(var(--u)*4)}
.ig-pro{padding:calc(var(--u)*6) calc(var(--u)*16) 0}
.ig-satir{display:flex;align-items:center;gap:calc(var(--u)*22)}
.ig-av{flex:none;width:calc(var(--u)*86);height:calc(var(--u)*86);border-radius:50%;background:#2B2F35 50% 50%/cover no-repeat;display:grid;place-items:center;font-size:calc(var(--u)*26);font-weight:700;color:#A3ABB8}
.ig-sagb{min-width:0;padding-bottom:calc(var(--u)*2)}
.ig-isim{margin:0;font-size:calc(var(--u)*15);font-weight:600;line-height:1.2;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ig-say{display:flex;gap:calc(var(--u)*29);margin-top:calc(var(--u)*11);font-size:calc(var(--u)*15);line-height:1.2;white-space:nowrap}
.ig-say>span{display:flex;flex-direction:column}
.ig-say b{margin-bottom:calc(var(--u)*2);font-size:calc(var(--u)*16.5);font-weight:700;line-height:1.2}
.ig-kat{margin:calc(var(--u)*13) 0 0;font-size:calc(var(--u)*15);line-height:calc(var(--u)*18);color:#A3ABB8}
.ig-bio{margin:0;font-size:calc(var(--u)*15);line-height:calc(var(--u)*18);white-space:pre-line;overflow-wrap:anywhere}
.ig-lnk{display:flex;align-items:center;gap:calc(var(--u)*6.5);margin:calc(var(--u)*4) 0 0;font-size:calc(var(--u)*15);line-height:calc(var(--u)*18);color:#86A2FA}
.ig-lnk svg{flex:none;width:calc(var(--u)*17);height:calc(var(--u)*17)}
.ig-lnk span{min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ig-ortak{display:flex;align-items:center;gap:calc(var(--u)*9);margin-top:calc(var(--u)*20)}
.ig-ortak .avl{flex:none;display:flex}
.ig-ortak .avl i{width:calc(var(--u)*32);height:calc(var(--u)*32);border-radius:50%;background:#3A3F47;box-shadow:0 0 0 calc(var(--u)*1.6) #0C0F14}
.ig-ortak .avl i+i{margin-left:calc(var(--u)*-7)}
.ig-ortak .avl i:nth-child(2){background:#454B54}.ig-ortak .avl i:nth-child(3){background:#50565F}
.ig-ortak p{margin:0;font-size:calc(var(--u)*15);line-height:calc(var(--u)*18)}
.ig-ortak b{font-weight:600}
.ig-dug{display:flex;gap:calc(var(--u)*5.3);margin-top:calc(var(--u)*20)}
.ig-dug span{flex:1;display:flex;align-items:center;justify-content:center;gap:calc(var(--u)*6);height:calc(var(--u)*32);border-radius:calc(var(--u)*8);background:#2B2F35;font-size:calc(var(--u)*15);font-weight:600}
.ig-dug span svg{width:calc(var(--u)*12);height:calc(var(--u)*8)}
.ig-dug .kare{flex:none;width:calc(var(--u)*32)}
.ig-dug .kare svg{width:calc(var(--u)*20);height:calc(var(--u)*20)}
.ig-sek{position:sticky;top:calc(var(--u)*114);z-index:3;display:flex;margin-top:calc(var(--u)*10);background:#0C0F14}
.ig-sek button{position:relative;flex:1;height:calc(var(--u)*47);display:grid;place-items:center;padding:0;border:0;background:none;color:#A3ABB8}
.ig-sek button svg{width:calc(var(--u)*21);height:calc(var(--u)*21)}
.ig-sek button[aria-selected=true]{color:#F8F8F8}
.ig-sek button[aria-selected=true]::after{content:'';position:absolute;left:50%;bottom:0;width:calc(var(--u)*40);height:calc(var(--u)*1.8);margin-left:calc(var(--u)*-20);border-radius:2px;background:#F8F8F8}
.ig-sek button:disabled{cursor:default}
.ig-izg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:calc(var(--u)*1)}
.ig-t{position:relative;display:block;width:100%;aspect-ratio:3/4;padding:0;border:0;border-radius:0;background:#1A1E24 50% 50%/cover no-repeat;color:#fff;cursor:pointer}
.ig-izg.reels .ig-t{aspect-ratio:9/16}
.ig-t .ik{position:absolute;top:calc(var(--u)*7);right:calc(var(--u)*8);width:calc(var(--u)*14);height:calc(var(--u)*14);filter:drop-shadow(0 0 2px rgba(0,0,0,.3))}
.ig-t .yz{position:absolute;left:calc(var(--u)*8);right:calc(var(--u)*8);bottom:calc(var(--u)*8);font-size:calc(var(--u)*12);font-weight:600;line-height:1.25;text-align:left;color:#ddd}
.ig-t.eski{cursor:default}
.ig-t.yer{cursor:default;background:#12161C}
.ig-t.yer::after{content:'';position:absolute;inset:0;background:repeating-linear-gradient(135deg,rgba(255,255,255,.028) 0 1px,transparent 1px 9px)}
.ig-t:focus-visible{outline:2px solid #fff;outline-offset:-2px}
.ig-t.flas::before{content:'';position:absolute;inset:0;z-index:1;box-shadow:inset 0 0 0 2px var(--kir);animation:igFlas 1.9s ease-out forwards;pointer-events:none}
@keyframes igFlas{0%,55%{opacity:1}100%{opacity:0}}
.ig-t.surukle{outline:2px dashed var(--kir);outline-offset:-3px}
.ig-kart,.ig-blok{display:flex;flex-direction:column;gap:10px;padding:12px;border:1px solid var(--c2);border-radius:12px;background:var(--yuz2)}
.ig-kart h4,.ig-blok h4{margin:0;font-size:13.5px;font-weight:600}
.ig-kart h4 small{margin-left:6px;font-size:11.5px;font-weight:600;color:var(--kir)}
.ig-s{display:grid;grid-template-columns:88px minmax(0,1fr);gap:12px;align-items:start;margin:-6px;padding:6px;border-radius:10px}
.ig-s+.ig-s{margin-top:4px}
.ig-s.surukle{background:var(--kirK);box-shadow:inset 0 0 0 1px var(--kir)}
.ig-ed{position:relative;width:88px;aspect-ratio:9/16;border-radius:6px;overflow:hidden;background:#111 50% 50%/cover no-repeat;cursor:ns-resize;touch-action:none;user-select:none}
.ig-ed.kapaksiz{cursor:default;background:#161616}
.ig-pen{position:absolute;left:0;right:0;height:75%;border:1.5px solid #fff;border-radius:3px;box-shadow:0 0 0 400px rgba(0,0,0,.58);pointer-events:none;transition:top .08s}
.ig-ed.tut .ig-pen{transition:none;border-color:var(--kir)}
.ig-ed.kapaksiz .ig-pen{border-color:var(--c3);box-shadow:none}
.ig-ed:focus-visible{outline:2px solid var(--kir);outline-offset:2px}
.ig-sb{display:flex;flex-direction:column;gap:2px;min-width:0}
.ig-sb b{font-size:13px}
.ig-sb .alt{font-size:12.5px;line-height:1.35;color:var(--ink2)}
.ig-sb .dr{font-size:12px;color:var(--sol)}
.ig-sb .dr.sende{color:var(--kir)}
.ig-sb .kp{font-size:12px;color:var(--sol);overflow-wrap:anywhere}
.ig-sb .kp.yok{color:var(--ink2)}
.ig-sb .kp.uy{color:#E9B44C}
.ig-sb .dug{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}
.ig-zaman{display:flex;gap:6px;margin-top:6px}
.ig-zaman input{min-width:0;height:30px;padding:0 6px;border:1px solid var(--c3);border-radius:6px;background:var(--bg);color:var(--ink);font:inherit;font-size:12.5px;color-scheme:dark}
.ig-zaman input[type=date]{flex:1.4}.ig-zaman input[type=time]{flex:1}
.ig-not,.ig-ipucu{margin:0;font-size:12px;line-height:1.45;color:var(--sol)}
.ig-ipucu{color:var(--sis)}
.ig-koy{display:flex;flex-wrap:wrap;gap:6px}
.ig-koy button{display:inline-flex;align-items:center;gap:7px;height:32px;padding:0 10px 0 4px;border:1px solid var(--c3);border-radius:7px;background:none;font-size:12px}
.ig-koy button:hover{border-color:var(--c4)}
.ig-koy .ig-kk{width:18px;aspect-ratio:3/4;border-radius:2px;background:#1c1b19 50% 50%/cover no-repeat}
.ig-bb{display:flex;align-items:center;justify-content:space-between;gap:8px}
.ig-bb .dg{display:flex;gap:6px}
.ig-ol{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:4px}
.ig-ol .o{position:relative;aspect-ratio:3/4;border-radius:3px;background:#161616 50% 50%/cover no-repeat;overflow:hidden}
.ig-ol .o button{position:absolute;top:2px;width:20px;height:20px;display:grid;place-items:center;padding:0;border:0;border-radius:5px;background:rgba(0,0,0,.62);color:#fff;opacity:0;transition:opacity .12s}
.ig-ol .o button:first-child{left:2px}.ig-ol .o button:last-child{right:2px}
.ig-ol .o:hover button,.ig-ol .o button:focus-visible,.ig-ol .o button.on{opacity:1}
.ig-ol .o button.on{color:var(--kir)}
.ig-ol .o svg{width:12px;height:12px}
.ig-form{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.ig-form label{display:flex;flex-direction:column;gap:4px;min-width:0;font-size:11.5px;color:var(--sol)}
.ig-form .genis{grid-column:1/-1}
.ig-form .uc{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.ig-form input,.ig-form textarea{width:100%;min-width:0;padding:6px 8px;border:1px solid var(--c3);border-radius:6px;background:var(--bg);color:var(--ink);font:inherit;font-size:13px;resize:vertical}
.ig-form input{height:32px}
.ig-avs{display:flex;align-items:center;gap:10px}
.ig-avs .ig-av{width:40px;height:40px;font-size:0}
.ig-form label.cb{flex-direction:row;align-items:center;gap:8px;font-size:12.5px;color:var(--ink2)}
.ig-form label.cb input{width:auto;height:auto;margin:0}
@media (max-width:1100px){.sh.ig,.sh.igk{grid-template-columns:minmax(0,1fr)}.sh-ig{border-left:0;border-top:1px solid var(--c1);overflow:visible;padding:20px 16px 44px;align-items:center}.sh-ig>*{width:100%;max-width:440px}.sh-ig>.ig-tel{width:min(100%,360px)}.sh.igk .sh-ig{padding:12px 16px;align-items:stretch}.ig-ac{flex-direction:row;width:auto;justify-content:center;padding:8px 12px}.ig-ac span{writing-mode:horizontal-tb;transform:none}}
'''

JS = r'''
// ---------- Instagram önizlemesi (30 Kas; Murathan: "shorts kısmına instagram profili gibi bir tasarım istiyorum sağda") ----------
// Haftanın bir gününe basınca profilin o günkü hali: takvimdeki shortlar o güne kadar, en yenisi başta; ızgara 3:4, Reels sekmesi 9:16.
// Kapak kapak/<short> {short, video, url, asset, ad, en, boy, y, zaman} (y: profilde görünen 3:4'ün yeri, 0 üst, 0,5 orta, 1 alt; yalnız y değişirse yZaman).
// Profil instagram/profil {kullanici, ad, kategori, bio, gonderi, takipci, takip, avatar: {url, id}}; eski gönderiler instagram/onceki {liste: [{url, id, ad, sabit}]}.
var igHazir = false, igHafta = 0, igGun = null, igSekme = 'izgara', igAcik = true, igDuzen = false, igTaslak = null, igHedef = null;
var igCizBekle = false, igSilinen = null, igMesaj = null, igMesajT = null, igYukleniyor = {}, igFlasId = null, igFlasT = null, igEdTut = null, igYBek = {}, igYT = null;
try { if (localStorage.getItem('pano.igAcik') === '0') igAcik = false; if (localStorage.getItem('pano.igSekme') === 'reels') igSekme = 'reels'; } catch (e) {}
function igSakla() { try { localStorage.setItem('pano.igAcik', igAcik ? '1' : '0'); localStorage.setItem('pano.igSekme', igSekme); } catch (e) {} }
function igSvg(d, w, sw, c) { return `<svg${c ? ` class="${c}"` : ''} width="${w || 22}" height="${w || 22}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="${sw || 1.8}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`; }
const IG_IK = {
  izgara: '<svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">' + [1.2, 9.05, 16.9].map(y => [1.2, 9.05, 16.9].map(x => `<rect x="${x}" y="${y}" width="5.9" height="5.9" rx="1.4"/>`).join('')).join('') + '</svg>',
  reels: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round" aria-hidden="true"><rect x="2.4" y="2.4" width="19.2" height="19.2" rx="6.2"/><path d="M9.7 8.3v7.4l6.1-3.7z"/></svg>',
  etiket: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M5.6 6.2h3.1l1.5-2.4h3.6l1.5 2.4h3.1A2.6 2.6 0 0 1 21 8.8v10.1a2.6 2.6 0 0 1-2.6 2.6H5.6A2.6 2.6 0 0 1 3 18.9V8.8a2.6 2.6 0 0 1 2.6-2.6z"/><circle cx="12" cy="12.2" r="2.9"/><path d="M6.9 21.3c.8-2.6 2.7-4.1 5.1-4.1s4.3 1.5 5.1 4.1"/></svg>',
  geri: '<svg width="12" height="21" viewBox="0 0 12 21" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.2 1.6L1.8 10.5l8.4 8.9"/></svg>',
  zil: '<svg class="zil" width="20" height="22" viewBox="0 0 20 22" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M10 1.9c-3.5 0-6.1 2.7-6.1 6.3v4.5L1.7 16.5h16.6l-2.2-3.8V8.2c0-3.6-2.6-6.3-6.1-6.3z"/><path d="M7.5 18.8a2.6 2.6 0 0 0 5 0"/></svg>',
  daha: '<svg class="daha" width="16" height="4" viewBox="0 0 16 4" fill="currentColor" aria-hidden="true"><circle cx="2" cy="2" r="1.9"/><circle cx="8" cy="2" r="1.9"/><circle cx="14" cy="2" r="1.9"/></svg>',
  kisi: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="14.6" cy="8.1" r="3.4"/><path d="M8.6 19.6c.5-3.1 2.8-5 6-5s5.5 1.9 6 5z"/><path d="M5 9.2v6M2 12.2h6"/></svg>',
  link: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" aria-hidden="true"><path d="M10.4 13.6a4.2 4.2 0 0 0 6 0l3.3-3.3a4.2 4.2 0 0 0-6-6l-1.2 1.2"/><path d="M13.6 10.4a4.2 4.2 0 0 0-6 0l-3.3 3.3a4.2 4.2 0 0 0 6 6l1.2-1.2"/></svg>',
  asagi: '<svg width="12" height="8" viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M1.5 1.8L6 6.2l4.5-4.4"/></svg>',
  tik: '<svg class="ig-tik" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M12.00 0.60 L14.51 2.63 L17.70 2.13 L18.86 5.14 L21.87 6.30 L21.37 9.49 L23.40 12.00 L21.37 14.51 L21.87 17.70 L18.86 18.86 L17.70 21.87 L14.51 21.37 L12.00 23.40 L9.49 21.37 L6.30 21.87 L5.14 18.86 L2.13 17.70 L2.63 14.51 L0.60 12.00 L2.63 9.49 L2.13 6.30 L5.14 5.14 L6.30 2.13 L9.49 2.63Z" fill="#4296F6" stroke="#4296F6" stroke-width="1.4" stroke-linejoin="round"/><path d="M7.4 12.3l3.1 3.1 6.1-6.4" fill="none" stroke="#0C0F14" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  sinyal: '<svg width="18" height="12" viewBox="0 0 18 12" fill="currentColor" aria-hidden="true"><rect x="0" y="7.4" width="3.2" height="4.6" rx="1"/><rect x="4.9" y="5" width="3.2" height="7" rx="1"/><rect x="9.8" y="2.5" width="3.2" height="9.5" rx="1"/><rect x="14.7" y="0" width="3.2" height="12" rx="1"/></svg>',
  wifi: '<svg width="17" height="12" viewBox="0 0 17 12" fill="currentColor" aria-hidden="true"><path d="M8.5 2.2c2.4 0 4.7.9 6.4 2.5.2.2.5.2.7 0l1.1-1.2c.2-.2.2-.5 0-.7A11.7 11.7 0 0 0 8.5 0 11.7 11.7 0 0 0 .3 2.8c-.2.2-.2.5 0 .7l1.1 1.2c.2.2.5.2.7 0a9.3 9.3 0 0 1 6.4-2.5zm0 3.7c1.4 0 2.7.5 3.7 1.4.2.2.5.2.7 0l1.1-1.2c.2-.2.2-.5 0-.7a7.7 7.7 0 0 0-11 0c-.2.2-.2.5 0 .7l1.1 1.2c.2.2.5.2.7 0 1-.9 2.3-1.4 3.7-1.4zm2.3 3.3c.2-.2.2-.5 0-.7a3.4 3.4 0 0 0-4.6 0c-.2.2-.2.5 0 .7l1.9 2.1c.2.2.5.2.7 0z"/></svg>',
  pil: '<svg class="pil" width="27" height="13" viewBox="0 0 27 13" aria-hidden="true"><rect x=".6" y=".6" width="22.8" height="11.8" rx="3.6" fill="none" stroke="currentColor" stroke-opacity=".4"/><rect x="2.1" y="2.1" width="14" height="8.8" rx="2.2" fill="currentColor"/><path d="M25 4.4v4.2c.9-.3 1.5-1.1 1.5-2.1s-.6-1.8-1.5-2.1z" fill="currentColor" fill-opacity=".4"/></svg>',
  kalem: igSvg('<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>', 15, 1.7),
  rozet: '<svg class="ik" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><rect x="1" y="1" width="22" height="22" rx="6.2" fill="#fff"/><path d="M9.4 7.5c0-.8.9-1.3 1.6-.9l6.3 4.5c.6.4.6 1.3 0 1.8l-6.3 4.5c-.7.4-1.6-.1-1.6-.9z" fill="#0C0F14"/></svg>',
  pin: '<svg class="ik" width="15" height="15" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M15.2 2.8l6 6-1.9.6-3.4 3.4.4 4.2-1.6 1.6-3.9-3.9-5.6 5.6-1.4-1.4 5.6-5.6L5.5 9.4l1.6-1.6 4.2.4 3.4-3.4z"/></svg>',
};
const IG_MB = 20 * 1024 * 1024;
const igBugun = () => gunK(bugunD());
const igHaftaNo = k => Math.round((haftaBasi(gunD(k)) - haftaBasi(bugunD())) / 864e5 / 7);
const igHaftaBasi = () => gunEkle(haftaBasi(bugunD()), igHafta * 7);
const igGunAd = k => { const d = gunD(k); return d ? d.getDate() + ' ' + AY_U[d.getMonth()] + ' ' + GN_U[d.getDay()] : ''; };
function igPlanli() {
  const sira = new Map(); VIDEOS.forEach((x, i) => sira.set(x.id, i));
  return veri.takvim.filter(t => t.tur === 'short' && gunD(t.gun)).map(t => ({ t, o: tkOge(t.id), s: sira.get(t.id) || 0 })).filter(r => r.o && r.o.tur === 'short');
}
const igYeni = (a, b) => b.t.gun.localeCompare(a.t.gun) || (b.t.saat || '12:00').localeCompare(a.t.saat || '12:00') || b.s - a.s;
const igKapak = id => bul('kapak', id) || null;
function igResim(o) { const k = igKapak(o.id); return (k && k.url) || (o.x && (o.x.kapak || o.x.thumb)) || ''; }
function igY(id) { if (igYBek[id] != null) return igYBek[id]; const k = igKapak(id), y = k && typeof k.y === 'number' ? k.y : 0.5; return Math.max(0, Math.min(1, y)); }
const igPoz = y => '50% ' + (y * 100).toFixed(1) + '%';
const igYAd = y => y < 0.04 ? 'En üstü' : y > 0.96 ? 'En altı' : Math.abs(y - 0.5) < 0.03 ? 'Ortası' : (y < 0.5 ? 'Ortanın üstü' : 'Ortanın altı');
const igProfil = () => bul('instagram', 'profil') || {};
function igOnceki() { const d = bul('instagram', 'onceki'); return d && Array.isArray(d.liste) ? d.liste.filter(o => o && o.url) : []; }
function igTakvimsiz() { return VIDEOS.filter(x => x.ana && !x.yerel).map(x => tkOge(x.id)).filter(o => o && !tkKayit(o.id)); }
function igOncekiTarih() { const d = bul('instagram', 'onceki'); return d && gunD(d.tarih) && igOnceki().length ? d.tarih : null; }
// profildeki eski gönderiler bir günün halidir (tarih): o günden önce planlanan shortlar ya o halin içindedir ya paylaşılmamıştır, ızgaraya eklenmez
function igGonderiler(gun) {
  const T = igOncekiTarih();
  const P = igPlanli().filter(r => r.t.gun <= gun && (!T || r.t.gun >= T)).sort(igYeni).map(r => ({ tur: 'short', r }));
  const O = igOnceki().map((o, i) => ({ tur: 'eski', o, i })), S = O.filter(q => q.o.sabit).slice(0, 3);
  return S.concat(P, O.filter(q => !S.includes(q)));
}
const igSayi = v => { const h = String(v || '').replace(/[.\s]/g, ''); return /^\d+$/.test(h) ? (+h).toLocaleString('tr-TR') : String(v || ''); };
function igGonderiSay(gun) {
  const p = igProfil(), ham = String(p.gonderi || '').replace(/[.\s]/g, '');
  if (/^\d+$/.test(ham)) {
    const T = gunD(p.tarih) ? p.tarih : (p.zaman ? gunK(new Date(p.zaman)) : igBugun()), P = igPlanli();
    return Math.max(0, +ham + P.filter(r => r.t.gun >= T && r.t.gun <= gun).length - P.filter(r => r.t.gun > gun && r.t.gun < T).length).toLocaleString('tr-TR');
  }
  return p.gonderi ? String(p.gonderi) : String(igGonderiler(gun).length);
}
function igOrtakHtml(t) {
  t = String(t || '').trim(); if (!t) return '';
  const m = /^(.*?)\s+ve\s+(.+?)\s+(takip ediyor)$/.exec(t);
  return `<div class="ig-ortak"><span class="avl"><i></i><i></i><i></i></span><p>${m ? `<b>${esc(m[1])}</b> ve <b>${esc(m[2])}</b> ${m[3]}` : esc(t)}</p></div>`;
}
function igBasHtml(gun) {
  const p = igProfil(), ku = p.kullanici || 'berksezgin', ad = p.ad || 'Berk Sezgin', av = p.avatar && p.avatar.url;
  const ilk = ad.split(/\s+/).filter(Boolean).map(w => w[0]).join('').slice(0, 2).toLocaleUpperCase('tr');
  const saat = new Date().toLocaleTimeString('tr-TR', { hour: '2-digit', minute: '2-digit' });
  return `<div class="ig-tepe" aria-hidden="true"><div class="ig-durum"><span class="ig-saat">${esc(saat)}</span><span class="ig-dsag">${IG_IK.sinyal}${IG_IK.wifi}${IG_IK.pil}</span></div>` +
    `<div class="ig-bar"><span class="geri">${IG_IK.geri}</span><b>${esc(ku)}</b>${p.dogrulanmis ? IG_IK.tik : ''}<span class="ig-sag">${IG_IK.zil}${IG_IK.daha}</span></div></div>` +
    `<div class="ig-pro"><div class="ig-satir"><span class="ig-av"${av ? ` style="background-image:url('${esc(av)}')"` : ''}>${av ? '' : esc(ilk)}</span>` +
    `<div class="ig-sagb"><p class="ig-isim">${esc(ad)}</p><div class="ig-say"><span><b>${esc(igGonderiSay(gun))}</b>gönderi</span><span><b>${esc(igSayi(p.takipci) || '—')}</b>takipçi</span><span><b>${esc(igSayi(p.takip) || '—')}</b>takip ettiklerin</span></div></div></div>` +
    (p.kategori ? `<p class="ig-kat">${esc(p.kategori)}</p>` : '') + (p.bio ? `<p class="ig-bio">${esc(p.bio)}</p>` : '') + (p.link ? `<p class="ig-lnk">${IG_IK.link}<span>${esc(p.link)}</span></p>` : '') + igOrtakHtml(p.ortak) +
    `<div class="ig-dug" aria-hidden="true"><span>Takip${IG_IK.asagi}</span><span>Mesaj</span><span class="kare">${IG_IK.kisi}</span></div></div>`;
}
function igTile(q, reels) {
  if (q.tur === 'short') {
    const o = q.r.o, t = q.r.t, img = igResim(o), y = igY(o.id);
    const ad = (o.video ? o.video.ad + ', ' : '') + o.ad + ', ' + igGunAd(t.gun) + (t.saat ? ' ' + t.saat : '');
    const st = img ? ` style="background-image:url('${esc(img)}')${reels ? '' : ';background-position:' + igPoz(y)}"` : '';
    return `<button class="ig-t${igFlasId === o.id ? ' flas' : ''}${t.gun === igGun ? ' gunun' : ''}" data-igs="${esc(o.id)}" data-iggun="${esc(t.gun)}" data-igdrop="${esc(o.id)}"${st} title="${esc(ad)}" aria-label="${esc(ad)}">${img ? '' : `<span class="yz">${esc(o.alt || o.ad)}</span>`}${reels ? '' : IG_IK.rozet}</button>`;
  }
  if (q.tur === 'eski') return `<span class="ig-t eski" style="background-image:url('${esc(q.o.url)}')" role="img" aria-label="Profildeki gönderi${q.o.sabit ? ', sabitlenmiş' : ''}">${q.o.sabit ? IG_IK.pin : ''}</span>`;
  return '<span class="ig-t yer" aria-hidden="true"></span>';
}
function igHaftaHtml() {
  const bas = igHaftaBasi(), bugun = igBugun(), P = igPlanli();
  let h = '', say = 0, eksik = 0;
  for (let i = 0; i < 7; i++) {
    const d = gunEkle(bas, i), k = gunK(d), l = P.filter(r => r.t.gun === k).sort(igYeni);
    const ek = l.filter(r => !((igKapak(r.o.id) || {}).url)).length;
    say += l.length; if (k >= bugun) eksik += ek;
    const r0 = l[0], img = r0 ? igResim(r0.o) : '';
    const kk = r0 ? `<span class="ig-kk" data-igkk="${esc(r0.o.id)}"${img ? ` style="background-image:url('${esc(img)}');background-position:${igPoz(igY(r0.o.id))}"` : ''}>${l.length > 1 ? `<i>${l.length}</i>` : ''}</span>` : '<span class="ig-kk ig-bos"></span>';
    const lab = igGunAd(k) + (k === bugun ? ', bugün' : '') + (l.length ? ', ' + l.map(r => r.o.ad).join(', ') : ', short yok') + (ek ? ', ' + ek + ' kapak yok' : '');
    h += `<button class="ig-g${k < bugun ? ' gecmis' : ''}${k === bugun ? ' bugun' : ''}" data-iggun="${k}" aria-pressed="${k === igGun}" aria-label="${esc(lab)}" title="${esc(lab)}"><span class="gn">${GN_K[d.getDay()]}</span><span class="no">${d.getDate()}</span>${kk}${ek && k >= bugun ? '<i class="ek" aria-hidden="true"></i>' : ''}</button>`;
  }
  return { h, say, eksik, bas };
}
function igOlcuUyari(k) {
  if (!k || !k.en || !k.boy) return '';
  if (Math.abs(k.en / k.boy - 9 / 16) > 0.012) return `<span class="kp uy">${k.en}×${k.boy}: 9:16 değil; Reels kapağı 1080×1920 olmalı.</span>`;
  if (k.en < 1080) return `<span class="kp uy">${k.en}×${k.boy}: küçük; 1080×1920 önerilir.</span>`;
  return '';
}
function igSatirHtml(r) {
  const o = r.o, k = igKapak(o.id), img = igResim(o), y = igY(o.id), ds = tkDurum(o), yk = igYukleniyor[o.id], yuklu = !!(k && k.url);
  const ed = `<div class="ig-ed${img ? '' : ' kapaksiz'}" data-iged="${esc(o.id)}"${img ? ` role="slider" tabindex="0" aria-label="${esc(o.ad)}: profilde görünen kısım" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${Math.round(y * 100)}" aria-valuetext="${esc(igYAd(y))}" title="Sürükle: profilde görünen kısım. Çift tık: ortala." style="background-image:url('${esc(img)}')"` : ''}><span class="ig-pen" style="top:${(y * 25).toFixed(2)}%"></span></div>`;
  const kp = yk ? `<span class="kp">${esc(yk)}</span>` : yuklu ? `<span class="kp">Kapak: ${esc(k.ad || 'yüklendi')}${k.en ? ' · ' + k.en + '×' + k.boy : ''}</span>${igOlcuUyari(k)}` : '<span class="kp yok">Kapak yok; profilde videodan bir kare görünür.</span>';
  return `<div class="ig-s" data-igdrop="${esc(o.id)}">${ed}<div class="ig-sb"><b>${esc((o.video ? o.video.ad + ' · ' : '') + o.ad)}</b>${o.alt ? `<span class="alt">${esc(o.alt)}</span>` : ''}<span class="dr${ds.sende ? ' sende' : ''}">${esc(ds.y)}</span>${kp}` +
    `<div class="dug"><button class="d2 kucuk" data-igyukle="${esc(o.id)}"${yk ? ' disabled' : ''}>${yuklu ? 'Kapağı değiştir' : 'Kapak yükle'}</button>${yuklu ? `<button class="d2 kucuk" data-igkaldir="${esc(o.id)}">Kaldır</button>` : ''}</div>` +
    `<div class="ig-zaman"><input type="date" value="${esc(r.t.gun)}" data-iggunsec="${esc(o.id)}" aria-label="${esc(o.ad)}: yayın günü"><input type="time" value="${esc(r.t.saat || '')}" data-igsaat="${esc(o.id)}" aria-label="${esc(o.ad)}: saat"></div></div></div>`;
}
function igKartHtml() {
  const k = igGun, l = igPlanli().filter(r => r.t.gun === k).sort(igYeni).reverse();
  const bas = `<h4>${esc(igGunAd(k))}${k === igBugun() ? '<small>bugün</small>' : ''}</h4>`;
  if (!l.length) {
    const T = igTakvimsiz();
    return `<section class="ig-kart" aria-label="Seçili gün">${bas}<p class="ig-not">Bu güne planlı short yok.${T.length ? ' Takvimde olmayan bir shortu buraya koyabilirsin:' : ''}</p>` +
      (T.length ? `<div class="ig-koy">${T.map(o => { const im = igResim(o); return `<button data-igkoy="${esc(o.id)}"><span class="ig-kk"${im ? ` style="background-image:url('${esc(im)}')"` : ''}></span>${esc((o.video ? o.video.ad + ' · ' : '') + o.ad)}</button>`; }).join('')}</div>` : '') + '</section>';
  }
  return `<section class="ig-kart" aria-label="Seçili gün">${bas}${l.map(igSatirHtml).join('')}<p class="ig-ipucu">Profilde kapağın ortadaki 3:4'lük kısmı görünür; 1080×1920 kapakta üstten ve alttan 240 px gider. Çerçeveyi kaydırıp profilde görünecek yeri seç (çift tık ortalar). Kapak dosyasını sürükleyip karta ya da ızgaradaki yerine de bırakabilirsin.</p></section>`;
}
function igOncekiHtml() {
  const L = igOnceki(), yk = igYukleniyor.onceki, T = igOncekiTarih();
  return `<section class="ig-blok" aria-label="Profilde şu an olanlar"><div class="ig-bb"><h4>Profilde şu an olanlar</h4><button class="d2 kucuk" data-ig="oncekiEkle"${yk ? ' disabled' : ''}>Görsel ekle</button></div>` +
    `<p class="ig-not">${yk ? esc(yk) : L.length ? `Profilin ${esc(T ? igGunAd(T) : 'son')} hali; o günden sonra planlanan shortlar bunların önüne gelir. Sabitlediğin (en çok üç) en başta durur.` : 'Profildeki son gönderilerin görsellerini en yeniden eskiye ekle; planlanan shortlar önlerine gelir. Eklemezsen ızgaranın kalanı boş kutu görünür.'}</p>` +
    (L.length ? `<div class="ig-ol">${L.map((o, i) => `<span class="o" style="background-image:url('${esc(o.url)}')"><button class="${o.sabit ? 'on' : ''}" data-igsabit="${i}" aria-pressed="${!!o.sabit}" aria-label="Sabitle" title="Sabitle">${IG_IK.pin}</button><button data-igosil="${i}" aria-label="Kaldır" title="Kaldır">${CARPI}</button></span>`).join('')}</div>` + (L.length > 1 ? '<button class="ig-link" data-ig="cevir">Sırayı ters çevir</button>' : '') : '') + '</section>';
}
function igDuzenHtml() {
  if (!igDuzen) return '';
  const p = Object.assign({}, igProfil(), igTaslak || {}), av = p.avatar && p.avatar.url;
  const f = (ad, et, d) => `<label>${et}<input data-igf="${ad}" value="${esc(p[ad] || '')}" placeholder="${esc(d || '')}"></label>`;
  return `<section class="ig-blok" aria-label="Profil bilgileri"><h4>Profil bilgileri</h4><div class="ig-form">` +
    f('kullanici', 'Kullanıcı adı', 'berksezgin') + f('ad', 'Ad', 'Berk Sezgin') +
    `<label class="genis cb"><input type="checkbox" data-igf="dogrulanmis"${p.dogrulanmis ? ' checked' : ''}>Mavi tik</label>` +
    `<div class="genis">${f('kategori', 'Kategori', 'Girişimci')}</div>` +
    `<label class="genis">Biyografi<textarea data-igf="bio" rows="3">${esc(p.bio || '')}</textarea></label>` +
    `<div class="genis">${f('link', 'Bağlantı', 'www.youtube.com/@...')}</div>` +
    `<div class="genis uc">${f('gonderi', 'Gönderi (bugün)', '')}${f('takipci', 'Takipçi', '')}${f('takip', 'Takip', '')}</div>` +
    `<div class="genis">${f('ortak', 'Ortak takipçiler', 'ali, ayşe ve 5 diğer kişi takip ediyor')}</div>` +
    `<div class="genis ig-avs"><span class="ig-av"${av ? ` style="background-image:url('${esc(av)}')"` : ''}></span><button class="d2 kucuk" data-ig="avatar"${igYukleniyor.avatar ? ' disabled' : ''}>${igYukleniyor.avatar ? 'Yükleniyor…' : 'Profil fotoğrafı'}</button></div>` +
    `</div><div class="ig-bb"><span class="ig-ipucu">Gönderi sayısına bugünkünü yaz; ileriki günlerde planlananlar eklenir.</span><span class="dg"><button class="d2 kucuk" data-ig="vazgec">Vazgeç</button><button class="d2 kucuk birincil" data-ig="kaydet">Kaydet</button></span></div></section>`;
}
function igFormOku() { if (!igDuzen) return; const t = igTaslak || {}; $$('#shIg [data-igf]').forEach(n => { t[n.dataset.igf] = n.type === 'checkbox' ? n.checked : n.value; }); igTaslak = t; }
function igMesajHtml() { return igMesaj ? `<p class="ig-mesaj" role="status">${esc(igMesaj.m)}${igMesaj.geri ? ' <button class="ig-link" data-ig="geriAl">Geri al</button>' : ''}</p>` : ''; }
function igDurum(m, geri) { igMesaj = { m, geri: !!geri }; clearTimeout(igMesajT); igMesajT = setTimeout(() => { igMesaj = null; igSilinen = null; igCiz(); }, 8000); igCiz(); }
function igCiz() {
  if (!igHazir) return;
  if (igEdTut) { igCizBekle = true; return; }   // çerçeve sürüklenirken panel yeniden çizilmez
  const el = $('#shIg'); if (!el) return;
  const sh = el.parentElement;
  sh.classList.toggle('ig', igAcik); sh.classList.toggle('igk', !igAcik);
  if (!igAcik) { el.innerHTML = `<button class="ig-ac" data-ig="ac" aria-label="Instagram önizlemesini aç" title="Instagram önizlemesi">${IG_IK.izgara}<span>Instagram</span></button>`; return; }
  igFormOku();
  if (!gunD(igGun)) igGun = igBugun();
  const a = document.activeElement;
  let odak = null;
  if (a && el.contains(a)) for (const n of ['data-iggun', 'data-igs', 'data-ig', 'data-igsekme', 'data-igyukle', 'data-igkaldir', 'data-iged', 'data-igkoy', 'data-igsabit', 'data-igosil', 'data-igf', 'data-iggunsec', 'data-igsaat']) if (a.hasAttribute(n)) { odak = (a.classList[0] ? '.' + a.classList[0] : a.tagName.toLowerCase()) + '[' + n + '="' + CSS.escape(a.getAttribute(n)) + '"]'; break; }
  const ic0 = el.querySelector('.ig-ic'), kay = ic0 ? ic0.scrollTop : 0, dis = el.scrollTop;
  const hf = igHaftaHtml(), son = gunEkle(hf.bas, 6), reels = igSekme === 'reels';
  const Q = igGonderiler(igGun), L = reels ? Q.filter(q => q.tur === 'short') : Q;
  const top = Math.max(15, Math.ceil(L.length / 3) * 3);   // eski gönderilerden sonrası daha eski gönderiler: boş kutu
  let tiles = L.map(q => igTile(q, reels)).join('');
  for (let i = L.length; i < top; i++) tiles += '<span class="ig-t yer" aria-hidden="true"></span>';
  const sek = (k, ik, ad, kapali) => `<button role="tab" aria-selected="${igSekme === k}" aria-label="${ad}"${kapali ? ' disabled' : ` data-igsekme="${k}"`}>${ik}</button>`;
  el.innerHTML =
    `<div class="ig-ust"><h3>Instagram</h3><div class="ig-sag"><button class="ig-bugun${igHafta ? '' : ' gizli'}" data-ig="buhafta">Bu hafta</button>` +
    `<button class="ig-ib" data-ig="geri" aria-label="Önceki hafta">${SOL_OK}</button><span class="ig-ar">${esc(gunKisa(gunK(hf.bas)) + ' – ' + gunKisa(gunK(son)))}</span><button class="ig-ib" data-ig="ileri" aria-label="Sonraki hafta">${SAG_OK}</button>` +
    `<button class="ig-ib" data-ig="duzenle" aria-pressed="${igDuzen}" aria-label="Profil bilgileri" title="Profil bilgileri">${IG_IK.kalem}</button><button class="ig-ib" data-ig="kapat" aria-label="Instagram önizlemesini kapat" title="Kapat">${CARPI}</button></div></div>` +
    igDuzenHtml() +
    `<div class="ig-hafta" role="group" aria-label="Haftanın günleri">${hf.h}</div>` +
    `<p class="ig-ozet"><span>${hf.say ? hf.say + ' short' + (hf.eksik ? ` · <b>${hf.eksik} kapak yok</b>` : '') : 'Bu hafta takvimde short yok'}</span><span class="ig-ne">Profil, ${esc(igGunAd(igGun))}</span></p>` +
    igMesajHtml() +
    `<div class="ig-tel"><div class="ig-ic">${igBasHtml(igGun)}<div class="ig-sek" role="tablist" aria-label="Profil sekmeleri">${sek('izgara', IG_IK.izgara, 'Gönderiler')}${sek('reels', IG_IK.reels, 'Reels')}${sek('etiket', IG_IK.etiket, 'Etiketlenenler', true)}</div><div class="ig-izg${reels ? ' reels' : ''}">${tiles}</div></div></div>` +
    igKartHtml() + igOncekiHtml();
  const ic = el.querySelector('.ig-ic'); if (ic) ic.scrollTop = kay;
  el.scrollTop = dis;
  if (odak) { const n = el.querySelector(odak); if (n) n.focus({ preventScroll: true }); }
  if (igFlasId) { clearTimeout(igFlasT); igFlasT = setTimeout(() => { igFlasId = null; }, 1900); }
}
function igYenile() { if (shAcik()) igCiz(); }
function igGunSec(k, fl) {
  if (!gunD(k)) return;
  igGun = k; igHafta = igHaftaNo(k);
  const l = igPlanli().filter(r => r.t.gun === k).sort(igYeni);
  igFlasId = fl || (l[0] ? l[0].o.id : null);
  igCiz();
}
function igGit(id) {
  igAcik = true; igSakla();
  const t = tkKayit(id); if (t) { igGun = t.gun; igHafta = igHaftaNo(t.gun); }
  igFlasId = id;
  if (shAcik()) igCiz(); else git('shorts');
}
// kapak, eski gönderi ve profil fotoğrafı yükleme (dosya seçici sayfada tek; panel yeniden çizilince kaybolmaz)
const igDosya = document.createElement('input');
igDosya.type = 'file'; igDosya.accept = 'image/*'; igDosya.hidden = true; igDosya.id = 'igDosya'; document.body.appendChild(igDosya);
function igSec(h) { igHedef = h; igDosya.multiple = h === 'onceki'; igDosya.value = ''; igDosya.click(); }
igDosya.addEventListener('change', () => {
  const F = Array.from(igDosya.files || []), h = igHedef; igHedef = null; if (!F.length || !h) return;
  if (h === 'onceki') igOncekiEkle(F); else if (h === 'avatar') igAvatar(F[0]); else igYukle(F[0], h);
});
function igYukleyici() { return assets ? f => assets.upload(f) : (typeof window.__igYukleTest === 'function' ? window.__igYukleTest : null); }
function igOlcu(f) { return new Promise(res => { let u = ''; try { u = URL.createObjectURL(f); } catch (e) { res({}); return; } const im = new Image(); im.onload = () => { res({ en: im.naturalWidth, boy: im.naturalHeight }); URL.revokeObjectURL(u); }; im.onerror = () => { res({}); URL.revokeObjectURL(u); }; im.src = u; }); }
function igDosyaKontrol(f) { if (!f || !/^image\//.test(f.type || '')) return 'Görsel dosyası seç (JPG ya da PNG).'; if (f.size > IG_MB) return "Görsel 20 MB'tan büyük."; return ''; }
async function igYukle(f, id) {
  const h = igDosyaKontrol(f); if (h) { igDurum(h); return; }
  const up = igYukleyici(); if (!up) { igDurum('Yükleme şu an çalışmıyor.'); return; }
  const o = tkOge(id); if (!o) return;
  igYukleniyor[id] = 'Yükleniyor…'; igCiz();
  try {
    const [olc, a] = await Promise.all([igOlcu(f), up(f)]);
    const k = igKapak(id) || {};
    delete igYukleniyor[id]; delete igYBek[id]; igFlasId = id;
    await yaz('kapak', id, { short: id, video: o.ana || k.video || '', url: a.url, asset: a.id || '', ad: f.name || 'kapak', en: olc.en || 0, boy: olc.boy || 0, y: 0.5, zaman: simdiISO() });
  } catch (err) { delete igYukleniyor[id]; igDurum('Yüklenemedi: ' + String((err && (err.message || err.code)) || err)); }
  igCiz();
}
async function igKaldir(id) {
  const k = igKapak(id); if (!k) return;
  const d = Object.assign({}, k); delete d.id;
  igSilinen = { tur: 'kapak', id, d };
  await sil('kapak', id);
  igDurum('Kapak kaldırıldı.', true);
}
async function igGeriAl() {
  const s = igSilinen; igSilinen = null; igMesaj = null; clearTimeout(igMesajT);
  if (s && s.tur === 'kapak') await yaz('kapak', s.id, s.d);
  else if (s && s.tur === 'onceki') await igOncekiYaz(s.liste);
  igCiz();
}
function igOncekiYaz(L, tarih) { const d = bul('instagram', 'onceki') || {}; return yaz('instagram', 'onceki', { liste: L.map(o => ({ url: o.url, id: o.id || '', ad: o.ad || '', sabit: !!o.sabit })), tarih: tarih || d.tarih || igBugun(), zaman: simdiISO() }); }
async function igOncekiEkle(F) {
  const up = igYukleyici(); if (!up) { igDurum('Yükleme şu an çalışmıyor.'); return; }
  const G2 = F.filter(f => !igDosyaKontrol(f)); if (!G2.length) { igDurum('Görsel dosyası seç (JPG ya da PNG, 20 MB altı).'); return; }
  const L = igOnceki().slice();
  let i = 0;
  for (const f of G2) { igYukleniyor.onceki = `${++i} / ${G2.length} yükleniyor…`; igCiz(); try { const a = await up(f); L.push({ url: a.url, id: a.id || '', ad: f.name || '' }); } catch (e) {} }
  delete igYukleniyor.onceki;
  await igOncekiYaz(L, igBugun());
  igCiz();
}
async function igAvatar(f) {
  const h = igDosyaKontrol(f); if (h) { igDurum(h); return; }
  const up = igYukleyici(); if (!up) { igDurum('Yükleme şu an çalışmıyor.'); return; }
  igYukleniyor.avatar = true; igCiz();
  try { const a = await up(f), p = Object.assign({}, igProfil()); delete p.id; p.avatar = { url: a.url, id: a.id || '' }; p.zaman = simdiISO(); await yaz('instagram', 'profil', p); }
  catch (e) { igDurum('Yüklenemedi.'); }
  delete igYukleniyor.avatar; igCiz();
}
async function igProfilKaydet() {
  igFormOku();
  const p = Object.assign({}, igProfil()), t = igTaslak || {}, eskiG = String(p.gonderi || ''); delete p.id;
  for (const k of ['kullanici', 'ad', 'kategori', 'bio', 'link', 'gonderi', 'takipci', 'takip', 'ortak']) if (t[k] != null) p[k] = String(t[k]).trim();
  if (t.dogrulanmis != null) p.dogrulanmis = !!t.dogrulanmis;
  if (String(p.gonderi || '') !== eskiG || !gunD(p.tarih)) p.tarih = igBugun();   // gönderi sayısı o günün sayısıdır
  p.zaman = simdiISO();
  igDuzen = false; igTaslak = null;
  await yaz('instagram', 'profil', p);
  igCiz();
}
// profilde görünen kısım: kapağın 3:4 çerçevesi yukarı aşağı
function igYUygula(id, y) {
  const q = CSS.escape(id), p = igPoz(y);
  $$('#shIg .ig-izg:not(.reels) .ig-t[data-igs="' + q + '"], #shIg .ig-kk[data-igkk="' + q + '"]').forEach(n => { n.style.backgroundPosition = p; });
  const ed = $('#shIg .ig-ed[data-iged="' + q + '"]');
  if (ed) { const pn = ed.querySelector('.ig-pen'); if (pn) pn.style.top = (y * 25).toFixed(2) + '%'; ed.setAttribute('aria-valuenow', String(Math.round(y * 100))); ed.setAttribute('aria-valuetext', igYAd(y)); }
}
async function igYKaydet(id) {
  const y = igYBek[id]; if (y == null) return;
  const k = igKapak(id), o = tkOge(id), g = Object.assign({}, k || { short: id, video: o ? o.ana : '' });
  delete g.id; g.y = Math.round(y * 1000) / 1000; g.yZaman = simdiISO();
  await yaz('kapak', id, g);
  if (igYBek[id] === y) delete igYBek[id];
}
function igEdHareket(e) {
  const r = igEdTut.el.getBoundingClientRect(); if (!r.height) return;
  const pen = r.height * 0.75, y = Math.max(0, Math.min(1, (e.clientY - r.top - pen / 2) / (r.height - pen)));
  igEdTut.y = y; igYBek[igEdTut.id] = y; igYUygula(igEdTut.id, y);
}
function igEdBirak() { if (!igEdTut) return; const t = igEdTut; igEdTut = null; t.el.classList.remove('tut'); if (t.y != null) igYKaydet(t.id); if (igCizBekle) { igCizBekle = false; igCiz(); } }
const igEl = $('#shIg');
igEl.addEventListener('click', e => {
  const t = e.target, ig = t.closest('[data-ig]');
  if (ig) {
    if (ig.disabled) return;
    const a = ig.dataset.ig;
    if (a === 'ac') { igAcik = true; igSakla(); igCiz(); const b = igEl.querySelector('[data-ig="kapat"]'); if (b) b.focus(); return; }
    if (a === 'kapat') { igAcik = false; igDuzen = false; igTaslak = null; igSakla(); igCiz(); const b = igEl.querySelector('[data-ig="ac"]'); if (b) b.focus(); return; }
    if (a === 'geri' || a === 'ileri') { const n = a === 'ileri' ? 1 : -1, d = gunD(igGun); igHafta += n; if (d) igGun = gunK(gunEkle(d, 7 * n)); igCiz(); return; }
    if (a === 'buhafta') { const d = gunD(igGun); igHafta = 0; igGun = gunK(d ? gunEkle(haftaBasi(bugunD()), (d.getDay() + 6) % 7) : bugunD()); igCiz(); return; }
    if (a === 'duzenle') { igDuzen = !igDuzen; igTaslak = null; igCiz(); if (igDuzen) { const n = igEl.querySelector('[data-igf="kullanici"]'); if (n) n.focus(); } return; }
    if (a === 'vazgec') { igDuzen = false; igTaslak = null; igCiz(); return; }
    if (a === 'kaydet') { igProfilKaydet(); return; }
    if (a === 'avatar') { igSec('avatar'); return; }
    if (a === 'oncekiEkle') { igSec('onceki'); return; }
    if (a === 'cevir') { igOncekiYaz(igOnceki().slice().reverse()); return; }
    if (a === 'geriAl') { igGeriAl(); return; }
    return;
  }
  const g = t.closest('.ig-g[data-iggun]'); if (g) { igGunSec(g.dataset.iggun); return; }
  const tl = t.closest('.ig-t[data-igs]'); if (tl) { igGunSec(tl.dataset.iggun, tl.dataset.igs); return; }
  const sk = t.closest('[data-igsekme]'); if (sk) { igSekme = sk.dataset.igsekme; igSakla(); igCiz(); return; }
  const yu = t.closest('[data-igyukle]'); if (yu) { if (!yu.disabled) igSec(yu.dataset.igyukle); return; }
  const ka = t.closest('[data-igkaldir]'); if (ka) { igKaldir(ka.dataset.igkaldir); return; }
  const ko = t.closest('[data-igkoy]'); if (ko) { const o = tkOge(ko.dataset.igkoy); if (o) { igFlasId = o.id; tkYaz(o, igGun, ''); } return; }
  const sb = t.closest('[data-igsabit]'); if (sb) { const L = igOnceki().slice(), i = +sb.dataset.igsabit; if (L[i]) { L[i] = Object.assign({}, L[i], { sabit: !L[i].sabit }); igOncekiYaz(L); } return; }
  const os = t.closest('[data-igosil]'); if (os) { const eski = igOnceki(), L = eski.slice(), i = +os.dataset.igosil; if (L[i]) { L.splice(i, 1); igSilinen = { tur: 'onceki', liste: eski }; igOncekiYaz(L); igDurum('Görsel kaldırıldı.', true); } return; }
});
igEl.addEventListener('change', e => {
  const t = e.target;
  if (t.matches('[data-iggunsec]')) { const o = tkOge(t.dataset.iggunsec), tk = o && (bul('takvim', o.id) || {}); if (!o || !gunD(t.value)) return; igGun = t.value; igHafta = igHaftaNo(t.value); igFlasId = o.id; tkYaz(o, t.value, tk.saat || ''); return; }
  if (t.matches('[data-igsaat]')) { const o = tkOge(t.dataset.igsaat), tk = o && bul('takvim', o.id); if (!o || !tk || !gunD(tk.gun)) return; tkYaz(o, tk.gun, t.value || ''); }
});
igEl.addEventListener('keydown', e => {
  const t = e.target;
  if (!t.matches) return;
  if (t.matches('.ig-ed[data-iged]')) {
    const id = t.dataset.iged, y0 = igY(id); let y = null;
    if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') y = y0 - (e.shiftKey ? 0.01 : 0.05);
    else if (e.key === 'ArrowDown' || e.key === 'ArrowRight') y = y0 + (e.shiftKey ? 0.01 : 0.05);
    else if (e.key === 'Home') y = 0; else if (e.key === 'End') y = 1; else if (e.key === 'Enter' || e.key === ' ') y = 0.5;
    if (y == null) return;
    e.preventDefault(); y = Math.max(0, Math.min(1, y)); igYBek[id] = y; igYUygula(id, y);
    clearTimeout(igYT); igYT = setTimeout(() => igYKaydet(id), 450);
    return;
  }
  if (t.matches('.ig-g[data-iggun]') && (e.key === 'ArrowLeft' || e.key === 'ArrowRight')) {
    e.preventDefault(); igGunSec(gunK(gunEkle(gunD(t.dataset.iggun), e.key === 'ArrowRight' ? 1 : -1)));
    const b = igEl.querySelector('.ig-g[data-iggun="' + igGun + '"]'); if (b) b.focus();
    return;
  }
  if (t.matches('[data-igf]') && e.key === 'Enter' && (t.tagName !== 'TEXTAREA' || e.metaKey || e.ctrlKey)) { e.preventDefault(); igProfilKaydet(); return; }
  if (e.key === 'Escape' && igDuzen) { igDuzen = false; igTaslak = null; igCiz(); }
});
igEl.addEventListener('pointerdown', e => {
  const ed = e.target.closest('.ig-ed[data-iged]'); if (!ed || ed.classList.contains('kapaksiz') || e.button > 0) return;
  e.preventDefault(); igEdTut = { id: ed.dataset.iged, el: ed, y: null };
  try { ed.setPointerCapture(e.pointerId); } catch (err) {}
  ed.classList.add('tut'); ed.focus({ preventScroll: true }); igEdHareket(e);
});
igEl.addEventListener('pointermove', e => { if (igEdTut) igEdHareket(e); });
igEl.addEventListener('pointerup', igEdBirak);
igEl.addEventListener('pointercancel', igEdBirak);
igEl.addEventListener('dblclick', e => { const ed = e.target.closest('.ig-ed[data-iged]'); if (!ed || ed.classList.contains('kapaksiz')) return; igYBek[ed.dataset.iged] = 0.5; igYUygula(ed.dataset.iged, 0.5); igYKaydet(ed.dataset.iged); });
// kapak dosyasını karta ya da ızgaradaki yerine sürükle bırak; panelde başka yere bırakılan dosya sayfayı açmasın
const igDosyaMi = e => !!(e.dataTransfer && Array.from(e.dataTransfer.types || []).includes('Files'));
igEl.addEventListener('dragover', e => {
  if (!igDosyaMi(e)) return;
  e.preventDefault();
  const d = e.target.closest('[data-igdrop]');
  e.dataTransfer.dropEffect = d ? 'copy' : 'none';
  $$('#shIg .surukle').forEach(n => { if (n !== d) n.classList.remove('surukle'); });
  if (d) d.classList.add('surukle');
});
igEl.addEventListener('dragleave', e => { const d = e.target.closest('[data-igdrop]'); if (d && !d.contains(e.relatedTarget)) d.classList.remove('surukle'); });
igEl.addEventListener('drop', e => {
  if (!igDosyaMi(e)) return;
  e.preventDefault();
  $$('#shIg .surukle').forEach(n => n.classList.remove('surukle'));
  const d = e.target.closest('[data-igdrop]'), f = e.dataTransfer.files && e.dataTransfer.files[0];
  if (d && f) igYukle(f, d.dataset.igdrop);
});
igHazir = true;
if (shAcik()) igCiz();
'''

# 1) CSS: son <style> bloğunun sonuna
i = s.rfind('</style>')
assert i > 0
s = s[:i] + CSS.lstrip('\n') + s[i:]

# 2) Shorts bölümünün sağına panel
degis('<section class="sh-shortlar" id="shShortlar" aria-label="Bu videonun shortları"></section>\n</main></div></section>',
      '<section class="sh-shortlar" id="shShortlar" aria-label="Bu videonun shortları"></section>\n</main><aside class="sh-ig" id="shIg" aria-label="Instagram önizlemesi"></aside></div></section>')

# 3) Veritabanı: iki yeni koleksiyon
degis("'denemeSonuc', 'kesit', 'tutma'];", "'denemeSonuc', 'kesit', 'tutma', 'kapak', 'instagram'];")

# 4) Claude'a gidecek: yeni kapak
degis("'sahne', 'deneme', 'denemeNot', 'kesit'];\nconst KOL_AD", "'sahne', 'deneme', 'denemeNot', 'kesit', 'kapak'];\nconst KOL_AD")
degis("denemeNot: 'deneme notu', kesit: 'kesit' };", "denemeNot: 'deneme notu', kesit: 'kesit', kapak: 'kapak' };")
degis("  if (it.kol === 'takvim') return 'takvim';\n", "  if (it.kol === 'takvim') return 'takvim';\n  if (it.kol === 'kapak') return 'ig:' + (d.short || d.id);\n")
degis("  if (h === 'marka') return 'Marka';\n", "  if (String(h).startsWith('ig:')) { const x = vbul(h.slice(3)); return 'Instagram, ' + (x ? 'Short ' + (x.no || '') : h.slice(3)); }\n  if (h === 'marka') return 'Marka';\n")
degis("  if (String(h).startsWith('shorts:')) { shAc(h.slice(7)); return; }\n", "  if (String(h).startsWith('shorts:')) { shAc(h.slice(7)); return; }\n  if (String(h).startsWith('ig:')) { igGit(h.slice(3)); return; }\n")

# 5) Veri değişince panel yenilenir
degis("  if (kol === 'takvim') { tkYenile(); if (G && G.tip === 'yayin') yayCiz(); } else if (takvimAcik()) takvimCiz();\n",
      "  if (kol === 'takvim' || kol === 'kapak' || kol === 'instagram') igYenile();\n  if (kol === 'takvim') { tkYenile(); if (G && G.tip === 'yayin') yayCiz(); } else if (takvimAcik()) takvimCiz();\n")
degis("function shYenile() { shSayac(); if (shAcik()) shCiz(); }", "function shYenile() { shSayac(); if (shAcik()) { shCiz(); igYenile(); } }")
degis("  if (ad === 'shorts') shCiz(); else if (!shv.paused) shv.pause();", "  if (ad === 'shorts') { shCiz(); igCiz(); } else if (!shv.paused) shv.pause();")

# 6) Shorts kısayolları (Boşluk, O, S, E, oklar) panelde çalışmasın
degis(".sh-mpop')) return;", ".sh-mpop,#shIg')) return;")

# 7) Modül, deneme kancasından önce; deneme kancası
degis("\nwindow.__pano = { veri, yenile,", "\n" + JS.strip('\n') + "\n\nwindow.__pano = { veri, yenile,")
degis("\nwindow.__pano.pgKop = ", "\nwindow.__pano.ig = () => ({ acik: igAcik, hafta: igHafta, gun: igGun, sekme: igSekme, duzen: igDuzen, izgara: $$('#shIg .ig-izg .ig-t').map(t => t.dataset.igs || (t.classList.contains('eski') ? 'eski' : 'yer')) });\nwindow.__pano.pgKop = ")

open(P, 'w', encoding='utf-8').write(s)
print('yama_insta: tamam', len(s.encode('utf-8')), 'bayt')
