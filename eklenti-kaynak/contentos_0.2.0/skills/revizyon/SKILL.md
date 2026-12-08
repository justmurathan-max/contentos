---
name: revizyon
description: "Kullanıcının notlarını videoya dar ve doğrulanabilir biçimde uygular: notu ayırır, yalnız etkilenen yeri değiştirir, geri kalanın aynı kaldığını kanıtlar, genel kuralı Marka Beyni'ne taşır. Kullanıcı zaman kodlu not verdiğinde (\"2:28 daha smooth olsun\", \"1:06'da B-roll olmasın\"), \"şurayı değiştir\", \"bunu kaldır\", \"öncekine dönelim\", \"notlarım var\" dediğinde ve panodan kopyalanmış notlar (\"… üstüne notlar (zamanlar bu dosyaya göre):\") geldiğinde açılır."
---

# Revizyon

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın. Video kaydını ve günlüğün son bloğunu okursun: hangi sürüme not veriliyor, zamanlar o sürümün zamanları.

## Panodan gelen notlar

Kullanıcı notu panonun Sürümler ekranında almışsa metin şöyle başlar: "<video>, <dosya adı> üstüne notlar (zamanlar bu dosyaya göre):", altında satır satır zaman kodu ve not.

- Zamanlar başlıktaki dosyanın zamanlarıdır, videonun değil. Dosya bütün video değilse (kısa önizleme, sahne derlemesi, değişiklik derlemesi) her zamanı o dosyanın günlük bloğundaki "Kesitler:" satırıyla videonun zamanına çevirirsin.
- Çeviremediğin notta tahmin yürütmezsin; hangi sahne olduğunu tek soruyla sorarsın.
- Başlıktaki dosya son teslim edilen sürüm değilse bunu tek cümleyle söyler, notun bugünkü sürümde hâlâ geçerli olup olmadığına kareyle bakarsın.

Sonrası aşağıdaki sırayla aynıdır.

## 1. Notu al ve ayır

Her notu kullanıcının kelimeleriyle günlüğe yazarsın, sonra ayırırsın:

- **Video notu:** bu videonun bir yeri. Yalnız orası değişir.
- **Genel kural:** "hep", "bundan sonra", "bir daha", "hiçbir yerde" diyorsa ya da not bir türe aitse (bütün alt metinler, bütün geçişler). Bu videoda bütün örneklerine uygulanır ve `contentos:marka-beyni` ile kural olur.
- **Belirsiz not:** iki anlama geliyorsa tahmin yürütüp bütün videoyu çizmezsin. Ucuz yoldan sorarsın: tek soru, ya da iki duran kare, ya da 10 saniyelik önizleme.

## 2. Dar uygula

- Yalnız istenen değişir. "Daha smooth" kamera eğrisidir; süre, tempo, cümle arası sessizlik değildir. "Şu sesi kaldır" o sestir; ses dilinin tamamı değildir.
- Notun çözümü başka bir yeri de değiştirmek zorundaysa (öğe uzayınca arkasındaki kayıyor) bunu yapmadan önce tek cümleyle söylersin.
- Not bir kilidi yeniden açıyorsa (yeni öğe tipi, yeni yapı) önce duran kare.
- Görmediğin iyileştirmeyi kendiliğinden eklemezsin; fark ettiğin sorunu önerirsin, uygulamak için söz beklersin.
- Reddedilen sürümün önerilerini geri getirmezsin. "Öncekine dönelim" denirse o sürümün dosyalarına dönülür; kullanıcının saklamak istediği parça varsa yalnız o kalır.

## 3. Çiz

Yalnız etkilenen sahne ve parçalar yeniden çizilir; gerisi önceki sürümden alınır. Zaman çizgisi kaydıysa (kesim, uzama) kaymanın ardındaki öğeler ve ses olayları yeni zamana taşınır.

## 4. Kanıtla

- Değişen her yerin karesine bakarsın: not karşılanmış mı.
- Dokunulmayan yerler önceki sürümle kare kare aynı; ses değişmediyse ses paketleri aynı.
- Genel kural olduysa videodaki bütün örnekleri sayar, hepsinin değiştiğini denetlersin.

## 5. Teslim et

`contentos:denetim-ve-teslim`: yeni sürüm adı, değişiklik derlemesi, kısa not. Notta her maddeyi kullanıcının sırasıyla karşılarsın: yapıldı, yapılmadı ve neden, soru. Uygulanmayan not `acik_notlar`da kalır. `asama: 8`.

## Sık gelen notların okunuşu

- "AI slop duruyor": genel kart, karo, rozet, parlak küre, gereksiz parıltı. Editörün karesine ya da onaylı neon sahneye döner, duran kareyle gösterirsin.
- "Çok fazla": yoğunluğu azaltırsın (ses olayı, öğe, zoom); kalan öğelerin görünümüne dokunmazsın.
- "Durağan": çok yavaş yakınlaşma ve onaylı öğelerle hareket; sert zoom ve küçük yan öğeler eklemezsin.
- "Bozulma var" (geçişte): kesime hizalama; birkaç karelik Berk sızması ararsın.
- "Kopuk": eklediğin sessizlik ya da uzattığın geçiş; tempoyu konuşmanın ritmine geri alırsın.
