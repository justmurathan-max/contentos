# İnceleme panosu üretici: varsayılan hali ve araçların açık hali.
import sys
T = 298.7
pct = lambda x: f'{x / T * 100:.3f}'
def tc(s):
    s = int(round(s)); return f'{s // 60}:{s % 60:02d}'

KE_V1 = '/_blob/29a48d21917bd7d79bac17f4bbe080ef'
KE_ONCEKI = '/_blob/235c0d227685abf8701307cd971bbf6c'
AJ = '/_blob/c5bc8f1f39e948e05184f53d42f0213d'
SH11 = '/_blob/e869541721de3ce3c0075f534ba9a653'

anim = [('%99', 16.45, 23.84), ('Üç dâhi', 27.89, 39.23), ('Üç dâhi', 51.56, 64.60), ('Uyumsuz, dâhi', 73.20, 83.68),
 ('Düğmeler', 148.79, 161.55), ('Bileşik etki', 170.41, 181.68), ('Yarım dikişler', 203.71, 211.51), ('%3', 216.99, 223.56),
 ('Makaralar', 223.56, 231.54), ('Cep', 245.42, 255.06)]
ROWS = [
 ('Harita', [(272.75, 284.48, 'Harita ve bölüm kartı')], 'dolu'),
 ('Haber kartı', [(64.6, 71.2, 'Haber kartı, Forbes Türkiye')], 'dolu'),
 ('Siyah ekran', [(105.69, 115.36, 'Siyah ekran, iki kart')], 'dolu'),
 ('Yan metin', [(262.4, 268.79, 'Yan metin')], 'dolu'),
 ('Alt metin', [(126.82, 130.60, 'Alt metin'), (236.00, 239.92, 'Alt metin')], 'dolu'),
 ('Animasyon', [(a, b, n) for n, a, b in anim], 'dolu'),
 ('B-roll', [(43.96, 47.69, 'Saat mekanizması, eksik'), (137.56, 145.72, "Berk'in arşivi, eksik")], 'eksik'),
 ('Zoom', [(132.65, 137.09, 'Anlık zoom'), (191.0, 198.09, 'Anlık zoom'), (295.0, 298.7, 'Anlık zoom')], 'soluk'),
]
# v1'de yeni gelen yerler (değişiklik derlemesindeki yerler)
DEGISEN = [(64.6, 71.2), (105.69, 115.36), (126.82, 130.60), (132.65, 137.09), (191.0, 198.09), (236.0, 239.92), (262.4, 268.79), (295.0, 298.7)]
PLAY = 22.0

def ic(path, size=16, color='currentColor', sw=1.5):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 16 16" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>')
PEN = '<path d="M10.5 2.5l3 3L6 13H3v-3z"></path>'
MIC = '<rect x="5.5" y="1.5" width="5" height="8" rx="2.5"></rect><path d="M3 8a5 5 0 0 0 10 0M8 13v1.5"></path>'
DROP = '<path d="M8 2v7M5 6l3 3 3-3M2.5 10v3.5h11V10"></path>'
SPLIT = '<rect x="1.5" y="2.5" width="13" height="11" rx="1.5"></rect><path d="M8 2.5v11"></path>'

LOGO = ('<span role="img" aria-label="ContentOS" style="font-weight: 700; font-size: 13px; letter-spacing: 0.16em; white-space: nowrap">CONTENT'
        '<span aria-hidden="true" style="display: inline-block; width: 0.8em; height: 0.8em; margin: 0 0.08em 0 0; border-radius: 50%; vertical-align: -0.06em; '
        'background: radial-gradient(circle at 34% 30%, #FFB4AE 0%, #FD2D2D 42%, #A80000 100%)"></span>S</span>')
BTN2 = 'height: 38px; border: 1px solid #3A3733; border-radius: 6px; background: transparent; color: #F9F9F9; font: 600 13px Archivo, sans-serif; cursor: pointer'
ICONBTN = 'width: 30px; height: 30px; display: grid; place-items: center; border-radius: 6px; cursor: pointer; padding: 0'

