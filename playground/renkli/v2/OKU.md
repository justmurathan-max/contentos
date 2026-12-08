# Playground: renkli ve kalın animasyon, v2 (5 Aralık 2026)

Murathan v1 için: "gayet iyi fakat bu da çok renkli, birkaç daha az sayıda renkli halini dene."

## Dört hal (hareket, kamera ve ses v1 ile aynı)
- A · Tek renk (mor #8A6BFF), gümüş ikon. İkonlar kütüphanenin fırınından (`firin.py --stil gumus`, Noto 3D): robot, beyin, hedef, roket, büyüteç.
- B · İki renk (pembe #FF4FC8 ve mor), gümüş ikon.
- C · Beyaz neon (Sedef), renkli ikon (Fluent 3D, v1'dekiler). Renk yalnız ikonlarda.
- D · Tek renk (mor), renkli ikon.

## Dosyalar
- `renkli_dongu_v2_dortlu.mp4`: dördü 2x2, aynı anda (panodaki klip). `renkli_dongu_v2_kare.jpg`: aynı an, dört kare.
- `renkli_dongu_v2A_1080.mp4` … `renkli_dongu_v2D_1080.mp4`: her biri tek başına, 1080p, v19 sesiyle.
- `renkli_dongu_v2.html#A` (B, C, D): sahne; renk ayarları sayfanın başındaki `KONF` içinde.
- `ikon_gumus/`: fırından çıkan gümüş ikonlar (kare kırpılmış, 384 px). Fırının tam çıktısı (gölge ve parlama katmanları) `../kaynak/ikon_gumus/`.

## Nasıl çizilir
Sayfa `neon/`, `fontlar/`, `ikon/` (v1 klasöründe) ve `bg/` (duman zemini, `../kaynak/duman.mp4`'ten ileri-geri 300 kare) bekler.
`python3 kare_ciz.py "renkli_dongu_v2.html#A" A 0 295` (B, C, D için de), sonra `python3 dortlu_yap.py`.
