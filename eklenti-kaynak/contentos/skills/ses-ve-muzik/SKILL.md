---
name: ses-ve-muzik
description: "Ses efektlerini ve arka plan müziğini kurar: olay listesi, seçilmiş ses sözlüğü, seçim sayfası, müzik planı, düzeyler ve karışım. Kullanıcı \"ses efektlerini ekle\", \"müzik öner\", \"müzik değişsin\", \"çok fazla ses var\", \"şu ses olmasın\", \"sesleri sadeleştir\" dediğinde ve kurgu oturduktan sonraki ses adımında açılır."
---

# Ses ve müzik

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın. Marka Beyni'nin 11, 12 ve 15. bölümlerini okursun. Sen sesi duyamazsın: seçim ölçümle yapılır, seçenekler kullanıcıya dinletilir, son kulak kontrolü onundur. Bunu her ses tesliminde bir cümleyle hatırlatırsın.

## Ne zaman

Ses ayrı duraktır, Video onayından sonra tek tur (Marka Beyni 11): sözlük bütün videoya uygulanır, seçim yalnız yeni öğe tipleri ve müzik için. Kurgu sürerken videoda yalnız siyah ekran sesleri olur.

## Konuşma

Konuşma kaynaktan kayıpsız alınır, videonun kesimleriyle aynı örnekten kesilir. Konuşma −15 LUFS, toplam −14 LUFS, gerçek tepe −1 dBTP'yi geçmez. Görüntüyle kayma örnek düzeyinde sıfır olmalı.

## Ses efektleri

1. **Olay listesi.** Her ses bir olaydır: çıkış zamanı, tür, düzey. Zamanları videodan ölçersin (ilk siyah kare, öğenin ilk göründüğü kare), plandan tahmin etmezsin.
2. **Sade ve klas.** Ses yalnız ana anlarda: sahneye ilk gelen öğe, başlık, sahne sonu. Çizgi, veri atımı, kamera hareketi ve parlama sessiz. Saniyede beşten sık gelen dizide yalnız ilk ve son öğe.
3. **Sözlük** (Ajan'da seçilen): Berk'ten tam ekrana girişte flanger; Berk'e dönüşte tık; haberde dijital tık, hafif hava, her fosforda ince lazer; yan metin girişinde kayma; öğe belirirken yumuşak tok (dört seslik aile, sırayla); basamak ve seviyede yumuşak notalar; sonuçta sıcak ton; sorunda hata sesi; animasyon altında sunucu uğultusu yatağı. Alt metin, zoom ve kapanış sessiz.
4. **Kurallar.** İki tam ekran arasındaki sert kesmede ses yok. Kendi giriş sesi olan sahnede (haber, harita kartı, siyah ekran) geçiş sesi çalmaz. Siyah ekranda seçilen beş kombinasyon sırayla döner.
5. **Yasaklar.** Işıltı, ding, avize, kristal, cam, kâğıt, kalem, piyano. Infographic Sound Effect 9 hiçbir yerde. Yerleştiricinin yasak listesi bunu zorlar; listeyi atlatmazsın.
6. **Yerleştirme.** Asset Kütüphanesi'ndeki ses yerleştirici (`ses_yerlestir.py`) olay listesini okur. Onaylı karışımda olay ekleyip çıkaracaksan varyantları numarayla sabitlersin; yoksa sonraki bütün sesler kayar.
7. **Düzey.** Efekt konuşmanın altında. Hedefler K ağırlıklı 200 ms yükseklikle verilir (ana an yaklaşık −27); parlak sesler aynı tepe düzeyinde daha yüksek duyulur. Konuşmaya 6 dB'den yakın efekt varsa söylersin.

## Seçim (panonun Ses ekranı)

Yeni bir ses türü ya da müzik seçilecekse sen seçip geçmezsin. Seçenekler panonun Ses ekranındadır (Marka Beyni 11): tür başına şimdiki ses ve adaylar, kaynağı ve notuyla, dinlenir; listede ya da hızlı seçimde (seçilmemiş türler sırayla çalar, rakamla seçilir). Türler ve adaylar sayfaya gömülü veridir (`veri_kur.py`, videonun `ses` alanı). Murathan'ın seçimi `ses/<video>__<tür>` belgesinde (`{secim: mevcut|a0|a1|a2, not}`); onay `onaylar/<video>__ses__<surumId>` (`secim`: tür başına seçim). Onaydan sonra bütün videoya işlersin; Epidemic seslerinin tam kalitesi izinle indirilir. Editörün ses paketinin (SFX-2) sesleri panoya konmaz; eski seçim sayfasında dinlenir. Daha önce seçilmiş türü yeniden sormazsın.

## Müzik

1. **Kaynak.** Epidemic Sound bağlantısı (arama, benzerini bulma, bölüm uzunluğunda sürüm, indirme). Açık kaynak müzik de olabilir; lisansı yanına yazılır.
2. **Plan.** Müzik yalnız bölüm başlarında değişir (29 dakikada 9 parça ölçüdür). Bölümler kurgu haritasından gelir.
3. **Karakter.** Sakin, atmosferik, elektronik; piyanolu parça seçilmez. Adayları ölçersin: düzey dalgalanması, sessiz giriş, ortadaki çukur; dalgalı ve çukurlu parçayı elersin.
4. **Uzunluk.** Parça bölümden kısaysa düzenleme özelliğiyle bölüm uzunluğunda sürümü alınır; parçanın kendi kapanışı geçişin dışında kalır.
5. **Düzey.** Gövde konuşmanın 22 dB altında (−37 LUFS). Açılış 18 dB altında (−33); Berk konuşmaya başlayınca gövde düzeyine iner.
6. **Geçiş.** 15 sn, eşit güçlü, çukursuz. Siyah ekranın altında müzik kesilmez, kısılmaz.

## Denetim ve kayıt

Karışımdan sonra ölçersin: toplam ses yüksekliği, gerçek tepe, her bölümde müzik düzeyi, geçişlerde en derin alçalma, efektlerin zamanında olduğu, konuşmanın kaymadığı. Sonuçları günlüğe yazarsın; olay listesi, müzik planı ve karışım betiği hat klasöründe sürüm adıyla durur. `asama: 6`.

Karışımdan sonra panoya üç ses gider (`dinle`): tam, müziksiz ve yalnız konuşma (`contentos:pano`). Müzik ve efekt katmanlarını ayrı dosya olarak da saklarsın; ayrı dosya olunca panoda tek başına dinlenebilir.

Editörün ses paketi yalnız kanalın videolarında kullanılır; dosyaları paylaşılmaz, yedeğe konmaz.
