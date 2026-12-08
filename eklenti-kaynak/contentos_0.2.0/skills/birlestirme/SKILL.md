---
name: birlestirme
description: "Kamerayı planlar ve videoyu çizer: plan dosyası, yavaş yakınlaşma ve anlık zoom, Mac'te parça parça birleştirme, kısa önizleme, bütün video, gelen malzemenin yerleştirilmesi, 4K son sürüm. Kullanıcı \"önizleme al\", \"bütün videoyu çiz\", \"kamera çok oynuyor\", \"geçişte bozulma var\", \"ekran kayıtlarını yerleştir\", \"4K çiz\" dediğinde ve sahneler hazır olduğunda açılır."
---

# Kamera ve birleştirme

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın. Marka Beyni'nin 2, 6 ve 15. bölümlerini okursun. Mac'te çalışmanın sınırları `references/mac-calisma-notlari.md` dosyasında; Mac'te ilk komuttan önce okursun.

## Bugünkü hat

Hat Ajan videosunun klasöründe duruyor («Edit Denemeleri/Ajan Tam Kurgu/tam_kurgu_26ekim») ve anlatımı «Ajan Butun Video Kurgusu 26 Ekim» belgesinde. Sıra:

1. Kelime zamanları (`plan/zaman.py`).
2. Öğelerin planı: tam ekran ve üst öğeler (`planla2.py`).
3. Kamera planı (`kamera_plan2.py`, itme modu; çıktı `kamera.npy`).
4. Mac planı (`mac_plan2.py`; çıktı `plan.json`).
5. Mac'te birleştirme (`kurgu_mac.py`): 1500 karelik parçalar, her çağrı kaldığı yerden sürer.
6. Son birleştirme (`son_birlestir_vN.py`: liste, video, ses, mux).

Yeni videoda bu betikleri videonun hat klasörüne kopyalar, video adına uyarlarsın. Betik uydurmaz, sürüm adlı kopyaları çoğaltmazsın; videoya özel kalan her şeyi günlüğe "motora çekilecek" diye yazarsın.

## Plan dosyası

`plan.json` videonun tek çizim tarifidir: `kaynak`, `kesim` (kaynak karesiyle kesim aralıkları), `parcalar`, `tam` (tam ekran öğeler), `ust` (Berk'in üstüne binen öğeler). Her öğe: `id`, `f0`, `f1` (kaynak karesi), `dosya`, gerekiyorsa `tip: klip`, konum ve boyut. Kaynak karesinden çıkış karesine geçerken önündeki kesimlerin uzunluğu düşülür.

Sahne klipleri plan klasöründe durur: zeminli klipler ve saydam klipler ayrı. Değişen klip eskisinin üstüne yazılmaz; eskisi adına tarih eklenerek kalır.

## Kamera

- Berk konuşurken her plan geniş başlar, çok yavaş yakınlaşır. Geniş ile yakın arasında sert kadraj değişimi yok.
- Anlık zoom yalnız haritada onaylanan cümlelerde: ilk kelimede girer, cümle bitince duraklamada çıkar.
- Tam ekrandan ve yan metinden sonra ilk plan geniş.
- Yüz kadrajın üstten yaklaşık üçte birinde kalır.
- Kadrajın sert değişimi ya da bir öğenin başı ve sonu bir kesime 12 kareden yakınsa kesime taşınır; Berk birkaç kare arayla iki kez sıçramaz, araya birkaç karelik Berk sızmaz.
- Berk'in ekrana baktığı hiçbir kare görünmez.

Ölçüler ve eğriler «Editorun Kamera Dili» belgesinde.

## Önizleme, sonra bütün video

1. **Kısa önizleme** (20–60 sn, en yoğun kesit): sesli, 1080p. Kullanıcıya gönderir, onay beklersin (kilit 3).
2. **Bütün video**, 1080p: parçalar Mac'te çizilir. Değişmeyen parça önceki sürümden alınır, yeniden çizilmez.
3. **Tarama:** bütün kareler kare farkı ve parlaklıkla taranır. Aranan: 12 kareden kısa Berk çekimi, tam ekran kenarında sıçrama, eski kaynaktan kalmış kare, ekrana bakan Berk.

## Malzeme gelince

Eren'in kaydı ya da görüntüsü geldiğinde yalnız o yer çizilir: klibi hazırlar (`contentos:sahne-kartlari`, ekran kaydı kartı), plan klasörüne koyar, planda öğeyi klibe çevirir, etkilenen parçaları sıfırlayıp yeniden çizer, son birleştirmeyi yaparsın. Ses değişmez. Kayıttaki `acik_malzeme`den düşersin.

## 4K son sürüm

Yalnız 1080p sürüm onaylandıktan sonra. Bu hat bugüne kadar 4K çizmedi: ilk seferde önce 20 saniyelik bir 4K deneme çizer, süreyi ve görüntüyü (yazı keskinliği, klip ölçekleri, zemin bantlanması) 1080p ile karşılaştırırsın; sonucu ve tahmini süreyi söyler, sonra bütün videoyu çizersin. 1080p üretilmiş klipler büyütülmez, 4K yeniden çizilir; yeniden çizilemeyeni kullanıcıya söylersin.

## Kayıt

Önizleme onayı `onaylar.onizleme`ye; teslim edilen sürüm `surum` ve `surum_dosyasi`na; günlüğe yeniden çizilen parçalar ve neden. `asama: 5`. Kod her sürümde hat klasöründeki yedeğe eklenir.
