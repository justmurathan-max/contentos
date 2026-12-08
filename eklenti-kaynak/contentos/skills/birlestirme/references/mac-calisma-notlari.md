# Mac'te çalışma notları

Bugüne kadarki videolarda öğrenilenler. Araçların sınırları değişebilir; emin olmadığın sınırı küçük bir dosyayla dener, sonra büyüğüne geçersin.

## Klasör ve erişim
- Çalışma klasörü ev klasöründeki «Claude Video Edit» (`~/Claude Video Edit`; 26 Kasım'da masaüstünden taşındı, adının sonundaki boşluk kalktı). Kök klasöre erişim istenebilir.
- Kökte altı klasör var: ContentOS, Videolar, Kutuphane, Short Form, Referans, _to_delete (tarifi kökteki OKU.md'de). Klasör adlarının sonunda boşluk kalmadı (28 Kasım); eski kayıtlarda görülen sonu boşluklu adlar o dosyadaki tabloyla çevrilir. Bağlı klasör Mac kabuğunda `$HOME/mnt/<klasör adı>` altında görünür.
- Klasör iCloud'un dışında. Masaüstündeyken iCloud dosyaları buluta taşıyıp araçları bozuyordu; bu yüzden taşındı.

## Mac kabuğu
- Mac kabuğu Mac'in kendisi değil, bir Linux VM (ffmpeg 4.4, 4 çekirdek, küçük oturum diski). Süre sınırı olmayan iş (gece sırası) Mac'in kendisinde «ContentOS Akisi» ile yürür; Python ortamı «Ham Kesim Kurulum» ile bir kere kurulur (~/Library/Application Support/ContentOS; birleştirme için OpenCV ve Pillow da).
- Her çağrı en çok 180 sn sürer; arka plan süreci çağrı bitince ölür. Uzun iş parçalara bölünür ve kaldığı yerden sürer: birleştirme motoru kabukta `--sure 150` ile çalışır (Berk 10 sn'lik parçalarla, bölümler 60 sn). Kendini Eğit 5 dk kabukta: Berk saniyede 41, bölüm saniyede 61 kare; 20 dakikalık video yaklaşık 7 çağrı.
- Kabukta numpy, OpenCV, Pillow, ffmpeg ve ffprobe var. Eksik paket oturum başına kurulur.
- Python komutları `PYTHONDONTWRITEBYTECODE=1` ile çalışır; bağlı klasöre `__pycache__` yazılamıyor.
- Bağlı klasörde silme kapalı. Silmek gerekiyorsa izin istenir; izin yoksa dosya aynı klasördeki `_to_delete` içine taşınır ve kullanıcıya söylenir. Geçici dosyasını silen araç bağlı klasörde takılır; çıktısını kabuğun kendi klasörüne yazdırıp sonra kopyalarsın.
- ffmpeg ile tek kare çıkarırken zaman klibin süresini aşarsa hata vermeden boş döner. Çıkan dosyanın var ve dolu olduğunu denetlersin.

## Dosya aktarımı
- Mac'ten buluta dosya alınırken klasör derinliği yediyi geçmemeli; derindeki dosya önce sığ bir klasöre (`ContentOS/pano/aktar/`) kopyalanır, oradan alınır.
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
