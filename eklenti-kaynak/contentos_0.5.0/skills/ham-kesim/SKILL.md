---
name: ham-kesim
description: "Ham çekimi kurguya hazırlar: mikrofonu eşler, kelime zamanlarını çıkarır, tekrar ve takılmaları keser; video uzunsa panonun Kesim ekranında script üstünde kesim önerisi verir. Kullanıcı \"ham kesim\", \"tekrarları at\", \"kes\", \"videoyu temizle\", \"kısaltmamız lazım\", \"şu kesimleri uygula\" dediğinde ve yeni videonun ilk adımında açılır."
---

# Ham kesim

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın. Ham kesimi motor yapar: ContentOS klasöründe `motor/ham-kesim` (tarifi klasördeki OKU.md). Betik yazmazsın, motoru kullanırsın; motorda olmayan bir şey gerekirse motora eklersin.

## Motor

- **Yeni video:** `python3 motor/ham-kesim/hamkes.py kur <id> "<ham klasörün Mac yolu>"`. Kameralar dosya adından bulunur (yan, ön); ana kamera ve ses yan kameranın yaka mikrofonu; script klasördeki PDF; ayrı mikrofon için `--ses`. Ayar videonun `ham.json`'u.
- **Çalıştırma:** Mac'te «ContentOS Akisi» (süre sınırı yok, gece çalışır); Mac kabuğunda `cd motor && python3 akis.py calis --sure 160` (her çağrı kaldığı yerden; kabukta whisper yok, döküm ve denetim gece sırasında ya da bulutta `hamkes.py calis <id> --yalniz dokum,denetim` ile). Durum `motor/AKIS.md`, ayrıntı `motor/ham-kesim/SIRA.md`.
- **Bakış (senin işin):** her video için `kurgu/kesim_denetim.txt` okunur: atılanlar, kalmış tekrar, gizli söz, beklenmeyen söz, uzun sessizlik. Düzeltme `kurgu/kesim_ayar.json`'a yazılır: `at`, `tut` kelime sırasıyla, `atzaman`, `tutzaman`, `es` kaynak saniyesiyle. Akış yeniden çalışınca yalnız etkilenen aşamalar ve yama yürür. Bakış bitince `python3 motor/akis.py isaretle <id> kesim_bakisi`; Murathan'ın panodaki kesim onayı `python3 motor/akis.py onay <id> kesim` ile kayda girer. Kesim sonradan değişirse bakış ve onay kendiliğinden yeniden açılır.

Aşağıdaki sıra motorun yaptığıdır; kural değişirse motor ve bu beceri birlikte değişir.

## Sıra

1. **Kaynağı ölç.** Kare hızı, çözünürlük, süre, ses kanalları. Çıktı kaynağın kare hızında ve çözünürlüğünde olur; kare hızı yükseltilmez.
2. **Mikrofonu eşle.** Ayrı ses kaydı varsa kameranın sesiyle hizalanır (çapraz korelasyon), kayma örnek düzeyinde denetlenir.
3. **Kelime zamanları.** faster-whisper ile kelime düzeyinde döküm; zamanlar ses enerjisine oturtulur (kelime başı önündeki sessizliğin bitişidir). Döküm duraklamalarda 0–0,4 sn şaşar, başlıklarda 0,2–0,3 sn erken verir; kesim ve öğe zamanı için dökümü değil ses enerjisini esas alırsın.
4. **Tekrar ve takılma.** Aynı cümlenin yeniden okunuşları, yarım kalan cümleler, uzun boşluklar. Tekrarlarda çoğu zaman son okunuş kalır; hangisinin kalacağından emin değilsen kesmez, listede işaretlersin.
5. **Kesim listesi.** Kaynak karesiyle yazılır. Kesim kare sınırında ve sesin duraklamasındadır. Pay: sözcük sonuna 80 ms, sonraki sözcükten önce 120 ms. Duraklamada kaynakta zaten bir atlama varsa kesim oradan başlar. Birleşimde 20 ms yumuşak ses geçişi; tık kalmaz.
6. **Çiz.** Değişiklikte yalnız etkilenen parçalar yeniden çizilir, gerisi önceki çizimden alınır.
7. **Denetle.** Çıktıyı yeniden döker, her birleşimi dinleme yerine ölçümle ve kareyle denetlersin: yarım kelime yok, birleşimde tek karelik sıçrama dışında görüntü bozulması yok, ses ve görüntü kaymıyor.
8. **Kayda yaz.** Kesilmiş kaynağın yolu, kelime zamanları (kesim sonrası zamanla), kesim listesi; `asama: 1`. Panoda `videolar/<id>`: `akis: 'kesim'`, `duraklar.kesim` (`contentos:pano`).

## Renk

Kurguya renk ayarı yapılmış kaynak girer; birleştirici ikinci kez renk uygulamaz. Renk ayarını kimin, neyle yaptığı kayıtta yoksa bu yalnız kullanıcıda olan bilgidir: tek soruyla öğrenir, kayda yazarsın.

## Dış editöre gidecekse

Kesimlerde 0,3–0,7 sn nefes bırakırsın; editör kendi ritmini kurar. Ardından `video-kurgu-briefi` becerisiyle brief.

## Kesim önerisi (video uzunsa)

Kullanıcı "kısaltmamız lazım" derse ya da video hedef süreyi aşıyorsa:

1. Scripti kesilmiş sesin kelime zamanlarıyla hizalarsın.
2. Kesilebilecek yerleri bulursun: tekrar eden fikir, uzun örnek, konuya dönmeden önceki geçiş cümlesi. Bölümün ana cümlesine, haritanın maddesine ve çağrı cümlesine dokunmazsın.
3. Öneri panonun Kesim ekranına gider (Marka Beyni 7): script, kesilecek yerler üstü çizili kırmızı ve numaralı, her birinin yanında kazanılan saniye, zaman kodu ve neden. Her kesim tek tıkla kalır ya da gider, toplam süre o anda değişir. Öneri sayfaya gömülü veridir: videonun `kesim` alanı (`veri_kur.py`), içinde `kesimler: [{no, i0, i1, a, b, neden}]` (kelime sırası ve saniye), bölümler ve süre. Durak `duraklar.kesim`: `{tip: 'kesim', surum, surumId, onay: '<video>__kesim__<surumId>'}`; `sende`ye `kesim` eklenir.
4. Murathan seçer ve onaylar; seçim `onaylar/<video>__kesim__<surumId>` belgesinin `secilen` listesindedir. Toplam kazancı söyler, seçilen kesimleri uygular, kesimin içinde kalan öğeleri çıkarır, kesime taşanları kesimde bitirirsin.

Neyin kesileceğine sen karar vermezsin; önerir, seçimi beklersin.
