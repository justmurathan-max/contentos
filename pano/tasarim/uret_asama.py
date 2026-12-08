# Aşamanın içi: düğüme tıklayınca açılan sayfa (üç örnek) — statik işaretleme
import html, json
R = '/mnt/user-data/outputs/artifacts/b798e1e2/project/'
e = lambda s: html.escape(s, quote=True)
INK, INK2, SOL, C1, C2, C3, C4, YUZ, YUZ2, KIR, KIRD = '#F9F9F9', '#D0CACA', '#8C8784', '#24221F', '#2C2A27', '#34312D', '#3A3733', '#0D0C0A', '#161513', '#FD2D2D', '#E00500'
FONT = 'Archivo, system-ui, sans-serif'
B = {'ke': '/_blob/74c3eeef1070c4ea1b5be4f81d9c7b1c', 's01': '/_blob/cce899849ea9fd8363cd0bc6331b437d', 's11': '/_blob/02746a291d82a665e2e8a3b044307bf0', 's04': '/_blob/358bba5807da80a06b92258390b9eca1'}
CHECK = lambda n=12: f'<svg width="{n}" height="{n}" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 6.3l2.3 2.3 4.7-5" fill="none" stroke="#111111" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
OK = '<svg width="14" height="14" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"></path></svg>'

def nav_b(ad, rozet=''):
    r = f'<span style="min-width: 20px; height: 20px; margin-left: 6px; padding: 0 6px; border-radius: 10px; background: {KIRD}; color: #FFFFFF; font-size: 11px; font-weight: 700; display: inline-grid; place-items: center; box-sizing: border-box">{rozet}</span>' if rozet else ''
    return f'<button type="button" style="display: inline-flex; align-items: center; height: 52px; padding: 0 10px; border: 0; background: none; color: {SOL}; font: 500 15px/1 {FONT}; cursor: pointer">{ad}{r}</button>'
UST = (f'<header style="display: flex; align-items: center; flex-wrap: wrap; gap: 0 24px; min-height: 52px; padding: 0 20px; border-bottom: 1px solid {C1}; box-sizing: border-box">'
       f'<a href="Main.dc.html" aria-label="ContentOS: panoya dön" style="display: inline-flex; align-items: center; height: 52px; padding: 0 2px; color: {INK}; font: 800 15px/1 {FONT}; letter-spacing: 0.14em; text-decoration: none">CONTENT<span aria-hidden="true" style="display: inline-block; width: 11px; height: 11px; margin: 0 2px; border-radius: 50%; background: {KIRD}"></span>S</a>'
       f'<nav aria-label="Ekranlar" style="display: flex; flex-wrap: wrap">{nav_b("İnceleme")}{nav_b("Shorts", "13")}{nav_b("Marka")}{nav_b("Takvim")}{nav_b("Playground")}</nav>'
       f'<div style="margin-left: auto; display: flex; align-items: center; gap: 8px; padding: 9px 0">'
       f'<button type="button" style="display: inline-flex; align-items: center; gap: 8px; height: 34px; padding: 0 5px 0 12px; border: 1px solid {KIRD}; border-radius: 17px; background: rgba(224, 5, 0, 0.12); color: {INK}; font: 600 13px/1 {FONT}; cursor: pointer">Sıradaki<span style="min-width: 24px; height: 24px; padding: 0 7px; border-radius: 12px; background: {KIRD}; color: #FFFFFF; font-size: 12px; display: inline-grid; place-items: center; box-sizing: border-box">24</span></button>'
       f'<button type="button" style="display: inline-flex; align-items: center; height: 34px; padding: 0 12px; border: 1px solid {C2}; border-radius: 17px; background: none; color: {INK2}; font: 600 13px/1 {FONT}; cursor: pointer">Claude\'a gidecek</button></div></header>')

