#!/usr/bin/env python3
"""2 Ara (3 Ara: ön kamera): 1. video'nun ham kesimi panonun Kesim durağında (../veri.json, videolar tabanı).
5 Ara: Video durağı, v3 (bütün video 1080p, ön ve yan kamera, Rode sesi; açı haritası taslak 1): medya/1video_v3/v3_00–08.mp4 (640x360, 180 sn'lik parçalar),
şerit girdi/serit_1video.json (üreten Mac'te videolar/1-video/kurgu/pano/serit_1video.py).
Girdi: girdi/hamkesim_1video.json; üreten Mac'te videolar/1-video/kurgu/pano/veri_hamkesim.py.
Canlı durum (akis, sende, duraklar) veritabanındaki videolar/1-video belgesinde; buradaki taban yedektir."""
import json, os
K = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(K, '..', 'veri.json')
veri = json.load(open(V, encoding='utf-8'))
kes = json.load(open(os.path.join(K, 'girdi', 'hamkesim_1video.json'), encoding='utf-8'))
sp = os.path.join(K, 'girdi', 'script_1video.json')  # prompter scriptiyle karşılaştırma (Script görünümü)
if os.path.exists(sp):
    kes['script'] = json.load(open(sp, encoding='utf-8'))
taban = {"id": "1-video", "sira": 3, "ad": "1. video", "sure": "24:05", "akis": "kesim", "sende": ["kesim"], "varsayilan": "kesim",
         "duraklar": {"ham": {"tip": "ham", "surum": "Kontrol", "surumId": "k1"},
                      "kesim": {"tip": "kesim", "surum": "Ham kesim · ön kamera", "surumId": "ham2", "onay": "1-video__kesim__ham2"}},
         "kesim": kes}
sp = os.path.join(K, 'girdi', 'serit_1video.json')
if os.path.exists(sp):
    taban["akis"] = "video"; taban["sende"] = ["kesim", "video"]; taban["varsayilan"] = "video"
    taban["duraklar"]["video"] = {"tip": "oynatici", "src": "medya/1video_v3/v3_00.mp4", "surum": "v3 · 1080p", "surumId": "v3",
                                  "ek": "Bütün video, 1080p: ön ve yan kamera, açı haritası taslak 1, ses Rode kaydından (animasyon yok). Kısa önizleme senin isteğinle atlandı.",
                                  "onay": "1-video__video__v3", "parcalar": [f"medya/1video_v3/v3_{i:02d}.mp4" for i in range(9)], "parcaUz": 180,
                                  "toplam": 1445.34, "serit": json.load(open(sp, encoding='utf-8'))}
veri['videolar'] = [x for x in veri['videolar'] if x['id'] != '1-video'] + [taban]
json.dump(veri, open(V, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('1-video tabanı:', len(kes['kesimler']), 'kesim,', len(kes['seg']), 'parça')
