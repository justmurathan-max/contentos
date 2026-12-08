# ContentOS klasörü

ContentOS'un video kayıtları burada durur. Kurallar burada değil: «Video Edit» Project'indeki «ContentOS - Marka Beyni» belgesinde.

## Düzen
```
ContentOS/
  OKU.md
  videolar/
    <video-adi>/
      durum.json     videonun nerede kaldığı, onaylar, eksikler
      gunluk.md      sürüm ve revizyon notları, yalnız ekleme
      kaynak/        ham çekim, mikrofon kaydı, script (ya da yolları)
      kurgu/         kelime zamanları, kesim listesi, kurgu haritası, plan
      malzeme/       ekran kayıtları, görüntüler, stok
      surumler/      teslim edilen videolar ve değişiklik derlemeleri
  yan_metin_ornek/   20 Kas 2026: yan metnin iki halinden örnek kareler
  pano/              video panosu: Pano.command ile açılır; kayıtları yalnız okur (ayrıntı pano/OKU.md)
  GECIS-NOTU.md      21 Kas 2026: Code'a geçiş notu (bant tarifi, eklentide değişecek yerler, açık kararlar)
  eklenti-kaynak/    eklentinin kaynağı (contentos 0.2.0); eklenti değişikliği burada yapılır
```

## Kurallar
- Büyük dosyalar buraya kopyalanmaz; yolu durum.json'a yazılır.
- Eski sürüm silinmez, üstüne yazılmaz.
- Tarihler YYYY-AA-GG yazılır.
- Bu dosyaları ContentOS yazar; elle değiştirirsen ContentOS'a söyle.

## Komşular (28 Kasım 2026'dan beri)
ContentOS artık «Claude Video Edit»in kökünde (önceden «Edit Denemeleri» içindeydi). Videoların büyük dosyaları `../Videolar/<Video>/`, ortak malzeme `../Kutuphane/`, referanslar `../Referans/`, shortlar `../Short Form/`. Eski yerlerin tablosu kökteki `OKU.md`'de.
