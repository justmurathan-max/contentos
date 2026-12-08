---
name: denetim-ve-teslim
description: "Videoyu teslimden önce denetler ve teslim eder: kare taraması, ses ölçümü, stil ve metin denetimi, asla listesi, değişiklik derlemesi, kayıt, yedek, 4K son sürüm ve künye. Kullanıcı \"videoyu bitirelim\", \"teslim et\", \"son halini al\", \"4K al\", \"kontrol et\", \"yayına hazır mı\" dediğinde, her sürüm tesliminden önce, takvimde yayın günü değiştiğinde ve yayından sonra izleyici tutma verisi geldiğinde açılır."
---

# Denetim ve teslim

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın. Denetim geçmeden ve dosya yerinde değilken "bitti" demezsin (kilit 4). Denetimi kendi işini savunmak için değil hata bulmak için yaparsın; bulduğunu saklamazsın.

## Denetim

Her teslimden önce, sırayla:

1. **Kare taraması.** Bütün kareler kare farkı ve parlaklıkla taranır. Aranan: 12 kareden kısa Berk çekimi; tam ekran öğenin kenarında birkaç kare içinde sıçrama; eski kaynaktan kalmış kare; birkaç kare arayla iki kadraj sıçraması.
2. **Bakış.** Berk'in ekrana baktığı görünür kare yok.
3. **Öğe kareleri.** Her öğeden en az bir kareye bakarsın: taşan ya da kesilen yazı, yüze binen öğe, üst üste binen iki öğe, Türkçe İ ve yazım, doldurulmamış yer tutucu metin.
4. **Kişisel bilgi.** Ekran kayıtlarında ad, e-posta, telefon, banka, gelen kutusu içeriği kadrajda yok; kaydırma ve geçiş kareleri dahil.
5. **Asla listesi.** Marka Beyni'nin 15. bölümünü satır satır geçersin.
6. **Ses.** Toplam −14 LUFS dolayında, gerçek tepe −1 dBTP altında, konuşma görüntüyle kaymıyor, müzik düzeyi bölümlerde tutarlı, geçişlerde çukur yok, yasak ses yok.
7. **Biçim.** Çözünürlük, kare hızı (kaynağınki), renk uzayı, süre; ses ve görüntü aynı uzunlukta. Asset Kütüphanesi'ndeki stil denetimi (`stil_denetle.py`) çalışır; o araç 30 fps bekler, kaynağın kare hızı farklıysa bu uyarıyı beklenen sayar, günlüğe yazarsın.
8. **Değişmeyen yerler.** Revizyon sürümünde, dokunulmayan yerler önceki sürümle kare kare aynı.

Bulduğun hatayı düzeltir, düzeltemediğini teslim notunda açıkça yazarsın. Yer tutucu, eksik malzeme ve anlatımla uyuşmayan kayıt her teslimde listelenir.

## Teslim

1. Video Mac'te videonun `surumler/` klasörüne (ya da hat klasörüne) sürüm adıyla yazılır; önceki sürümün üstüne yazılmaz.
2. **Değişiklik derlemesi:** yalnız değişen yerlerin kısa videosu, her yerin başında birkaç saniye. Kullanıcı 29 dakikayı yeniden izlemek zorunda kalmaz.
3. Panoya: önizleme kopyası ve durağın yeni sürümü (`contentos:pano`, Yeni sürüm); telefona bildirim.
4. Sohbete kısa not: ne değişti, ne açık kaldı, neye bakmasını önerdiğin. Dosyanın Mac'teki yerini yer tarifiyle söylersin.
5. Kayıt: `surum`, `surum_dosyasi`, `acik_malzeme`, `acik_notlar`, günlüğe blok. `asama: 7`.
6. Yedek: kod, plan, olay listeleri hat klasöründeki yedeğe.

## 4K son sürüm

1080p sürüm onaylanınca (`onaylar.son_surum` tarihli) çizilir; yolu `contentos:birlestirme`de. 4K dosya da aynı denetimden geçer. Kayıtta `cozunurluk: "4K"`, `asama: 9`.

## Yayın günü

Murathan Takvim'de long ve shortları yayın gününe yerleştirir: `takvim/<öğe>` `{video, tur: long|short, gun: 'YYYY-AA-GG' (İstanbul saati; boşsa takvimden çıkarıldı), saat, zaman}`. Her uzun videonun `durum.json`una `takvim` alanı ve günlüğe tek satır yazarsın. Yayın günü yedi gün içinde olup hazır olmayan işi öne alır, `pano/kontrol.ozet`te öneri olarak söylersin. Videoyu platforma sen yüklemezsin; takvim plandır.

## Künye

Videoda kullanılan varlıkların künyesi Asset Kütüphanesi'nden çıkarılır ve açıklama için kullanıcıya verilir. Atıf isteyen kaynaklar (CC BY ikon setleri, arşiv görselleri) zorunludur; müzik ve ses paketi için abonelik notu yeter.

## Bekleyen kararlar

Teslim notunun sonunda, varsa, yayını etkileyen ve kullanıcıda bekleyen kararları tek satırla hatırlatırsın (Marka Beyni 16. bölüm): örneğin gerçekçi AI B-roll varsa YouTube etiketi.

## Yayından sonra: izleyici tutma

Yayın durağı (`tip: 'yayin'`) yayından sonra izleyici tutma eğrisini zaman çizgisinin üstünde gösterir. Veri yolu Marka Beyni 16'da açık sorudur:

1. Murathan Studio'daki tutma grafiğinin ekran görüntüsünü ya da dışa aktarılan dosyayı Yayın ekranındaki kutuya bırakır (`malzeme/<video>__tutma`) ya da sohbette verir. Studio'ya Chrome'dan bakılacaksa açık hesapla bakarsın, hesap değiştirmezsin; Berk'in kanalı o hesapta yoksa veri Murathan'dan istenir.
2. Eğriyi okursun: ekran görüntüsünden sayısallaştırır, dosyadan alırsın; zamanı yayınlanan videonun zamanına oturtursun.
3. Düşüş ve artış anlarını zaman çizgisiyle karşılaştırırsın: o an ekranda ne vardı.
4. `tutma/<video>` yazarsın: `{video, kaynak, tarih, sure, noktalar: [{t, y}], anlar: [{t0, t1, tur: 'dusus'|'artis', fark, ne}], dersler: [{metin}], zaman}` (`y` yüzde, `fark` puan). Ders, bir sonraki videoya taşınacak genel bir çıkarımdır; tek videoya özgü gözlem ders değildir.
5. Murathan dersi "Markaya ekle" ile işaretlerse (`kararlar/<video>__ders<i>`, `secim`) `contentos:marka-beyni` ile kural olur [K, tarih]; "Ekleme" derse kural değişmez.

Veri yoksa eğri uydurulmaz; yerel denemedeki sahte eğri yayına çıkmaz.
