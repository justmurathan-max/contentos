# Playground: yan liste varyasyonları (v1, 5 Aralık 2026)

Panodaki deneme: "yan liste" (23 Kasım). İstek: yan listenin varyasyonları, şu anki hali göze iyi gelmiyor.
Sonuç panoda Playground'da (Claude, v1): sırayla gösteren klip ve karşılaştırma panosu.

## Ne var
- `yan_liste_v1_pano.jpg`: şu anki hali ve dört yön yan yana.
- `yan_liste_v1_klip.mp4`: şu anki hali, A, B, C, D sırayla, her biri 2,5 sn (720p, panodaki klip).
- `cikti/`: tam boy kareler (1920x1080). `A.png`…`D.png` 3. madde söylenirken; `*-son.png` son madde söylenirken (taşma kontrolü). `mevcut.png` Ajan v19'dan (2:48,4).
- Dört yön: A büyük halka (bugünkü kuralın büyük, sade hali), B neon rakam (halka yok), C tek odak (söylenen madde büyük), D neon başlık (4A ışıktan, maddeler sıkı yığın).

## Nasıl çizilir
- `varyant.html#A` (B, C, D; sonuna `-son` eklenirse son madde). Arkadaki kare `plaka_1080.png`: Ajan Renkli V2, 3:06,5; 4K'dan 1,45 kat, yüz (1400, 380).
- `python3 ciz.py` kareleri `cikti/`ye yazar (Playwright, yerel sunucu). `python3 pano_yap.py` panoyu ve klibi yapar (içindeki `mevcut_168_4.png` yolu bulutta kaldı; `kaynak/` klasöründen verilmeli).
- Neon ışık ve yazı gölgesi `neon/neon.js`ten: motorun `motor/cizim/graf/neon` kopyası (5 Ara). Yazılar Inter ExtraBold ve Archivo Expanded (`fontlar/`).
- Sağ sınır 905 px: maddeler Berk'in omzunu geçmez; uzun madde B'de iki satıra iner, D'de boyu küçülür, C'de satırlara bölünür.

## Kaynak kareler
`../kaynak/`: Renkli V2'den temiz kareler (`plaka_*.png`), v19'dan şu anki hal (`mevcut_*.png`), seçim şeritleri.
