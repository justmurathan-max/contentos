# Playground: yan liste v2, B hareketli (5 Aralık 2026)

Murathan v1'deki dört yönden B'yi (neon rakam) seçti: "B olabilir". Bu klasör B'nin hareketli hali.

## Ne var
- `yan_liste_B_v2_1080.mp4`: Ajan'daki 4A anı (Renkli V2 179,60–191,24 sn = v19 2:38,7–2:50,4), 1080p, v19'un sesiyle (dudak eşleşmesi ölçüldü: 0 ms).
- `yan_liste_v2_kiyas_720.mp4`: önce yeni hali, sonra şu anki hali (panodaki klip). `yan_liste_v2_kare.jpg`: panodaki kapak.

## Zamanlar (şu anki listeyle aynı, kurgu_rev9 yan4a_1)
Kamera 180,55–181,35 (imza eğrisi, geniş plandan Berk sağa ve 1,45 kat), rakam yerleri 181,28 / 181,42 / 181,56 / 181,70, başlık 184,06, maddeler 185,34 / 186,42 / 187,92 / 189,78, kesme 191,24.

## Nasıl çizilir
- `python3 arka_b.py`: kamera hareketli arka plan kareleri `bg/` (kaynak `kaynak/ham_4a_179_6.mov`, 4K).
- `python3 kare_ciz.py b_hareket.html b 179.60 292`: kareler `cikti_kare/`. Sonra ffmpeg ile v19 sesi (`kaynak/v19_liste_1080.mov`).
- `python3 kiyas_yap.py <yeni> <şu anki> "<ad>" <çıktı>`: panodaki karşılaştırma klibi.
- `neon/` ve `fontlar/` v1'dekiyle aynı.