def kirinti(parcalar):   # [(ad, href|None)], sonuncu bulunulan yer
    h = []
    for i, (ad, href) in enumerate(parcalar):
        if i: h.append(f'<span aria-hidden="true" style="color: {C4}">›</span>')
        if i == len(parcalar) - 1: h.append(f'<span aria-current="page" style="color: {INK}; font-weight: 600">{e(ad)}</span>')
        elif href: h.append(f'<a href="{href}" style="color: {INK2}; text-decoration: underline; text-decoration-color: {C4}; text-underline-offset: 4px">{e(ad)}</a>')
        else: h.append(f'<span style="color: {INK2}">{e(ad)}</span>')
    return f'<nav aria-label="Konum" style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px; font-size: 13px">{"".join(h)}</nav>'

def ikon(d):
    if d == 'b': return f'<span style="width: 22px; height: 22px; border-radius: 50%; background: {INK2}; display: grid; place-items: center; flex: none">{CHECK(11)}</span>'
    if d == 's': return f'<span style="width: 22px; height: 22px; border-radius: 50%; background: {KIRD}; display: grid; place-items: center; flex: none; box-shadow: 0 0 0 4px rgba(224, 5, 0, 0.2)"><span style="width: 7px; height: 7px; border-radius: 50%; background: #FFFFFF"></span></span>'
    return f'<span style="width: 22px; height: 22px; display: grid; place-items: center; flex: none"><span style="width: 14px; height: 14px; border-radius: 50%; border: 2px solid {C4}; background: {YUZ}; box-sizing: border-box"></span></span>'

def asama_listesi(asamalar):   # (ad, durum, alt, href, secili)
    li = []
    for ad, d, alt, href, secili in asamalar:
        renk = KIR if d == 's' else SOL
        ic = (f'{ikon(d)}<span style="display: flex; flex-direction: column; gap: 1px; min-width: 0"><span style="font-size: 14px; font-weight: {700 if secili else 600}; color: {INK if secili or d == "s" else INK2}">{e(ad)}</span>'
              f'<span style="font-size: 12px; color: {renk}; font-weight: {600 if d == "s" else 400}">{e(alt)}</span></span>')
        stil = f'position: relative; display: flex; align-items: center; gap: 12px; width: 100%; padding: 10px 12px; border: 0; border-radius: 8px; background: {YUZ2 if secili else "transparent"}; color: inherit; font: inherit; text-align: left; text-decoration: none; box-sizing: border-box; cursor: pointer'
        cur = ' aria-current="step"' if secili else ''
        oge = f'<a href="{href}"{cur} style="{stil}">{ic}</a>' if href else f'<button type="button"{cur} style="{stil}">{ic}</button>'
        li.append(f'<li style="list-style: none">{oge}</li>')
    cizgi = f'<span aria-hidden="true" style="position: absolute; left: 22px; top: 24px; bottom: 24px; width: 2px; background: {C2}"></span>'
    return f'<ol aria-label="Bu videonun aşamaları" style="position: relative; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 2px">{cizgi}{"".join(li)}</ol>'

def pil(metin, kir):
    return f'<span style="display: inline-flex; align-items: center; height: 26px; padding: 0 11px; border-radius: 13px; background: {KIRD if kir else C2}; color: {"#FFFFFF" if kir else INK2}; font-size: 12px; font-weight: 700">{e(metin)}</span>'
def kutu(ic, ek=''):
    return f'<div style="padding: 18px; border: 1px solid {C1}; border-radius: 12px; background: rgba(13, 12, 10, 0.72); box-sizing: border-box; {ek}">{ic}</div>'
def birincil(metin, href=None):
    stil = f'display: flex; align-items: center; justify-content: center; gap: 8px; width: 100%; min-height: 46px; padding: 0 16px; border: 0; border-radius: 10px; background: {KIRD}; color: #FFFFFF; font: 700 15px/1 {FONT}; text-decoration: none; box-sizing: border-box; cursor: pointer'
    return f'<a href="{href}" style="{stil}">{e(metin)}</a>' if href else f'<button type="button" style="{stil}">{e(metin)}</button>'