def item(img, ad, durak, aktif, dikey=False):
    bg = '#1A1816' if aktif else 'transparent'
    thumb = (f'<span style="display: block; width: 56px; height: 32px; border-radius: 3px; background: #161513; overflow: hidden"><img src="{img}" alt="" style="display: block; width: 18px; height: 32px; margin: 0 auto; object-fit: cover"></span>'
             if dikey else f'<img src="{img}" alt="" style="display: block; width: 56px; height: 32px; object-fit: cover; border-radius: 3px">')
    return (f'<button type="button" style="display: grid; grid-template-columns: 56px minmax(0, 1fr); column-gap: 10px; align-items: center; width: 100%; padding: 8px; border: none; border-radius: 6px; background: {bg}; color: inherit; text-align: left; font-family: inherit; cursor: pointer">'
            f'{thumb}<span><span style="display: block; font-size: 13px; font-weight: 600">{ad}</span><span style="display: block; margin-top: 2px; font-size: 12px; color: #8C8784">{durak}</span></span></button>')

def harita(secili):
    RH, GAP = 10, 8
    H = len(ROWS) * RH + (len(ROWS) - 1) * GAP
    lab, trk = [], []
    for i, (ad, yer, st) in enumerate(ROWS):
        y = i * (RH + GAP); on = (ad == secili)
        lab.append(f'<button type="button" aria-pressed="{"true" if on else "false"}" style="position: absolute; left: 0; top: {y - 2}px; display: flex; align-items: center; gap: 6px; padding: 0; border: none; background: transparent; '
                   f'color: {"#F9F9F9" if on else "#8C8784"}; font: {"600" if on else "400"} 11px/14px Archivo, sans-serif; white-space: nowrap; cursor: pointer">'
                   f'<svg width="7" height="8" viewBox="0 0 7 8" aria-hidden="true"><path d="M0 0v8l7-4z" fill="{"#FD2D2D" if on else "#57534F"}"></path></svg>{ad}</button>')
        trk.append(f'<div style="position: absolute; left: 0; right: 0; top: {y}px; height: {RH}px; background: {"#24221F" if on else "#161513"}; border-radius: 2px">')
        for a, b, t in yer:
            if st == 'eksik':
                look = 'border: 1px dashed #8C8784; box-sizing: border-box'
            elif on:
                look = 'background: #FD2D2D'
            else:
                look = 'background: ' + ('#D0CACA' if st == 'dolu' else '#57534F')
            trk.append(f'<span title="{t}, {tc(a)}" style="position: absolute; left: {pct(a)}%; width: calc({pct(b - a)}% - 1px); top: 0; bottom: 0; {look}; border-radius: 1px"></span>')
        trk.append('</div>')
    return (f'<div role="group" aria-label="Türe göre izle" style="display: flex; margin-top: 20px; height: {H}px">\n'
            '<div style="width: 96px; flex: none; position: relative">\n' + '\n'.join(lab) + '\n</div>\n'
            '<div style="flex: 1; min-width: 0; position: relative">\n' + '\n'.join(trk) + '\n'
            f'<span aria-hidden="true" style="position: absolute; left: {pct(PLAY)}%; margin-left: -1px; top: -4px; width: 2px; height: {H + 8}px; background: #F9F9F9"></span>\n'
            '</div>\n</div>')

def ilerleme():
    duraklar = ['Kesim', 'Harita', 'Kareler', 'Önizleme', 'Video', 'Ses', 'Yayın']; cur = 3
    seg = ''.join(f'<span style="height: 6px; border-radius: 3px; background: {"#D0CACA" if i < cur else ("#E00500" if i == cur else "#24221F")}"></span>' for i in range(7))
    lbl = ''.join(f'<span style="{"color: #8C8784" if i < cur else ("color: #F9F9F9; font-weight: 600" if i == cur else "color: #57534F")}">{d}</span>' for i, d in enumerate(duraklar))
    return (f'<div role="progressbar" aria-label="Akış" aria-valuemin="0" aria-valuemax="7" aria-valuenow="{cur + 1}" aria-valuetext="Önizleme" style="margin-top: auto; padding-top: 24px">\n'
            f'<div style="display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); column-gap: 4px">{seg}</div>\n'
            f'<div style="display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); column-gap: 4px; margin-top: 8px; font-size: 12px">{lbl}</div>\n</div>')

