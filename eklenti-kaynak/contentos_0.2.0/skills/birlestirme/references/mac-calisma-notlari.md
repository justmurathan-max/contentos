# Mac'te çalışma notları

Bugüne kadarki videolarda öğrenilenler. Araçların sınırları değişebilir; emin olmadığın sınırı küçük bir dosyayla dener, sonra büyüğüne geçersin.

## Klasör ve erişim
- Çalışma klasörü masaüstündeki «Claude Video Edit » (adın sonunda boşluk var). Kök klasör erişim isteğiyle verilemiyor; alt klasör istenir: «…/Claude Video Edit /Edit Denemeleri», «…/Asset Kutuphanesi», «…/shorts ».
- Yollarda sondaki boşluk korunur. Bağlı klasör Mac kabuğunda `$HOME/mnt/<klasör adı>` altında görünür.
- Masaüstü iCloud'la eşitleniyor. Dosya buluta taşınmışsa araç hata verir; klasörün "İndirilmiş Olarak Tut" ayarı açık olmalı.

## Mac kabuğu
- Her çağrı en çok 180 sn sürer; arka plan süreci çağrı bitince ölür. Uzun iş parçalara bölünür ve kaldığı yerden sürer (birleştirici 1500 karelik parçalarla çalışır).
- Kabukta numpy, OpenCV, Pillow, ffmpeg ve ffprobe var. Eksik paket oturum başına kurulur.
- Python komutları `PYTHONDONTWRITEBYTECODE=1` ile çalışır; bağlı klasöre `__pycache__` yazılamıyor.
- Bağlı klasörde silme kapalı. Silmek gerekiyorsa izin istenir; izin yoksa dosya aynı klasördeki `_to_delete` içine taşınır ve kullanıcıya söylenir. Geçici dosyasını silen araç bağlı klasörde takılır; çıktısını kabuğun kendi klasörüne yazdırıp sonra kopyalarsın.
- ffmpeg ile tek kare çıkarırken zaman klibin süresini aşarsa hata vermeden boş döner. Çıkan dosyanın var ve dolu olduğunu denetlersin.

## Dosya aktarımı
- Büyük videoyu buluta taşımazsın. Kare, kesit ya da ölçüm gerekiyorsa Mac'te ffmpeg ile çıkarır, yalnız küçük sonucu taşırsın.
- Buluttan Mac'e büyük dosya gönderimi geçmişte 17–30 MB üstünde takıldı; dosya parçalara bölünüp Mac'te birleştirildi. İlk büyük gönderimde önce tek dosyayı dener, takılırsa parçalarsın.
- Aynı ada ikinci kez gönderilen dosya eski içeriği bırakabiliyor. Her sürümü yeni adla gönderir, sonra Mac'te boyutunu ve özetini (sha ya da md5) denetlersin.
- Gönderilen MP4 ve JPG dosyalarına içerik kimliği eklenir; boyut ve özet bu yüzden değişir, görüntü aynıdır. Parçalı gönderimde birleştirmeden önce bu ek hesaba katılır.
- Sesi değişen videoda yalnız ses izini gönderir, Mac'te videoyla akış kopyasıyla birleştirirsin.

## Bulut çalışma alanı
- Kalıcı değil. Kod, plan ve seçimler her sürümde Mac'teki hat klasörüne yedeklenir; yeni oturum yedeği kurup devam eder.
- Disk yaklaşık 44 GB'ta doluyor ve çizim yarıda kalıyor. Çizilen kare klasörleri kodlandıktan sonra silinir.
- Remotion bulutta çizerken tarayıcı yolu ve mutlak klasör yolları verilir; sürümler Mac'teki kitle aynı tutulur.

## Doğrulama alışkanlıkları
- Değişmeyen yerler önceki sürümle kare kare aynı olmalı; örnek karelerde farkı ölçersin.
- Ses değişmediyse ses paketleri öncekilerle aynı olmalı; kayma örnek düzeyinde sıfır.
- Her teslimde değişen yerlerin kısa derlemesini çıkarırsın.