def ikincil(metin, href=None):
    stil = f'display: inline-flex; align-items: center; justify-content: center; gap: 8px; min-height: 44px; padding: 0 16px; border: 1px solid {C3}; border-radius: 10px; background: none; color: {INK}; font: 600 14px/1 {FONT}; text-decoration: none; box-sizing: border-box; cursor: pointer'
    return f'<a href="{href}" style="{stil}">{e(metin)}{OK}</a>' if href else f'<button type="button" style="{stil}">{e(metin)}</button>'
def not_alani(etiket, ipucu):
    return (f'<label style="display: flex; flex-direction: column; gap: 8px; font-size: 12px; font-weight: 600; color: {SOL}">{e(etiket)}'
            f'<textarea placeholder="{e(ipucu)}" style="min-height: 96px; padding: 12px; border: 1px solid {C2}; border-radius: 10px; background: {YUZ}; color: {INK}; font: 400 14px/1.45 {FONT}; resize: vertical; box-sizing: border-box"></textarea></label>')
def baslik(ad, pil_html, aciklama):
    return (f'<div style="display: flex; flex-direction: column; gap: 8px"><div style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px">'
            f'<h1 style="margin: 0; font-size: 30px; font-weight: 800; letter-spacing: -0.01em; color: {INK}">{e(ad)}</h1>{pil_html}</div>'
            f'<p style="margin: 0; max-width: 720px; font-size: 14px; color: {SOL}">{e(aciklama)}</p></div>')
def kucuk_baslik(t, alt=''):
    a = f'<span style="font-weight: 400; color: {SOL}"> · {e(alt)}</span>' if alt else ''
    return f'<h2 style="margin: 0 0 12px; font-size: 15px; font-weight: 700; color: {INK}">{e(t)}{a}</h2>'

def sayfa(baslik_t, kir, sol, orta, sag, h):
    govde = (f'<div style="min-height: {h}px; background: radial-gradient(1100px 620px at 100% 0%, #2B0606 0%, rgba(5, 5, 5, 0) 62%), #050505; color: {INK}; font-family: {FONT}; font-size: 15px; line-height: 1.45">'
             + UST + f'<main style="max-width: 1440px; margin: 0 auto; padding: 20px 24px 48px; box-sizing: border-box; display: flex; flex-direction: column; gap: 18px">' + kir
             + f'<div style="display: flex; flex-wrap: wrap; align-items: flex-start; gap: 24px">'
             + f'<aside aria-label="Video ve aşamaları" style="flex: 1 1 240px; max-width: 280px; display: flex; flex-direction: column; gap: 14px">{sol}</aside>'
             + f'<section style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 18px">{orta}</section>'
             + f'<aside aria-label="Bu aşamada yapılacak" style="flex: 1 1 280px; max-width: 330px; display: flex; flex-direction: column; gap: 14px">{sag}</aside>'
             + '</div></main></div>')
    return f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<title>{e(baslik_t)}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#050505}}