def oynatici(karsilastir, cizim):
    if not karsilastir:
        return f'<img src="{KE_V1}" alt="İlk 5 dakika v1, 0:22" style="display: block; width: 100%; aspect-ratio: 16 / 9; object-fit: cover; border-radius: 6px; background: #000">'
    tag = 'position: absolute; top: 10px; padding: 3px 8px; border-radius: 4px; background: rgba(5, 5, 5, 0.72); font-size: 12px; font-weight: 600'
    c = ''
    if cizim:
        c = ('<svg aria-label="Kareye çizilen işaret" viewBox="0 0 672 378" preserveAspectRatio="none" style="position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none">'
             '<path d="M378 114 C 420 112, 434 160, 431 196 C 428 238, 404 262, 372 260 C 336 258, 322 222, 324 186 C 326 146, 346 118, 384 116" fill="none" stroke="#FD2D2D" stroke-width="3.5" stroke-linecap="round"></path></svg>')
    return ('<div style="position: relative; width: 100%; aspect-ratio: 16 / 9; border-radius: 6px; overflow: hidden; background: #000">'
            f'<img src="{KE_V1}" alt="v1, 0:22" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover">'
            f'<div style="position: absolute; top: 0; bottom: 0; left: 0; width: 44%; overflow: hidden"><img src="{KE_ONCEKI}" alt="Önceki sürüm, 0:22" style="display: block; width: 227.27%; height: 100%; object-fit: cover"></div>'
            f'{c}'
            '<div aria-hidden="true" style="position: absolute; top: 0; bottom: 0; left: 44%; width: 2px; margin-left: -1px; background: #F9F9F9"></div>'
            '<div aria-hidden="true" style="position: absolute; top: 50%; left: 44%; width: 28px; height: 28px; margin: -14px 0 0 -14px; border-radius: 50%; background: #F9F9F9; display: grid; place-items: center">'
            '<svg width="14" height="10" viewBox="0 0 14 10" aria-hidden="true"><path d="M4.5 1L1 5l3.5 4M9.5 1L13 5l-3.5 4" fill="none" stroke="#050505" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"></path></svg></div>'
            f'<span style="{tag}; left: 10px">Önceki</span><span style="{tag}; right: 10px">v1</span>'
            '</div>')

def tasima(degisen_acik, karsilastir):
    sw_bg, kn_l, kn_c = ('#E00500', '14px', '#FFFFFF') if degisen_acik else ('#2C2A27', '2px', '#8C8784')
    cmp_style = ('border: 1px solid #FD2D2D; background: #25100F; color: #FD2D2D' if karsilastir else 'border: 1px solid #3A3733; background: transparent; color: #F9F9F9')
    return ('<div style="display: flex; align-items: center; gap: 14px; margin-top: 14px">\n'
            '<button type="button" aria-label="Oynat" style="width: 32px; height: 32px; border-radius: 50%; border: none; background: #F9F9F9; display: grid; place-items: center; cursor: pointer"><svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z" fill="#050505"></path></svg></button>\n'
            '<span style="font-size: 14px; font-variant-numeric: tabular-nums">00:00:22:00 <span style="color: #57534F">/ 00:04:58:17</span></span>\n'
            f'<button type="button" role="switch" aria-checked="{"true" if degisen_acik else "false"}" style="margin-left: auto; display: flex; align-items: center; gap: 8px; padding: 0; border: none; background: transparent; color: #F9F9F9; font: 500 13px Archivo, sans-serif; cursor: pointer">'
            f'<span style="position: relative; width: 28px; height: 16px; border-radius: 8px; background: {sw_bg}"><span style="position: absolute; top: 2px; left: {kn_l}; width: 12px; height: 12px; border-radius: 50%; background: {kn_c}"></span></span>Yalnız değişenler</button>\n'
            f'<button type="button" aria-pressed="{"true" if karsilastir else "false"}" style="display: flex; align-items: center; gap: 7px; height: 30px; padding: 0 10px; border-radius: 6px; {cmp_style}; font: 500 13px Archivo, sans-serif; cursor: pointer">{ic(SPLIT, 14)}Önceki sürüm</button>\n'
            '</div>')

