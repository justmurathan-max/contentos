---
name: sahne-kartlari
description: "Sahne tiplerinin kartları ve panonun Kareler durağı: siyah ekran, alıntı kartı, alt metin, yan metin (liste ve cümle), haber kartı, tam ekran animasyon, harita ve bölüm kartı, ekran kaydı, yer tutucu, B-roll. Her kartta ne zaman kullanılır, kural, hangi araç, hangi ses, neye bakılır. Kullanıcı \"siyah ekran yap\", \"alıntı kartı\", \"alt metin\", \"yan metin\", \"haber kartı yap\", \"şu sahneyi çiz\", \"animasyon yap\", \"ekran kayıtları geldi\" dediğinde, panoda Kareler'de bir değişiklik kaydedildiğinde ve harita onaylandıktan sonra sahneler üretilirken açılır."
---

# Sahne kartları

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın. Çizimden önce Marka Beyni'nin 3, 4, 5, 8, 9 ve 15. bölümlerini okursun. Kesin ölçü her kartın tarif belgesinde ya da kitinde yazar; ölçüyü ezberden yazmazsın.

Sahneler Kareler durağında yapılır. Uzun durakta her sohbette bir bölümün sahneleri yapılır, sonunda devir notu (çekirdek, "Bir sohbet, bir iş").

## Ortak kurallar

- Önce videonun dünyası: ana nesne, benzetme ve hareket aynı sahnelerde üç dört yön duran kareyle gösterilir, Murathan seçer (Marka Beyni 9). Seçilen yön videonun bütün sahnelerinde aynı kalır.
- Öğe, kelimesi söylendiği anda gelir. Zaman kelimeye bağlanır.
- Yeni bir öğe tipi çizmeden önce duran kare gösterir, onay alırsın (kilit 2). Kareyi editörün bir karesiyle ya da onaylı bir sahneyle yan yana koyarsın.
- Yüz hiçbir öğeyle çakışmaz. Yan öğe için sol taraf temiz; sağda mikrofon kolu var.
- Tam ekran öğe ardından gelen kesime kadar uzar. Başı ya da sonu bir kesime 12 kareden yakınsa kesime hizalanır.
- Kit klibi 30 fps etiketliyse kaynağın kare hızına yeniden zamanlanır.
- Her sahneden sonra kendi kareni denetlersin: taşan yazı, yüze binen öğe, Türkçe İ, yer tutucu kalmış metin.

## Kartlar

