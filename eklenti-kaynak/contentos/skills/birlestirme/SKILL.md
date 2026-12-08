---
name: birlestirme
description: "Kamerayı planlar ve videoyu çizer: plan dosyası, yavaş yakınlaşma ve anlık zoom, Mac'te parça parça birleştirme, kısa önizleme, bütün video, gelen malzemenin yerleştirilmesi, 4K son sürüm. Kullanıcı \"önizleme al\", \"bütün videoyu çiz\", \"kamera çok oynuyor\", \"geçişte bozulma var\", \"ekran kayıtlarını yerleştir\", \"4K çiz\" dediğinde ve sahneler hazır olduğunda açılır."
---

# Kamera ve birleştirme

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın. Marka Beyni'nin 2, 6 ve 15. bölümlerini okursun. Birleştirmeyi motor yapar: ContentOS klasöründe `motor/birlestirme` (tarifi klasördeki OKU.md). Betik yazmazsın, motoru kullanırsın; motorda olmayan bir şey gerekirse motora eklersin. Mac'te çalışmanın sınırları `references/mac-calisma-notlari.md` dosyasında; Mac'te ilk komuttan önce okursun.

## Motor

- **Plan:** harita motorunun `kurgu/plan.json`'u videonun tek çizim tarifidir: sıra (Berk ve tam ekran parçaları, çıkış karesiyle), anlık zoom aralıkları, alt metin katmanları, kaynağın kesim yerleri. Plan haritadan çıkar; zamanı değiştirmek için haritayı değiştirirsin (`harita.py kur`, sonra akış planı yeniden yazar), planı elle düzeltmezsin.
- **Girdiler:** Berk'in kaynağı Murathan'ın renkli dosyası (yoksa kesilmiş video); sahne klipleri `kurgu/sahneler/<id>.mp4` (4K için `<id>_4K.mp4`), alt metin katmanları `kurgu/katmanlar/<id>.webm` (saydam; 4K için `<id>_4K.webm`); ses kesilmiş ses (ses adımından sonra karışım). Klibin kare sayısı plandaki gibi olur; 3 kareye kadar kısası son kareyle uzatılır.
- **Akışta:** önizleme ve bütün video makinenin adımıdır. Sahneler işaretlenip kare onayı gelince akış önizlemeyi, önizleme onayından sonra bütün videoyu çizer; eksik sahne ya da katman varsa durur ve hangisi olduğunu yazar. Plan, ayar, klip ya da kaynak değişince adım kendiliğinden yeniden açılır, onay da onunla.
- **Elle:** `python3 motor/birlestirme/birlestir.py durum|onizleme|video|dortk <id>`. `--yer-tutucu` eksik sahnenin yerine koyu kart koyar (erken bakış için; teslime girmez), `--kesit A,B` önizlemenin aralığı (saniye), Mac kabuğunda `--sure 150` (her çağrı kaldığı yerden sürer).
- **Ayar (senin işin):** `kurgu/birlestir_ayar.json`: `kamera` {px, py, z0, zoom}, `zoom_ekle`, `zoom_kaldir`, `suzgec` {id: ffmpeg süzgeci}, `dosyalar` {id: yol}, `ses`, `ses_kazanc_db` (boşsa ölçülür, hedef −14 LUFS), `onizleme` [a, b]. Ayar yalnız etkilediği parçaları yeniden çizdirir.
- **Uyarılar:** her çizimden sonra `kurgu/birlestir_denetim.txt`'yi okursun: 12 kareden kısa Berk, kesime taşınan zoom, tam ekrandan 1 sn'den önce giren zoom, alt metinle çakışan zoom, kısa ya da uzun klip, yan metnin devraldığı kadraj.

## Kamera

