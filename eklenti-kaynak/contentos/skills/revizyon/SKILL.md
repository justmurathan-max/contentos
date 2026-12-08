---
name: revizyon
description: "Kullanıcının notlarını videoya dar ve doğrulanabilir biçimde uygular: notu ayırır, yalnız etkilenen yeri değiştirir, geri kalanın aynı kaldığını kanıtlar, genel kuralı Marka Beyni'ne taşır. Kullanıcı zaman kodlu not verdiğinde (\"2:28 daha smooth olsun\", \"1:06'da B-roll olmasın\"), \"şurayı değiştir\", \"bunu kaldır\", \"öncekine dönelim\", \"notlarım var\" dediğinde ve panoda notlar bırakıldığında (\"devam\") açılır."
---

# Revizyon

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın. Video kaydını ve günlüğün son bloğunu okursun: hangi sürüme not veriliyor, zamanlar o sürümün zamanları.

## Panodan gelen notlar

Notlar panonun `notlar` koleksiyonundadır (`contentos:pano`): `{video, durak, surum, metin, zaman}` ve ya `t` (saniye; `cizim` olabilir) ya da `genel: true`; harita notunda `oge`.

- `t` notun bırakıldığı durağın dosyasının (`surum`) zamanıdır. Dosya bütün video değilse (önizleme, sahne derlemesi, değişiklik derlemesi) zamanı o dosyanın günlük bloğundaki "Kesitler:" satırıyla videonun zamanına çevirirsin.
- `cizim` notla birlikte o kareye çizilen işaretlerdir; kareyi açıp işarete bakarsın.
- `genel: true` saniyeye bağlı değildir: durağın ya da videonun bütününe nottur. Pipeline ekranında bırakılan genel not `durak: 'pipeline'`.
- `oge` haritadaki öğenin id'sidir; not o öğeye aittir.
- Çeviremediğin ya da iki anlama gelen notta tahmin yürütmezsin; soruyu panoya yazarsın: nota `durum: 'soru'` ve `cevap` (sorunun metni). Murathan `yanit` yazar. Yeniden sorman gerekirse önceki soru ve cevabı `konusma` listesine (`{soru, yanit}`) taşır, `yanit`ı siler, yeni `cevap` yazarsın.
- Notun durağındaki sürüm son sürüm değilse bunu tek cümleyle söyler, notun bugünkü sürümde hâlâ geçerli olup olmadığına kareyle bakarsın.
- Kareler'de kaydedilen sahne değişikliği (`sahne`) sahne işidir: `contentos:sahne-kartlari`.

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

`contentos:denetim-ve-teslim`: yeni sürüm adı, değişiklik derlemesi, kısa not. Notta her maddeyi kullanıcının sırasıyla karşılarsın: yapıldı, yapılmadı ve neden, soru. Her notun panodaki belgesine durumu yazılır (Marka Beyni 14): `yapildi` ve `yeni: {surum, t}` (genel notta `t` yok), `yapilmadi` ve nedeni `cevap`ta, `soru` ve `cevap`. Bunlar panoda sohbette notun altında Claude'un cevabı olarak görünür: `cevap` Murathan'a yazılmış kısa cümledir. Uygulanmayan not `acik_notlar`da kalır. `asama: 8`. Bir revizyon turu bir iştir: tur teslim edilince devir notu.

## Sık gelen notların okunuşu

- "AI slop duruyor": genel kart, karo, rozet, parlak küre, gereksiz parıltı. Editörün karesine ya da onaylı neon sahneye döner, duran kareyle gösterirsin.
- "Çok fazla": yoğunluğu azaltırsın (ses olayı, öğe, zoom); kalan öğelerin görünümüne dokunmazsın.
- "Durağan": çok yavaş yakınlaşma ve onaylı öğelerle hareket; sert zoom ve küçük yan öğeler eklemezsin.
- "Bozulma var" (geçişte): kesime hizalama; birkaç karelik Berk sızması ararsın.
- "Kopuk": eklediğin sessizlik ya da uzattığın geçiş; tempoyu konuşmanın ritmine geri alırsın.