### Siyah ekran cümlesi
- **Ne zaman:** videonun en önemli birkaç cümlesi. Sık kullanılmaz; yerine alt metin.
- **Kural:** yazı sabit harf hızıyla ağırdan akar, kelimeleri beklemez. Son harf konuşma bitmeden 0,3 sn önce tamam, cümle bitince 0,5 sn sürer.
- **Araç:** `siyah-ekran-alinti-karti` becerisi (kit Mac'te). Kurgu çizgisine oturan kartlar Kendini Eğit'in `siyah_ke.py`'siyle (videonun `kurgu/ilk5/kod`): art arda gelen kartlarda zemin kaldığı yerden sürer.
- **Ses:** seçilen beş kombinasyon sırayla; Berk'e dönüşte tık. Müzik altında kesilmez.

### Alıntı kartı
- **Ne zaman:** ünlü bir kişinin sözü anlatımı güçlendiriyorsa. Daha çok kullanılacak. Kişi görseli de bu kartla yapılır; söz yoksa kişiyle ilgili yazı kartın altına, alıntı yazısının diliyle gelir (Marka Beyni 8).
- **Kural:** siyah-beyaz portre, isim, söz. Fotoğraf arşivden ve künyesiyle; kişi görseli üretilmez.
- **Araç:** `siyah-ekran-alinti-karti` becerisi; fotoğraf için Asset Kütüphanesi'nin arşiv aracı.

### Alt metin
- **Ne zaman:** önemli cümle sonu, dikkat çekilecek yer. Siyah ekrandan sık.
- **Kural:** iki dengeli satır, büyük harf. Hepsi cümle bitmeden 0,5 sn önce ekranda, cümle bitince 0,5 sn kalır. Yazının bölgesi kararır. Beyaz parlama yok. Arkasından gelen öğe alt metin kalkınca gelir.
- **Araç:** «Alt Metin Tarifi» v3 (hatta `alt4.html` ve `ciz.js`); zamanlar Kendini Eğit'in `alt_hazirla.py`'siyle. Hazır beceri yok.
- **Ses:** sessiz.

### Yan metin, liste
- **Ne zaman:** sayılan maddeler (3T, 4A, 3 yol gibi).
- **Kural:** Ajan videosundaki hal. Panel yok; Berk sağa kayar, sol taraf düz kararır. Numaralı halkalar, kalın beyaz büyük harf; madde kendi kelimesinde gelir, söylenen yanar. İçeride kadraj sıçraması yok.
- **Araç:** hattın neon liste sayfaları (Ajan'da `s_yan`, `s_yan2`).
- **Ses:** girişte kayma sesi, tek ses.

### Yan metin, cümle
- **Ne zaman:** izleyicinin okuyarak da alması gereken önemli bir cümle ya da kısa paragraf. Bazı yerlerde, seyrek. Kısa vurgu alt metne gider.
- **Kural:** kitin paragraf hali. Solda koyu dokulu panel, ince gri yazı, kalın kelime beyaz, harf harf giriş. Yazı cümle bitmeden 1–2 sn önce tamamlanır. Arkasından B-roll gelmiyorsa yumuşak çıkış.
- **Araç:** `yan-metin` becerisi.
- **Ses:** girişte kayma sesi.

### Haber kartı
- **Ne zaman:** bir iddiayı kanıtlayan haber.
- **Kural:** Türkçe kaynak. Gerçek sayfa, reklamsız; ifade söylendiği anda sarı fosfor. Reklam, ilgisiz kutu ve başka marka logosu maskelenir. Bot doğrulamalı sayfa zorlanmaz; aynı haberi veren başka kaynak bulunur.
- **Araç:** `haber-karti` becerisi.
- **Ses:** kart gelirken dijital tık ve hafif hava, her fosforda ince lazer.

### Tam ekran animasyon
- **Ne zaman:** konuşmayla anlatılamayan ilişki, süreç, kıyas.
- **Kural:** her videoda o videoya özgü nesne ve sahne; önceki videonun sahnesi, nesnesi ya da kalıbı taşınmaz (Ajan'ın halkalı sahneleri Ajan'ındır). Videonun dünyası kurgu haritasıyla birlikte önerilir, aynı sahnelerde üç dört yön duran kareyle gösterilir. Ortak olan renk ve ışıktır: kömür zemin, beyaz neon, buzlu dolgu; insan Ateş, ajan Sedef; altın sonuç, kırmızı problem. Yazı düz renk, gradyan yok; yazı tipi Marka Beyni 4. bölümdeki satırdan okunur. İkon çizgisi kalın; halka, dişli ve yol çizgisi ince. Zemin kanalın kütüphanedeki zeminlerinden. İkonlar hafif süzülür. Kamera imza eğrisiyle, anlatılan şeride odaklanır, öbürü söner; duraklar arası sert kayış yok. Logolar gerçek ve kendi renginde. Geçerli hali Marka Beyni 3, 4, 5 ve 9. bölümlerdedir; bu kartla çelişirse Marka Beyni geçerlidir.
- **Araç:** videonun kendi sahne sayfaları. Renk ve ışık hattın neon kütüphanesinden (`graf/neon/neon.js`); o dosyanın yazı işlevleri gradyanlı olduğu için yazıda kullanılmaz. Ajan'ın `s_*.html` sayfaları yalnız teknik örnektir, sahne onlardan türetilmez.
- **Ses:** girişte flanger, Berk'e dönüşte tık; içeride yalnız ana anlar (ilk öğe, başlık, sahne sonu); altında sunucu uğultusu yatağı.

### Harita ve bölüm kartı
- **Ne zaman:** açılış ve bölüm başları.
- **Kural:** videoya özel; harita yalnız kendi maddesi söylenirken döner, ara özette dönmez.
- **Araç:** «Acilis Haritasi Soru Seti»; örnekler «Bolum Karti Klonu - Pilot», «Tuzak Carki Klonu».
- **Ses:** kendi giriş sesi vardır; ayrıca geçiş sesi çalmaz.

### Ekran kaydı
- **Ne zaman:** Berk'in ekranda gösterdiği iş. Berk ekrana bakarken görünmez; o aralık kayıtla kapanır.
- **Kural:** malzeme Murathan'dan gelir (Marka Beyni 8). Kayıt anlatıma zaman eşlemiyle oturur (bekletme, hızlandırma); kamera okunan yere imza eğrisiyle gider. Okunan metne en az 50 px pay. Kişisel bilgi (ad, e-posta, banka, telefon) kadraja girmez; kaydırma ve geçiş kareleri de denetlenir. Anlatımla uyuşmayan kaydı not eder, yeniden çekim önerirsin.
- **Araç:** hattın ekran kaydı betiği (Ajan'da `sr_ciz.py`).
- **Ses:** girişte flanger, dönüşte tık.

### Yer tutucu
- **Ne zaman:** malzemesi gelmeyen yer.
- **Kural:** tam ekran kart: ne lazım ve videodaki zamanı. Sahte arayüz çizilmez. Kayda `acik_malzeme` olarak yazılır; malzeme gelince yalnız o yer yeniden çizilir.

### B-roll
- **Ne zaman:** anlatımı destekleyen kısa görüntü, 1,5–4 sn.
- **Kural:** stok ya da arşiv önce. Yapay zekâyla üretilecekse gerçeğe yakın, karikatür değil; gerçek kişi, marka, okunur yazı, sahte arayüz yok; Berk'in kişisel hikâyesinde kullanılmaz. Palet kanalın B-roll paleti. Her klip kare şeridiyle denetlenir. Gerçekçi AI görüntü YouTube etiketi getirir; bu karar kullanıcıda bekliyor, onay olmadan videoya koymazsın.
- **Araç:** «AI B-roll Plani».

## Kareler durağı (panoda)

- Sahneler çizilince panonun Kareler ekranı kurulur: `kod/sahne_kur.py` panonun sahne motoru kopyasını (`sahne/<video>/`), duran kareleri (`medya/kare/<video>/`) ve `kareler` verisini (`girdi/kareler_<video>.json`) videonun sahne klasöründen kurar; veri sayfaya gömülür. Videonun kendi sahne klasörüne yazılmaz.
- Neon sahneler panoda canlı oynar: yazı, olay zamanı ve süre değişince hemen görünür. Alt metin ve siyah ekran kit sayfalarıyla canlıdır (`sahne/kit/alt.html`, `sahne/kit/siyah.html`; olay zamanları sahnenin başından saniye, videodaki an = olay + `f0`/25). Yan metin, haber kartı ve dâhiler videodaki haliyle oynar; değişiklik istek olarak gelir.
- Murathan'ın kaydettiği değişiklik `sahne/<video>__<sahne>` belgesindedir: `{video, sahne, specDosya, degisiklik: {olay, sure, metin, satirlar}, not, zaman}`; her kayıt öncekinin yerine geçer. Neon sahnede `kod/sahne_uygula.py` ve panonun motor kopyasıyla, kit sahnesinde kitin kendi betiğiyle çizersin (panonun OKU dosyası, adım 10 ve 15). Yalnız değişen sahne yeniden çizilir; süre değiştiyse haritada öğenin sınırı değişir (`harita.py kur`, akış planı yeniden yazar), sonraki Berk o kadar kısalır. Sonra yeni sürüm (`contentos:pano`), `kareler` verisi yeni ayarla yenilenir, belgeye `durum` (`yapildi` ve `surum`, ya da `yapilmadi` ve nedeni `cevap`ta).

## Kayıt

Biten her sahnenin klibi videonun `kurgu/sahneler/<id>.mp4` dosyası olur (4K kopyası `<id>_4K.mp4`), alt metin katmanı `kurgu/katmanlar/<id>.webm` (saydam; 4K `<id>_4K.webm`); id ve kare sayısı `kurgu/plan.json`'daki gibi, birleştirme motoru oradan alır. Değişen klip eskisinin üstüne yazılmaz; eskisi adına tarih eklenerek kalır. Yan metin kiti Berk'in kadrajını devralır: devraldığı ölçek ve konum `kurgu/birlestir_denetim.txt`'de. Onaylanan stil karesinin (videonun dünyası) tarihi `onaylar.stil_karesi`ne yazılır; panoda `duraklar.kareler` ve gömülü `kareler` güncellenir.