Eğri ve sayılar motorda (`motor/ortak/kamera.py`, Kendini Eğit ilk 5 dk'yla birebir); kural:

- Berk konuşurken her plan geniş başlar, çok yavaş yakınlaşır. Geniş ile yakın arasında sert kadraj değişimi yok.
- Anlık zoom yalnız haritada onaylanan cümlelerde: ilk kelimede girer, cümle bitince duraklamada çıkar.
- Tam ekrandan ve yan metinden sonra ilk plan geniş.
- Yüz kadrajın üstten yaklaşık üçte birinde kalır. Çekimin kadrajı farklıysa sabit noktayı (`kamera.px`, `kamera.py`) ayara yazarsın.
- Kadrajın sert değişimi ya da bir öğenin başı ve sonu bir kesime 12 kareden yakınsa kesime taşınır; Berk birkaç kare arayla iki kez sıçramaz, araya birkaç karelik Berk sızmaz. Zoom için motor taşır; öğe için haritada düzeltirsin.
- Berk'in ekrana baktığı hiçbir kare görünmez.

Ölçüler ve eğriler «Editorun Kamera Dili» belgesinde.

## Önizleme, sonra bütün video

1. **Önizleme** (varsayılan ilk 2 dakika, açılış dahil): sesli, 1080p, `surumler/onizleme_<konu>_<tarih>.mp4`. Panoya koyar, onay beklersin (kilit 3); onay `python3 motor/akis.py onay <id> onizleme` ile kayda girer.
2. **Bütün video**, 1080p: `surumler/<Ad>_<tarih>_v<no>_1080p.mp4`. Değişmeyen parça ve bölüm önceki çizimden alınır (önizlemenin bölümleri dahil).
3. **Tarama:** bütün kareler kare farkı ve parlaklıkla taranır (motor kare sayısını, süreleri ve ses düzeyini kendisi doğrular). Aranan: 12 kareden kısa Berk çekimi, tam ekran kenarında sıçrama, eski kaynaktan kalmış kare, ekrana bakan Berk.

## Malzeme gelince

Murathan'ın getirdiği kayıt ya da görüntü geldiğinde (panoda durağın eksik kutusuna ya da sohbete) yalnız o yer çizilir: klibi hazırlar (`contentos:sahne-kartlari`, ekran kaydı kartı) ve `kurgu/sahneler/<id>.mp4` olarak koyarsın. Koşullu öğede (B-roll, arşiv) haritada öğeye `malzeme` yazılır; `harita.py kur` ve akışın planı öğeyi sıraya sokar. Motor yalnız etkilenen bölümleri yeniden çizer; ses değişmez. Kayıttaki `acik_malzeme`den düşersin.

## Panoya

Her önizleme ve sürüm panoya gider (`contentos:pano`, Yeni sürüm): önizleme kopyası; uzun videoda 180 sn'lik parçalar (`parcalar`, `parcaUz`, `toplam`); değişen yerler (`degisen`); zaman çizgisi `serit`: kurgu planından katmanlar (Berk, tam ekran, alt ve yan metin, zoom, efekt işaretleri; `veri_kur.py`'deki `serit_ke` ve `serit_ajan` örnek). Bloğun Kareler'de karesi varsa `kare` alanına sahnenin id'si yazılır.

## 4K son sürüm

Yalnız 1080p sürüm onaylandıktan sonra: `birlestir.py dortk <id>`. Sahnelerin ve katmanların 4K kopyası gerekir; 1080p klip büyütülmez, motor eksik 4K kopyayı yazar ve durur, sen o sahneyi 4K yeniden çizersin; yeniden çizilemeyeni kullanıcıya söylersin. İlk seferde önce `dortk <id> --kesit A,B` ile 20 saniyelik bir 4K deneme çizer, süreyi ve görüntüyü (yazı keskinliği, klip ölçekleri, zemin bantlanması) 1080p ile karşılaştırırsın; sonucu ve tahmini süreyi söyler, sonra bütün videoyu çizersin.

## Kayıt

Motor her sürümü `kurgu/birlestir_is/kayit.json`'a, bütün videoyu ve 4K'yı `durum.json`'da `surum` ve `surum_dosyasi`na yazar. Önizleme onayı `onaylar.onizleme`ye (akışın `onay` komutu). Günlüğe yeniden çizilen yerler ve neden. `asama: 5`.
