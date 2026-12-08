#!/usr/bin/env python3
"""2 Ara (arayüz 5): Ajan v17'nin zaman çizgisindeki animasyonlara küçük kare.
Önizleme, Video, Pilot ve Short ekranlarının sağındaki «Animasyonlar» panosu zaman çizgisi öğesinin `img` alanını
ya da Kareler'deki karesini (`kare`) gösterir. Kendini Eğit ve Short 11'in öğelerinde `kare` var; Ajan v17'de yok.
Bu betik Ajan'ın Video durağında Tam ekran ve Yan ve alt metin katmanlarının Berk dışındaki öğelerine
`img: medya/kare/ajan/<katman><sıra>.jpg` yazar (sıra katmanın içindeki sıra, 00'dan).
  python3 kod/veri_arayuz5.py        veri.json'a img alanları (yerinde; veri_1video.py'den sonra)
  python3 kod/veri_arayuz5.py kare   kareleri medya/v17 parçalarından çıkarır (Mac'te, ffmpeg; veri.json'a dokunmaz)
Prototip klasöründen çalışır; veri.json bir üst klasörde yoksa kod/veri.json okunur."""
import json, os, subprocess, sys

K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(K, 'veri.json')
if not os.path.exists(P):
    P = os.path.join(K, 'kod', 'veri.json')
veri = json.load(open(P, encoding='utf-8'))
aj = next(x for x in veri['videolar'] if x['id'] == 'ajan')
g = aj['duraklar']['video']
liste = []
for k in g['serit']['katmanlar']:
    if k['id'] not in ('tam', 'ust'):
        continue
    for i, o in enumerate(k['ogeler']):
        if o.get('tur') == 'berk':
            continue
        o['img'] = f"medya/kare/ajan/{k['id']}{i:02d}.jpg"
        a, b = o['a'], o['b']
        t = (a + b) / 2 if b - a <= 0.6 else min(max((a + b) / 2, a + 0.3), b - 0.3)
        liste.append((o['img'], t))

if len(sys.argv) > 1 and sys.argv[1] == 'kare':
    uz, parca = g.get('parcaUz', 180), g['parcalar']
    os.makedirs(os.path.join(K, 'medya', 'kare', 'ajan'), exist_ok=True)
    for img, t in liste:
        i = min(len(parca) - 1, int(t // uz))
        yerel = t - i * uz
        if yerel > uz - 0.25 and i + 1 < len(parca):   # parçanın son karesinde kare çıkmıyor: sonraki parçanın başı
            i, yerel = i + 1, 0.1
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{yerel:.2f}', '-i', os.path.join(K, parca[i]),
                        '-frames:v', '1', '-vf', 'scale=256:-2', '-q:v', '7', os.path.join(K, img)], check=True)
    print(len(liste), 'kare çıkarıldı')
else:
    json.dump(veri, open(P, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(len(liste), 'öğeye img yazıldı')