def tarama(degisen_acik):
    out = ['<div aria-hidden="true" style="position: relative; height: 4px; margin-top: 16px; border-radius: 2px; background: #2C2A27">']
    if degisen_acik:
        for a, b in DEGISEN:
            out.append(f'<span style="position: absolute; top: 0; bottom: 0; left: {pct(a)}%; width: {pct(b - a)}%; background: #FD2D2D; border-radius: 1px"></span>')
    else:
        out.append(f'<div style="width: {pct(PLAY)}%; height: 100%; border-radius: 2px; background: #F9F9F9"></div>')
        for a, b in DEGISEN:
            out.append(f'<span style="position: absolute; top: -4px; left: {pct(a)}%; width: 2px; height: 12px; margin-left: -1px; border-radius: 1px; background: #FD2D2D"></span>')
    out.append(f'<div style="position: absolute; left: {pct(PLAY)}%; top: -4px; width: 12px; height: 12px; margin-left: -6px; border-radius: 50%; background: #F9F9F9"></div>')
    out.append('</div>')
    return '\n'.join(out)

def sag(birakiliyor, kaydediyor):
    z1 = ('<div style="border: 1px dashed #3A3733; border-radius: 8px; padding: 12px">'
          f'<div style="display: flex; align-items: center; justify-content: space-between"><span style="font-size: 14px; font-weight: 600">Saat mekanizması, 0:44</span><span title="Dosyayı buraya bırak" style="color: #57534F">{ic(DROP)}</span></div>'
          f'<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 10px"><button type="button" style="{BTN2}">Klibi kullan</button><button type="button" style="{BTN2}">Berk kalsın</button></div></div>')
    if birakiliyor:
        z2 = ('<div style="border: 1px dashed #FD2D2D; border-radius: 8px; padding: 12px; background: #180808; display: flex; align-items: center; justify-content: space-between">'
              f'<span style="font-size: 14px; font-weight: 600">Berk\'in arşivi, 2:18</span><span style="display: flex; align-items: center; gap: 6px; color: #FD2D2D; font-size: 13px; font-weight: 600">{ic(DROP)}Bırak</span></div>')
    else:
        z2 = ('<div style="border: 1px dashed #3A3733; border-radius: 8px; padding: 12px; display: flex; align-items: center; justify-content: space-between">'
              f'<span style="font-size: 14px; font-weight: 600">Berk\'in arşivi, 2:18</span><span title="Dosyayı buraya bırak" style="color: #57534F">{ic(DROP)}</span></div>')
    chip = '<span style="padding: 1px 5px; border-radius: 3px; background: #25100F; color: #FD2D2D; box-shadow: inset 0 0 0 1px #5A1A17; font-size: 11px; font-weight: 700; font-variant-numeric: tabular-nums">0:22</span>'
    if kaydediyor:
        bars = [6, 10, 14, 9, 16, 12, 18, 8, 13, 17, 11, 7, 15, 12, 9, 14, 6, 10, 13, 8]
        dalga = ''.join(f'<span style="width: 3px; height: {h}px; border-radius: 2px; background: #FD2D2D"></span>' for h in bars)
        govde = (f'<div style="display: flex; align-items: center; gap: 10px; margin-top: 12px; height: 40px">'
                 f'<span style="width: 8px; height: 8px; border-radius: 50%; background: #FD2D2D; flex: none"></span>'
                 f'<span aria-label="Ses kaydı sürüyor" style="display: flex; align-items: center; gap: 3px">{dalga}</span>'
                 f'<span style="margin-left: auto; font-size: 13px; font-variant-numeric: tabular-nums">0:06</span></div>')
        pen = f'<button type="button" aria-label="Kareye çiz" aria-pressed="true" style="{ICONBTN}; border: 1px solid #5A1A17; background: #25100F; color: #FD2D2D">{ic(PEN)}</button>'
        mic = f'<button type="button" aria-label="Sesli not" aria-pressed="true" style="{ICONBTN}; border: none; background: #E00500; color: #FFFFFF">{ic(MIC)}</button>'
        gonder = f'<button type="button" style="width: 100%; margin-top: 8px; {BTN2}">Bitir ve gönder</button>'
    else:
        govde = '<textarea aria-label="Not" placeholder="Not yaz" rows="3" style="display: block; width: 100%; box-sizing: border-box; margin-top: 8px; padding: 0; border: none; background: transparent; color: #F9F9F9; font: 400 14px Archivo, sans-serif; resize: none; outline: none"></textarea>'
        pen = f'<button type="button" aria-label="Kareye çiz" style="{ICONBTN}; border: 1px solid #2C2A27; background: transparent; color: #8C8784">{ic(PEN)}</button>'
        mic = f'<button type="button" aria-label="Sesli not" style="{ICONBTN}; border: 1px solid #2C2A27; background: transparent; color: #8C8784">{ic(MIC)}</button>'
        gonder = f'<button type="button" style="width: 100%; margin-top: 8px; {BTN2}">Notu gönder</button>'
    kutu = (f'<div style="padding: 10px; border: 1px solid #2C2A27; border-radius: 8px; background: #050505">'
            f'<div style="display: flex; align-items: center; gap: 6px">{chip}<span style="margin-left: auto"></span>{pen}{mic}</div>{govde}</div>')
    return ('<aside aria-label="Seçimler" style="background: #0D0C0A; border-left: 1px solid #24221F; padding: 20px; display: flex; flex-direction: column; gap: 16px">\n'
            '<div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px"><h2 style="margin: 0; font-size: 18px; font-weight: 700">Önizleme</h2>'
            '<span style="padding: 2px 7px; border-radius: 4px; background: #1A1816; box-shadow: inset 0 0 0 1px #34312D; font-size: 12px; font-weight: 600">v1</span></div>\n'
            f'{z1}\n{z2}\n<div style="margin-top: 8px">{kutu}{gonder}</div>\n'
            '<button type="button" style="margin-top: auto; width: 100%; height: 44px; border: none; border-radius: 6px; background: #E00500; color: #FFFFFF; font: 700 15px Archivo, sans-serif; cursor: pointer">Onayla</button>\n'
            '</aside>')

