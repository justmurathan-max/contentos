# Playground: renkli ve kalın animasyon, v1 (5 Aralık 2026)

Murathan'ın isteği: genel animasyonlar şu an beyaz ve sarı, ikonları Claude çiziyor; eski videolardaki gibi daha renkli ve daha kalın olsun, ikonlar kütüphaneden gelsin.

## Eski videolarda görülen (Chrome'da bakıldı)
- 7 YZ Becerisi 0:10 renkli cam çubuklar (sarı, kırmızı, yeşil, mor), içlerinde renkli 3D ikon; 0:24 koyu cam karolar, yeşil neon kenar, gümüş 3D ikonlar; 0:42 her biri başka renkte neon haplar; 8:56 karolardan büyük camgöbeği yıldıza akan çizgiler.
- Altına Hücum 2:41 ve 4:26 gümüş 3D kişi ve beyin, arada turuncu ikonlu karo; 13:47 beyaz kenarlı cam paneller, altında renkli 3D ikonlar; 15:30 renkli 3D ikonlar ve holografik haplar.
- En Yaratıcı Fikirler 1:03 ve 3:10 mavi-kırmızı DNA kartları, beyaz neon ağaç.
- Lotus 3:37 turuncu parlak küre, büyük cam kartlar; 6:10 kalın camgöbeği tüp, turuncu ve mor küreler.
- Sıkılmak 7:06 mavi 3D beyinden kalın mavi ışınlarla renkli 3D ikonlara; 0:40 gri 3D basamaklar.
- Kendine İnanmanın Gücü 5:21 holografik küre içinde gümüş kişi, geniş ağır yazılar.
- Ortak dil: her öğenin kendi doygun rengi; ince çizgi değil dolu ve kalın şekiller (çubuk, tüp, küre); kütüphaneden 3D ikonlar (renkli ya da gümüş), koyu cam karo içinde, parlak beyaz kenar; geniş ağır büyük harf, uzun gölge, pembe-yeşil renk saçağı; güçlü parlama. Zemin çoğunlukla nötr koyu duman (24 Ekim notu: renkli ortam ışıklı zemin "AI slop" duruyordu).

## Deneme
- Kesit: Ajan'daki DÖNGÜ sahnesi (v19 2:50,4–3:02,2, kaynak 244,40–256,20), şu anki sahneyle aynı zamanlar, aynı kamera yolu ve aynı ses.
- İkonlar kütüphaneden (Fluent Emoji 3D): robot, beyin, pano, yıldırım, büyüteç (`kaynak/ikon/`). Zemin kütüphanenin duman zemini.
- Renkler: ANLAR pembe, PLANLAR mor, YAPAR amber, KONTROL EDER camgöbeği; halka bu dört renkle, merkez holografik disk.
- `renkli_dongu_v1_1080.mp4` (1080p), `renkli_dongu_v1_kiyas_720.mp4` (önce yeni, sonra şu anki), `renkli_dongu_v1_kare.jpg`.

## Not
Marka Beyni'nde tam ekran palet yalnız neon renkler [K, 20 Kas] ve camgöbeği/nane kullanılmaz [K, 26 Eki]. Bu deneme o kuralların dışında; Murathan "markaya ekle" derse kurallar değişir.

## Nasıl çizilir
`python3 kare_ciz.py renkli_dongu.html r 0 295` (zemin kareleri `bg/d_NNNN.jpg`, duman.mp4'ten ileri-geri), sonra ffmpeg ile v19 sesi (`kaynak/v19_dongu_1080.mov`), `kiyas_yap.py` ile karşılaştırma.
