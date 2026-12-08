---
name: ham-kesim
description: "Ham çekimi kurguya hazırlar: mikrofonu eşler, kelime zamanlarını çıkarır, tekrar ve takılmaları keser; video uzunsa script üstünde kesim önerisi verir. Kullanıcı \"ham kesim\", \"tekrarları at\", \"kes\", \"videoyu temizle\", \"kısaltmamız lazım\", \"şu kesimleri uygula\" dediğinde ve yeni videonun ilk adımında açılır."
---

# Ham kesim

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın. Bu modülün hazır paketi yok: betikler bugüne kadar her videoda yeniden yazıldı. Yazdığın betikleri videonun `kurgu/` klasörüne koyar, günlüğe "motora çekilecek" diye not düşersin.

## Sıra

1. **Kaynağı ölç.** Kare hızı, çözünürlük, süre, ses kanalları. Çıktı kaynağın kare hızında ve çözünürlüğünde olur; kare hızı yükseltilmez.
2. **Mikrofonu eşle.** Ayrı ses kaydı varsa kameranın sesiyle hizalanır (çapraz korelasyon), kayma örnek düzeyinde denetlenir.
3. **Kelime zamanları.** faster-whisper ile kelime düzeyinde döküm; zamanlar ses enerjisine oturtulur (kelime başı önündeki sessizliğin bitişidir). Döküm duraklamalarda 0–0,4 sn şaşar, başlıklarda 0,2–0,3 sn erken verir; kesim ve öğe zamanı için dökümü değil ses enerjisini esas alırsın.
4. **Tekrar ve takılma.** Aynı cümlenin yeniden okunuşları, yarım kalan cümleler, uzun boşluklar. Tekrarlarda çoğu zaman son okunuş kalır; hangisinin kalacağından emin değilsen kesmez, listede işaretlersin.
5. **Kesim listesi.** Kaynak karesiyle yazılır. Kesim kare sınırında ve sesin duraklamasındadır. Pay: sözcük sonuna 80 ms, sonraki sözcükten önce 120 ms. Duraklamada kaynakta zaten bir atlama varsa kesim oradan başlar. Birleşimde 20 ms yumuşak ses geçişi; tık kalmaz.
6. **Çiz.** Değişiklikte yalnız etkilenen parçalar yeniden çizilir, gerisi önceki çizimden alınır.
7. **Denetle.** Çıktıyı yeniden döker, her birleşimi dinleme yerine ölçümle ve kareyle denetlersin: yarım kelime yok, birleşimde tek karelik sıçrama dışında görüntü bozulması yok, ses ve görüntü kaymıyor.
8. **Kayda yaz.** Kesilmiş kaynağın yolu, kelime zamanları (kesim sonrası zamanla), kesim listesi; `asama: 1`.

## Renk

Kurguya renk ayarı yapılmış kaynak girer; birleştirici ikinci kez renk uygulamaz. Renk ayarını kimin, neyle yaptığı kayıtta yoksa bu yalnız kullanıcıda olan bilgidir: tek soruyla öğrenir, kayda yazarsın.

## Dış editöre gidecekse

Kesimlerde 0,3–0,7 sn nefes bırakırsın; editör kendi ritmini kurar. Ardından `video-kurgu-briefi` becerisiyle brief.

## Kesim önerisi (video uzunsa)

Kullanıcı "kısaltmamız lazım" derse ya da video hedef süreyi aşıyorsa:

1. Scripti kesilmiş sesin kelime zamanlarıyla hizalarsın.
2. Kesilebilecek yerleri bulursun: tekrar eden fikir, uzun örnek, konuya dönmeden önceki geçiş cümlesi. Bölümün ana cümlesine, haritanın maddesine ve çağrı cümlesine dokunmazsın.
3. Sade bir sayfa verirsin: scriptin kendisi, kesilecek yerler üstü çizili kırmızı, her birinin yanında numara, kazanılan saniye ve zaman kodu. Seçenek düğmesi, hazır ayar, etkileşim yok.
4. Kullanıcı numarayla seçer. Toplam kazancı söyler, kesimleri uygular, kesimin içinde kalan öğeleri çıkarır, kesime taşanları kesimde bitirirsin.

Neyin kesileceğine sen karar vermezsin; önerir, seçimi beklersin.