def pano(baslik, karsilastir=False, cizim=False, degisen_acik=False, secili=None, birakiliyor=False, kaydediyor=False):
    return f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<title>{baslik}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width: 1280px; height: 900px; box-sizing: border-box; background: radial-gradient(1100px 620px at 100% 0%, #2B0606 0%, rgba(5, 5, 5, 0) 62%), #050505; color: #F9F9F9; font-family: Archivo, sans-serif; display: grid; grid-template-rows: 52px minmax(0, 1fr)">
<header style="display: flex; align-items: center; gap: 24px; padding: 0 20px; border-bottom: 1px solid #24221F">
{LOGO}
<span style="font-size: 14px; font-weight: 600">Kendini Eğit</span>
</header>
<div style="display: grid; grid-template-columns: 220px minmax(0, 1fr) 340px; min-height: 0">
<nav aria-label="Videolar" style="background: #0D0C0A; border-right: 1px solid #24221F; padding: 12px; display: flex; flex-direction: column; gap: 2px">
{item(KE_V1, 'Kendini Eğit', 'Önizleme', True)}
{item(AJ, 'Ajan', 'Video', False)}
{item(SH11, 'Short 11', 'Short', False, dikey=True)}
</nav>
<main style="padding: 24px; min-width: 0; display: flex; flex-direction: column">
{oynatici(karsilastir, cizim)}
{tasima(degisen_acik, karsilastir)}
{tarama(degisen_acik)}
{harita(secili)}
{ilerleme()}
</main>
{sag(birakiliyor, kaydediyor)}
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1280,"height":900}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''

if __name__ == '__main__':
    out = sys.argv[1]
    open(f'{out}/Inceleme.dc.html', 'w', encoding='utf-8').write(pano('2 İnceleme'))
    open(f'{out}/IncelemeAcik.dc.html', 'w', encoding='utf-8').write(
        pano('2b İnceleme, araçlar açık', karsilastir=True, cizim=True, degisen_acik=False, secili='Animasyon', birakiliyor=True, kaydediyor=True))
    print('ok')