a{{color:#D0CACA}}a:hover{{color:#F9F9F9}}
</style>
</helmet>
{govde}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''

def ke_kart():
    return (f'<div style="display: flex; flex-direction: column; gap: 6px"><img src="{B["ke"]}" alt="Kendini Eğit kapağı" style="width: 100%; aspect-ratio: 16 / 9; object-fit: cover; border-radius: 10px; border: 1px solid {C1}">'
            f'<span style="font-size: 16px; font-weight: 700">Kendini Eğit</span><span style="font-size: 12px; color: {SOL}">28:23 · <span style="color: {KIR}; font-weight: 600">2 iş sende</span></span></div>')
def ke_asamalar(secili):
    L = [('Ham', 'b', 'Bitti', None), ('Kesim', 's', 'Sende · kesimleri seç', 'KE-Kesim.dc.html'), ('Harita', 'b', 'Bitti', None), ('Kareler', 'b', 'Bitti', None),
         ('Önizleme', 's', 'Sende · önizlemeyi izle', None), ('Video', 'r', 'Sırada', None), ('Ses', 'r', 'Sırada · Video onayından sonra', 'KE-Ses.dc.html'), ('Yayın', 'r', 'Sırada', None)]
    return [(a, d, alt, (None if a == secili else href), a == secili) for a, d, alt, href in L]

# ---------- 1) Kendini Eğit › Kesim (sende) ----------
KES = [
    (1, '5:14', '15,9', 'Ek örnek; okulun yöntemi bir önceki cümlede anlatıldı.', 'Önce problemimi sor.',
     ['Birden fazlaysa hangisiyle başlayacağımı seçmeme yardım et.', 'Sonra seviyemi ve haftalık vaktimi öğren.', 'Yeterli bilgin olunca soru sormayı bırak.'], 'İkinci, netleştir.'),
    (2, '5:39', '10,3', 'Önceki cümleyi tekrar ediyor: sabah hemen kullanırsın.', 'Hangi sırayla öğrenmeliyim?',
     ['Neyi şimdilik sonraya bırakabilirim?', 'Öğrendiğimi neyle kanıtlayacağım?', 'Anladım, kanıt sayılmaz.'], 'Gösterebileceğin bir çıktı olsun.'),
    (3, '7:48', '7,6', 'Ek örnek; «İyi bir danışman önce seni tanır» tek başına yetiyor.', 'Ve öğrendiğini neyle kanıtlayacaksın?',
     ['Katılmadığın bir yer varsa şimdi düzelt.', 'Onaylarsan araştırma kısmına geçecek.'], 'Sonunda, elinde 6 haftalık bir plan ve bir kaynak tablosu olacak.'),
]
def kesim_karti(no, zc, sn, neden, once, kes, sonra):
    satir = lambda t, k: (f'<span style="text-decoration: line-through; text-decoration-color: {KIR}; text-decoration-thickness: 2px; color: #E7A3A0">{e(t)}</span>' if k else f'<span style="color: {INK2}">{e(t)}</span>')
    metin = ' '.join([satir(once, False)] + [satir(t, True) for t in kes] + [satir(sonra, False)])
    return kutu(f'<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px 14px; margin-bottom: 12px">'
                f'<span style="width: 26px; height: 26px; border-radius: 50%; background: {KIRD}; color: #FFFFFF; font-size: 12px; font-weight: 700; display: grid; place-items: center">{no}</span>'
                f'<span style="font-size: 14px; font-weight: 700">{zc}</span><span style="font-size: 13px; color: {KIR}; font-weight: 600">−{sn} sn</span>'
                f'<span style="flex: 1 1 260px; font-size: 13px; color: {SOL}">{e(neden)}</span>'
                f'<span role="group" aria-label="Kesim {no}" style="display: inline-flex; border: 1px solid {C3}; border-radius: 9px; overflow: hidden">'
                f'<button type="button" aria-pressed="true" style="min-height: 34px; padding: 0 12px; border: 0; background: {C2}; color: {INK}; font: 600 13px/1 {FONT}; cursor: pointer">Kesilsin</button>'
                f'<button type="button" aria-pressed="false" style="min-height: 34px; padding: 0 12px; border: 0; border-left: 1px solid {C3}; background: none; color: {SOL}; font: 600 13px/1 {FONT}; cursor: pointer">Kalsın</button></span></div>'
                f'<p style="margin: 0; font-size: 16px; line-height: 1.75">{metin}</p>')
ozet = (f'<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 1px; border: 1px solid {C1}; border-radius: 12px; overflow: hidden; background: {C1}">'
        + ''.join(f'<div style="padding: 14px 16px; background: {YUZ}"><div style="font-size: 12px; color: {SOL}">{a}</div><div style="margin-top: 2px; font-size: 20px; font-weight: 700; color: {r}">{b}</div></div>'
                  for a, b, r in [('Öneri', '16', INK), ('Seçili', '16', INK), ('Kazanç', '−3:43', KIR), ('Süre', '28:23 → 24:41', INK)]) + '</div>')
orta1 = (baslik('Kesim', pil('Sende', True), 'Claude scripti okuyup 16 kesim önerdi. Her birini tek tıkla tut ya da at; toplam süre o anda değişir.') + ozet
         + ''.join(kesim_karti(*k) for k in KES)
         + f'<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px; color: {SOL}; font-size: 14px">13 öneri daha, scriptin geri kalanında. {ikincil("Bütün scripti göster")}</div>')
sag1 = (kutu(f'<div style="font-size: 12px; font-weight: 600; color: {SOL}">Kesimden sonra</div><div style="margin-top: 4px; font-size: 40px; font-weight: 800; letter-spacing: -0.02em">24:41</div>'
             f'<div style="font-size: 13px; color: {SOL}">28:23\'ten −3:43 · 16 kesim</div><div style="height: 14px"></div>{birincil("Kesimi onayla")}'
             f'<p style="margin: 12px 0 0; font-size: 13px; color: {SOL}">Onaylayınca Claude seçtiğin kesimleri uygular; yeni sürüm panoya gelir.</p>')
        + kutu(not_alani("Claude'a not", 'Kesimle ilgili söylemek istediğin…')))
sol1 = ke_kart() + asama_listesi(ke_asamalar('Kesim'))
open(R + 'KE-Kesim.dc.html', 'w', encoding='utf-8').write(sayfa('Kendini Eğit · Kesim', kirinti([('Pano', 'Main.dc.html'), ('Kendini Eğit', None), ('Kesim', None)]), sol1, orta1, sag1, 1080))

# ---------- 2) Kendini Eğit › Ses (sırada): aşamanın kendi boş hali ----------
BOL = ['Giriş', '1 Seç', '2 Sindir', '3 Uygula', '4 Ustalaş', 'Kapanış']
muzik = (kucuk_baslik('Müzik', 'bölüm başlarında değişir')
         + '<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px">'
         + ''.join(f'<div style="min-height: 92px; padding: 14px; border: 1px dashed {C4}; border-radius: 10px; display: flex; flex-direction: column; justify-content: space-between; box-sizing: border-box">'
                   f'<span style="font-size: 14px; font-weight: 700">{e(b)}</span><span style="font-size: 12px; color: {SOL}">Parça önerisi Video onayından sonra gelir</span></div>' for b in BOL)
         + f'</div><p style="margin: 12px 0 0; font-size: 13px; color: {SOL}">Epidemic Sound\'dan. Geçiş 15 saniye; müzik konuşmanın 22 dB altında, siyah ekranın altında kısılmaz.</p>')
EF = ['Tam ekrana giriş: flanger', "Berk'e dönüş: tık", 'Haber: dijital tık, hafif hava', 'Yan metin: kayma', 'Öğe belirince: yumuşak tok', 'Alt metin, zoom, kapanış: sessiz']
efekt = (kucuk_baslik('Efektler', 'kanalın ses sözlüğü kendiliğinden uygulanır')
         + '<div style="display: flex; flex-wrap: wrap; gap: 8px">' + ''.join(f'<span style="display: inline-flex; align-items: center; min-height: 32px; padding: 0 12px; border: 1px solid {C2}; border-radius: 16px; font-size: 13px; color: {INK2}">{e(x)}</span>' for x in EF) + '</div>')
SENDEN = ['Müzik parçalarını dinleyip seç', 'Yeni öğe tiplerinin sesini seç (varsa)', 'Karışımı dinle ve onayla']
senden = (kucuk_baslik('Senden istenecek') + '<ul style="margin: 0; padding: 0; display: flex; flex-direction: column; gap: 10px">'
          + ''.join(f'<li style="list-style: none; display: flex; align-items: center; gap: 12px; font-size: 14px; color: {INK2}"><span aria-hidden="true" style="width: 18px; height: 18px; border: 2px solid {C4}; border-radius: 5px; box-sizing: border-box; flex: none"></span>{e(x)}</li>' for x in SENDEN) + '</ul>')
orta2 = (baslik('Ses', pil('Sırada', False), 'Video onaylanınca tek tur: efektler kanalın sözlüğüyle yerleşir, müzik bölüm başlarında değişir. Senden yalnız müzik ve yeni öğe tiplerinin sesi istenir.')
         + kutu(muzik) + kutu(efekt) + kutu(senden))
zincir = (f'<ol style="margin: 12px 0 0; padding: 0; display: flex; flex-direction: column; gap: 10px">'
          + ''.join(f'<li style="list-style: none; display: flex; align-items: center; gap: 10px; font-size: 14px">{ikon(d)}<span style="display: flex; flex-direction: column"><span style="font-weight: 600; color: {INK}">{a}</span><span style="font-size: 12px; color: {KIR if d == "s" else SOL}">{b}</span></span></li>'
                    for a, d, b in [('Önizleme', 's', 'Sende · önce bunu bitir'), ('Video (1080p)', 'r', 'Sırada'), ('Ses', 'r', 'Burada açılır')]) + '</ol>')
sag2 = (kutu(f'<div style="font-size: 12px; font-weight: 600; color: {SOL}">Ne zaman açılır</div><div style="margin-top: 4px; font-size: 18px; font-weight: 700">Video onaylanınca</div>{zincir}'
             f'<p style="margin: 14px 0 0; font-size: 13px; color: {SOL}">Claude karışımı hazırlar; seçenekleri burada dinleyip seçersin.</p><div style="height: 14px"></div>{ikincil("Önizlemeye git")}'))
sol2 = ke_kart() + asama_listesi(ke_asamalar('Ses'))
open(R + 'KE-Ses.dc.html', 'w', encoding='utf-8').write(sayfa('Kendini Eğit · Ses', kirinti([('Pano', 'Main.dc.html'), ('Kendini Eğit', None), ('Ses', None)]), sol2, orta2, sag2, 1080))

# ---------- 3) Ajan › Short 04 › Tarz (sende) ----------
s04_kart = (f'<div style="display: flex; gap: 12px; align-items: flex-start"><img src="{B["s04"]}" alt="Short 04 karesi" style="width: 64px; height: 114px; object-fit: cover; border-radius: 8px; border: 1px solid {C1}; flex: none">'
            f'<div style="display: flex; flex-direction: column; gap: 4px; min-width: 0"><span style="font-size: 16px; font-weight: 700">Short 04</span>'
            f'<span style="font-size: 13px; color: {INK2}">80 kişilik ekip yönettim, şimdi ajanlarla çalışıyorum</span><span style="font-size: 12px; color: {SOL}">Ajan\'dan · 62 sn</span></div></div>')
S_AS = [('Kesit', 'b', 'Bitti', False), ('Tarz', 's', 'Sende · tarz seç', True), ('Kareler', 'r', 'Sırada', False), ('Pilot', 'r', 'Sırada', False), ('Short', 'r', 'Sırada', False), ('Yayın', 'r', 'Sırada', False)]
sol3 = s04_kart + asama_listesi([(a, d, alt, None, s) for a, d, alt, s in S_AS])
TARZ = [('Tarz 1 · Reklam dili', 'Koyu oda, büyük altyazı, vurgu yazıları ve ikon kartları. FounderOS reklamlarının dili.', 'Örnek: Short 01', B['s01'], False, ''),
        ('Tarz 2 · Split screen', 'Baştan sona üstte motion paneli, altta Berk; Berk\'in başı panelin önünde.', 'Örnek: bu kesitten önizleme', B['s04'], True, 'Önizleme onay bekliyor'),
        ('Tarz 3 · Hook\'ta Berk', 'Berk yalnız girişte görünür, sonra video akan motion olarak sürer. Ses efekti ve müzik yok.', 'Örnek: Short 11', B['s11'], False, '')]
def tarz_karti(ad, aciklama, ornek, img, onerim, uyari):
    cer = f'border: 1px solid {INK2 if onerim else C1}'
    etiket = f'<span style="position: absolute; top: 10px; left: 10px; display: inline-flex; align-items: center; height: 24px; padding: 0 9px; border-radius: 12px; background: {KIRD}; color: #FFFFFF; font-size: 11px; font-weight: 700">Önerim</span>' if onerim else ''
    uy = f'<span style="font-size: 12px; color: {KIR}; font-weight: 600">{e(uyari)}</span>' if uyari else ''
    return (f'<div style="flex: 1 1 220px; min-width: 0; display: flex; flex-direction: column; gap: 10px; padding: 12px; {cer}; border-radius: 12px; background: rgba(13, 12, 10, 0.72); box-sizing: border-box">'
            f'<div style="position: relative"><img src="{img}" alt="{e(ad)} örneği" style="width: 100%; aspect-ratio: 9 / 16; max-height: 360px; object-fit: cover; border-radius: 8px; display: block">{etiket}'
            f'<span aria-hidden="true" style="position: absolute; left: 50%; top: 50%; width: 52px; height: 52px; margin: -26px 0 0 -26px; border-radius: 50%; background: rgba(249, 249, 249, 0.92); display: grid; place-items: center"><svg width="16" height="16" viewBox="0 0 14 14"><path d="M3.5 1.8v10.4L12 7z" fill="#050505"></path></svg></span></div>'
            f'<span style="font-size: 15px; font-weight: 700">{e(ad)}</span><span style="font-size: 13px; color: {INK2}">{e(aciklama)}</span><span style="font-size: 12px; color: {SOL}">{e(ornek)}</span>{uy}'
            f'<button type="button" aria-pressed="{"true" if onerim else "false"}" style="min-height: 44px; margin-top: auto; border: 1px solid {INK2 if onerim else C3}; border-radius: 10px; background: {C2 if onerim else "none"}; color: {INK}; font: 600 14px/1 {FONT}; cursor: pointer">Bu tarzla yap</button></div>')
orta3 = (baslik('Tarz', pil('Sende', True), 'Üç tarzın örneğini izle, birini seç. Seçmezsen önerimle onaylanır; art arda aynı tarz önerilmez.')
         + '<div style="display: flex; flex-wrap: wrap; gap: 14px">' + ''.join(tarz_karti(*t) for t in TARZ) + '</div>')
sag3 = (kutu(f'<div style="font-size: 12px; font-weight: 600; color: {SOL}">Önerim</div><div style="margin-top: 4px; font-size: 20px; font-weight: 800">Tarz 2 · Split screen</div>'
             f'<p style="margin: 8px 0 0; font-size: 14px; color: {INK2}">Tarz 2 önizlemesi bu kesitten; panel hazır.</p><div style="height: 14px"></div>{birincil("Tarzı onayla")}'
             f'<p style="margin: 12px 0 0; font-size: 13px; color: {SOL}">Onaylayınca tarz tablosuna yazılır; sıradaki aşama Kareler.</p>')
        + kutu(not_alani("Claude'a not", 'Tarz ya da kesitle ilgili söylemek istediğin…')))
open(R + 'S04-Tarz.dc.html', 'w', encoding='utf-8').write(sayfa('Ajan · Short 04 · Tarz', kirinti([('Pano', 'Main.dc.html'), ('Ajan', None), ('Short 04', None), ('Tarz', None)]), sol3, orta3, sag3, 1080))

# ---------- tuval dizini: yeni satır, başlık notu ----------
c = json.load(open(R + 'canvas.json', encoding='utf-8'))
y = 1200 + 460
for i, (f, t) in enumerate([('KE-Kesim.dc.html', 'Kendini Eğit › Kesim (sende)'), ('KE-Ses.dc.html', 'Kendini Eğit › Ses (sırada)'), ('S04-Tarz.dc.html', 'Ajan › Short 04 › Tarz (sende)')]):
    c['boards'][f] = {'x': i * 1520, 'y': y, 'w': 1440, 'h': 1080, 'title': t, 'expand': 'fill', 'is_interactive': True}
    if f not in c['order']: c['order'].append(f)
c['boards']['Main.dc.html']['is_interactive'] = True
c['notes']['asama'] = {'x': 0, 'y': 1360, 'text': 'Aşamanın içi: düğüme tıklayınca açılan sayfa', 'kind': 'title1', 'maxW': 4480}
c['launch'] = {'view': 'canvas'}
json.dump(c, open(R + 'canvas.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('yazıldı', [len(open(R + f, encoding='utf-8').read()) for f in ('KE-Kesim.dc.html', 'KE-Ses.dc.html', 'S04-Tarz.dc.html')], c['order'])
