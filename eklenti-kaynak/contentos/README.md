# ContentOS

Berk Sezgin kanalının video kurgu motoru. Ham çekimden yayına hazır videoya ve shortlara kadar hattı durak durak yürütür; işi Murathan'ın panosundan alır ve durumu oraya yazar, kuralı Marka Beyni'nden okur, onaysız adım atmaz. Yalnız kendi kanalımız için.

Sürüm 0.5.2, 2 Aralık 2026: panonun aşama sayfası yeni düzende (arayüz 5): solda videolar ve aşamaları, sağ üstte aşamanın işi, sağ altta sohbet. `pano` becerisi buna göre: notların durumu, duraktaki mesaj ve son bakışın özeti sohbette Claude'un mesajı olarak görünür; zaman çizgisi olan durakta öğelere küçük kare (Önizleme ve Video'nun sağındaki Animasyonlar için); panonun yer sınırı. Panonun tarifinin kopyası 2 Aralık hali.

Sürüm 0.5.1, 28 Kasım 2026: klasör düzeni. ContentOS «Claude Video Edit»in kökünde; videoların büyük dosyaları «Videolar», ortak malzeme ve kitler «Kutuphane», referanslar «Referans», shortlar «Short Form». Klasör tarifleri buna göre güncellendi.

Sürüm 0.5.0, 26 Kasım 2026: birleştirme motoru (`motor/birlestirme`). Planı videoya çizer: Berk şeritleri kamera eğrisiyle, sahne klipleri, alt metin katmanları, ses; önizleme, bütün video (1080p) ve 4K. Akışta önizleme ve bütün video makinenin adımı oldu. Motorların ortak parçaları `motor/ortak`'ta (video kaydı, yollar, parmak izi, kamera eğrisi). Kendini Eğit'in ilk 5 dakikasıyla doğrulandı: Berk şeridi bayt bayt aynı, bütün video kare kare aynı yerde, ses kaymasız.

Sürüm 0.4.0, 26 Kasım 2026: motorlar. Ham kesim ve harita motor halinde (Mac'te ContentOS klasöründe `motor/ham-kesim`, `motor/harita`); uzun videonun 18 adımlık akışı `motor/akis.py` ve «ContentOS Akisi» ile yürür, makinenin işini akış yapar, Claude'un ve Murathan'ın işinde durur. ham-kesim, kurgu-haritasi ve yeni-video becerileri motorları kullanır. Çalışma klasörü ev klasörüne taşındı: `~/Claude Video Edit` (masaüstündeki iCloud eşitlemesi araçları bozuyordu; adının sonundaki boşluk kalktı).

Sürüm 0.3.0, 23 Kasım 2026: pano artık claude.ai'deki sayfa. `pano` becerisi baştan yazıldı (veritabanındaki belgeler, "devam" akışı, yeni sürümün panoya konması, Marka referansı, Playground, panonun kodu); panonun tarifi `pano/references/OKU.md`. Çekirdeğe "bir sohbet, bir iş" kuralı ve devir notu (Marka Beyni 14, 1.20); hat tablosuna duraklar. Modüller panoya göre: yeni video panodaki formdan, kesim önerisi Kesim ekranında, harita tür tür ve Harita ekranında, Kareler'de canlı sahneler ve kaydedilen değişiklikler, zaman çizgisi ve parçalı oynatma, ses seçimi Ses ekranında, notların durumu ve soru-cevap, Kesit ve Tarz ekranları, yayın günü ve izleyici tutma. Ekran kaydı malzemesi Murathan'dan gelir; shortlarda halka içi koyu sıvı zemin. Yerel pano (0.2.0) kaldırıldı. Eklentideki Marka Beyni kopyası 1.20.

Sürüm 0.2.0, 21 Kasım 2026: yerel video panosu, çekirdeğe pano kuralı, Marka Beyni kopyası 1.5.

Sürüm 0.1.0, 20 Kasım 2026: çekirdek ve hat modülleri.

## Beceriler

| Beceri | Ne yapar |
|---|---|
| ana-yonetici | Çekirdek: altı kural, tek kapı, dört kayıt yeri, bir sohbet bir iş ve devir notu, hat sırası ve duraklar, beş kilit, yedek yol, asla |
| marka-beyni | Kuralların yeri, işaretleri ve yazma kuralları; çevrimdışı kopya |
| video-kaydi | Video klasörü, durum kaydı, günlük, devir notu, sürüm adları |
| pano | Panonun yeri, veritabanı belgeleri, "devam" akışı, yeni sürüm, Marka referansı, Playground, panonun kodu; tarif `references/OKU.md` |
| yeni-video | Panodaki formdan yeni videonun kaydını açar, Ham durağı |
| durum | Videoların nerede olduğunu tek ekranda gösterir |
| ham-kesim | Mikrofon eşleme, kelime zamanları, tekrar ve takılma kesimi, Kesim ekranında kısaltma önerisi |
| kurgu-haritasi | Tür tür onaylı harita, panonun Harita ekranı, malzeme listesi, plan |
| sahne-kartlari | Sahne tipi başına kart; Kareler durağı ve canlı sahneler |
| birlestirme | Kamera, plan dosyası, Mac'te çizim, önizleme, panoya sürüm ve zaman çizgisi, 4K |
| ses-ve-muzik | Ses sözlüğü, Ses ekranında seçim, müzik planı, karışım |
| denetim-ve-teslim | Kare ve ses denetimi, değişiklik derlemesi, teslim, künye, yayın günü, izleyici tutma |
| revizyon | Panodaki notları dar ve doğrulanabilir biçimde uygular, notun durumunu yazar |
| shorts | Kesit, Tarz, Pilot, Short durakları; üç tarz ve tarz tablosu |

## Nerede çalışır

- Kurallar: «Video Edit» Project'indeki «ContentOS - Marka Beyni» ve «ContentOS - Marka Gunlugu» belgeleri.
- Pano: claude.ai'de Murathan'ın sayfası (adresi `pano` becerisinde); kodu ve tarifi Mac'te «ContentOS/pano/prototip».
- Video kayıtları: Mac'te ev klasöründeki «Claude Video Edit» klasöründe, «ContentOS/videolar»; videoların büyük dosyaları «Videolar» altında.
- Araçlar ve varlıklar: «Kutuphane/Asset Kutuphanesi», kitler «Kutuphane/Kitler». Örnek hatlar: Kendini Eğit'in `kurgu/ilk5/kod` klasörü ve «Videolar/Ajan/kurgu/tam_kurgu_26ekim».

## Yanında kullandığı beceriler ve bağlantılar

Hesaptaki `siyah-ekran-alinti-karti`, `yan-metin`, `haber-karti` ve `video-kurgu-briefi` becerileri; Epidemic Sound bağlantısı; Claude in Chrome (Marka referansı, Studio). Eklenti bunları içermez, varsa kullanır.
