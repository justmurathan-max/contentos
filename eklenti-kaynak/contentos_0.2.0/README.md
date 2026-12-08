# ContentOS

Berk Sezgin kanalının video kurgu motoru. Ham çekimden yayına hazır videoya ve shortlara kadar hattı sırayla yürütür; kuralı Marka Beyni'nden okur, onaysız adım atmaz. Yalnız kendi kanalımız için.

Sürüm 0.2.0, 21 Kasım 2026: yerel video panosu. Yeni `pano` becerisi; çekirdeğe pano kuralı (kayıttan sonra pano yenilenir, şu an kartı yazılır); kayıt düzenine panonun okuduğu yazım kuralları; revizyona panodan gelen zaman kodlu notlar. Eklentideki Marka Beyni kopyası 1.5'e yenilendi; tam ekran animasyon kartı ve çekirdekteki "bugünkü motor" bölümü 20 Kasım kararına göre düzeltildi (her videoya özgü sahne, Ajan'ın sahneleri taşınmaz).

Sürüm 0.1.0, 20 Kasım 2026: çekirdek ve hat modülleri. Denetçi alt ajanlar ve kancalar ilk pilot videodan sonra eklenecek.

## Beceriler

| Beceri | Ne yapar |
|---|---|
| ana-yonetici | Çekirdek: altı kural, tek kapı, kayıt yerleri, pano kuralı, hat sırası, beş kilit, yedek yol, asla |
| marka-beyni | Kuralların yeri, işaretleri ve yazma kuralları; çevrimdışı kopya |
| video-kaydi | Video klasörü, durum kaydı, günlük, sürüm adları, panonun okuduğu yazım kuralları |
| pano | Yerel video panosu: veriyi yenileme, şu an kartı, Marka Beyni kopyası, kurulum; sayfa ve araç `paket/` içinde |
| yeni-video | Yeni videonun kaydını açar, hattı başlatır |
| durum | Videoların nerede olduğunu tek ekranda gösterir |
| ham-kesim | Mikrofon eşleme, kelime zamanları, tekrar ve takılma kesimi, kesim önerisi |
| kurgu-haritasi | Script üstünde işaretli harita, malzeme listesi, plan |
| sahne-kartlari | Sahne tipi başına kart: ne zaman, kural, araç, ses |
| birlestirme | Kamera, plan dosyası, Mac'te çizim, önizleme, 4K son sürüm |
| ses-ve-muzik | Ses sözlüğü, seçim sayfası, müzik planı, karışım |
| denetim-ve-teslim | Kare ve ses denetimi, değişiklik derlemesi, teslim, künye |
| revizyon | Notları dar ve doğrulanabilir biçimde uygular |
| shorts | Üç tarz, tarz tablosu, pilot ve tam short |

## Nerede çalışır

- Kurallar: «Video Edit» Project'indeki «ContentOS - Marka Beyni» ve «ContentOS - Marka Gunlugu» belgeleri.
- Video kayıtları: Mac'te «Claude Video Edit » klasöründe, «Edit Denemeleri/ContentOS».
- Pano: aynı ContentOS klasörünün içinde «pano». Murathan `Pano.command` ile açar; sunucu yok, kayıtları yalnız okur.
- Araçlar ve varlıklar: «Asset Kutuphanesi». Bugünkü hat: «Edit Denemeleri/Ajan Tam Kurgu/tam_kurgu_26ekim».

## Yanında kullandığı beceriler ve bağlantılar

Hesaptaki `siyah-ekran-alinti-karti`, `yan-metin`, `haber-karti` ve `video-kurgu-briefi` becerileri; Epidemic Sound bağlantısı. Eklenti bunları içermez, varsa kullanır.
