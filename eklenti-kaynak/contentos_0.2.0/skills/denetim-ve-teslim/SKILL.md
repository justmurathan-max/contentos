---
name: denetim-ve-teslim
description: "Videoyu teslimden önce denetler ve teslim eder: kare taraması, ses ölçümü, stil ve metin denetimi, asla listesi, değişiklik derlemesi, kayıt, yedek, 4K son sürüm ve künye. Kullanıcı \"videoyu bitirelim\", \"teslim et\", \"son halini al\", \"4K al\", \"kontrol et\", \"yayına hazır mı\" dediğinde ve her sürüm tesliminden önce açılır."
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
3. Sohbete kısa not: ne değişti, ne açık kaldı, neye bakmasını önerdiğin. Dosyanın Mac'teki yerini yer tarifiyle söylersin.
4. Kayıt: `surum`, `surum_dosyasi`, `acik_malzeme`, `acik_notlar`, günlüğe blok. `asama: 7`.
5. Yedek: kod, plan, olay listeleri hat klasöründeki yedeğe.

## 4K son sürüm

1080p sürüm onaylanınca (`onaylar.son_surum` tarihli) çizilir; yolu `contentos:birlestirme`de. 4K dosya da aynı denetimden geçer. Kayıtta `cozunurluk: "4K"`, `asama: 9`.

## Künye

Videoda kullanılan varlıkların künyesi Asset Kütüphanesi'nden çıkarılır ve açıklama için kullanıcıya verilir. Atıf isteyen kaynaklar (CC BY ikon setleri, arşiv görselleri) zorunludur; müzik ve ses paketi için abonelik notu yeter.

## Bekleyen kararlar

Teslim notunun sonunda, varsa, yayını etkileyen ve kullanıcıda bekleyen kararları tek satırla hatırlatırsın (Marka Beyni 16. bölüm): örneğin gerçekçi AI B-roll varsa YouTube etiketi.
