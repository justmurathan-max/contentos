# Ham kesim motoru

ContentOS'un ham kesim aracı. Ham çekimden (bir ya da iki kamera, isteğe bağlı ayrı mikrofon) kesilmiş videoyu çıkarır, birden çok videoyu sırayla işler. 25 Kasım'da 15-dakika, 7-beceri ve 7-yapay-zeka-isi için yazılan hattın tek yerde toplanmış hali. Algoritmalar aynı, yollar ve video adları ayardan gelir.

Doğrulama (26 Kasım): 7-beceri'nin kaydedilmiş dökümü ve elle verilen kararlarıyla aynı 78 aralığı (18:43,09) ve aynı kamera eşlemesini (4,13328 sn, 6,65 ppm) verdi. Python 3.9 ve 3.13'te aynı sonuç. İki kameralı deneme videosunda baştan sona, bütçeli parça parça çalışmada ve aralık değişince yamada kare denetimi temiz çıktı.

## Aşamalar

| Aşama | Ne yapar | Çıktı (videonun kurgu klasöründe) |
|---|---|---|
| ses | kameraların sesini MP4'ün içinden okur (videoyu okumaz) | ses_<kamera>_16k.wav, ses_<kamera>.json, ses kaynağı için ses_<kamera>.wav (48 kHz) |
| es | kameraları ana kameraya eşler (zarfla kaba, 12 noktada GCC-PHAT ince, saat farkı) | ham_is/eslem.json |
| dokum | kelime zamanlı döküm: Mac'in kendisinde MLX (whisper-large-v3-turbo), başka yerde faster-whisper large-v3-turbo (int8, VAD açık) | dokum_ham.jsonl |
| karar | tekrar, takılma, elle kararlar (kesim_ayar.json), scripte hizalama | kesim_karar.json, kesim_inceleme.txt |
| aralik | sessizliğe ve kare sınırına oturan kesim aralıkları, uzun sessizlik kısaltma, ek yeri cilası, kamera eşlemesi | kesim_aralik.json (eski sürüm kesim_aralik_vN.json) |
| denetim | kesilmiş sesin yeniden dökümü, kalmış tekrar, beklenmeyen söz, uzun kelime, sesli boşluk, VAD'sız pencere ve blok dökümü | kesim_denetim.txt (tek dosya), dokum_kesilmis.jsonl, denetim/ |
| cizim | her kamerayı parça parça 10 bit 4:2:2 H.264'e çizer; aralık değişince eski parçaları kopyalar (yama) | ham_is/cizim_<kamera>/ |
| fin | kesilmiş sesi kurar (ek yerinde 20 ms yumuşatma), AAC'yi ve moov'u yazar | kaynak klasörde «<ad> <kamera> - kesilmiş.mp4», «<ad> - kesilmiş ses.wav» |
| kontrol | örnek karelerde çıktıyı kaynakla, iki kameranın hareket izini birbiriyle karşılaştırır | ham_is/kontrol.txt |
| kayit | durum.json'da ham_kesim alanı, aşama ve sıradaki adım; gunluk.md'ye blok | |

Her aşama girdilerinin parmak izini ham_is/asamalar.json'a yazar. Girdi değişince (örneğin kesim_ayar.json) o aşama ve sonrası kendiliğinden yeniden çalışır; değişmeyen aşama atlanır. Hata veren video sırayı durdurmaz, iki denemeden sonra beklemede kalır. Sıranın özeti bu klasörde SIRA.md, motorun ayrıntılı günlüğü videonun ham_is/motor_gunlugu.txt dosyasında.

## Nerede çalışır

- **Mac'in kendisi (gece sırası):** «Ham Kesim Kurulum.command» bir kere çalışır (Python ortamı ve model, iCloud dışında ~/Library/Application Support/ContentOS). Sonra «Ham Kesim Sirasi.command»: süre sınırı yok, döküm dahil her aşama, Mac uyumaz (caffeinate). İlk çalıştırmada macOS, Terminal'in bu klasöre ve harici diske erişimini sorar.
- **Mac VM'i (Claude'un Mac kabuğu):** `cd ".../ContentOS/motor/ham-kesim" && python3 hamkes.py calis --sure 160`. Her çağrı en çok 180 sn; iş kaldığı yerden sürer. Burada whisper yok: dokum ve denetim "bekliyor" kalır, diğerleri sürer.
- **Bulut:** döküm ve denetim için. Motorun kopyası ve 16 kHz ses buluta alınır, `python3 hamkes.py calis <id> --sure 540` ya da tek ses için `python3 hamkes.py dokum ses_16k.wav dokum_ham.jsonl --sure 540`; sonuç Mac'e geri yazılır. Deneme için `HK_CONTENTOS` ortam değişkeni ContentOS kökünü değiştirir.

Bir kameranın çizimi başladığı ortamda bitmelidir: kodlayıcı farklı ortamda yarım iş baştan çizilir.

## Yeni video

1. `python3 hamkes.py kur <id> "<kaynak klasörün Mac yolu>"` → videolar/<id>/ham.json. Kameralar dosya adından bulunur (adında «yan» geçen yan, «ön» geçen ön), ana kamera yan, ses ana kameranın sesi, script klasördeki PDF. Ayrı mikrofon için `--ses dosya.wav`, başka ana kamera için `--ana on`, çıktı başka klasöre `--cikti "<klasör>"`, çıktı adı `--ad "<ad>"`. Klasördeki bütün videolar tek kameranın ardışık kayıtlarıysa (Sony'nin C1177.MP4, C1178.MP4… dosyaları) `--tek-kamera yan`: dosyalar ad sırasıyla tek zaman çizgisi olur.
2. Sıra: «Ham Kesim Sirasi.command» ya da VM'de `calis`.

ham.json alanları: `kaynak_klasor`, `kameralar` [{ad, etiket, dosya, ana}], `ses` ({kamera, kanal} ya da {dosya}), `script`, `cikti_klasor` (boşsa kaynak klasör), `cikti_ad`, `hotwords`, `sira` (false ise sıraya girmez).

## Sabah: Claude'un işi

1. SIRA.md'ye bakılır.
2. Her video için kurgu/kesim_denetim.txt okunur (karar verilecek her şey orada).
3. Düzeltme kurgu/kesim_ayar.json'a yazılır: `at`, `tut` kelime sırasıyla ([ilk, son, neden] / [ilk, son]; sıra dokum_ham.jsonl'daki kelimelerin zaman sırası, kesim_inceleme.txt'teki numaralar), `atzaman`, `tutzaman`, `es` kaynak saniyesiyle ([başlangıç, bitiş]). `notlar` serbest.
4. Sıra yeniden çalışır: karar, aralık, denetim, yama, son ses, kare denetimi ve kayıt yalnız gerektiği kadar yürür. Belirli bir aşamadan zorla: `--den karar`. Çizim istemeden: `--cizim-yok`.

## Sınırlar

- Ham dosyaya dokunmaz, dosya silmez; eski sürümler ve iptal edilen işler yanına adla taşınır.
- Kameraların kare hızı aynı olmalı. Ses 16 bit PCM ya da ffmpeg'in açabildiği her biçim; son ses 48 kHz.
- Görüntü kaynağın renksiz (log) hali; çıktı etiketi bt709 / sınırlı aralık (25 Kasım'la aynı). Renk ayrı adım.
- Tekrar bulma kuralları ve aralık ölçüleri 25 Kasım hattıyla aynı; değişiklik Marka Beyni'ne ve buraya birlikte yazılır.

Sürüm 1.0, 26 Kasım 2026.

## Döküm: MLX (27 Kasım)

Mac'in kendisinde (Apple çipi) döküm MLX ile yapılır: aynı model (whisper-large-v3-turbo), 7-yapay-zeka-isi'nin 5 dakikasında faster-whisper'la kelime farkı %2,1, kelime zamanı farkı ortanca 0 ms, 2,6 kat hızlı (70 sn yerine 27 sn). Kıyas: kiyas/ («Whisper Kiyas.command») ve «ContentOS - Ham Kesim Motoru» belgesi.

- Ortam ayrı: ~/Library/Application Support/ContentOS/mlx-venv (Python 3.12, mlx-whisper). «Ham Kesim Kurulum» kurar, modeli hazırlar, HAZIR işaretini yazar ve kiyas/deneme_5dk.wav ile denemeyi çalıştırır.
- hk/dokum.py: HAZIR işareti varsa ve süre sınırı yoksa dok() hk/dokum_mlx.py'yi ayrı süreç olarak çalıştırır (bütün ses tek seferde); olmazsa faster-whisper devralır. HK_MLX=0 ile kapatılır.
- MLX'te hotwords ve VAD yok. VAD'sız pencere denetimi (vadsiz) faster-whisper'da kaldı. Mac kabuğunda ve bulutta değişiklik yok.
- Eski hali: motor/_yedek/2026-11-27_mlx_oncesi/.

## Ardışık dosyalar (2 Aralık)

Kamera her kayıtta yeni dosya açıyorsa (Sony: C1177.MP4, C1178.MP4…) bir kameranın `dosya` alanı liste olur; dosyalar ad sırasıyla tek zaman çizgisidir. Kurulum: `kur <id> "<klasör>" --tek-kamera yan --ad "<ad>"`. İlk kullanım: 1-video (6 dosya, 37:25).

- **ses:** dosyaların sesi sırayla eklenir; her dosyanın sesi kendi kare sayısına denk örneğe kırpılır ya da sessizlikle tamamlanır (fark ses_<kamera>.json'da `ses_fark`), dosya sınırlarında 20 ms yumuşak çıkış ve giriş. Dosyaların kare hızı, çözünürlüğü ve ses biçimi aynı olmalı. Sınırlar: ses_<kamera>.json → video.parcalar [{dosya, ilk, kare}].
- **döküm, karar, aralık, denetim:** değişmedi; zaman çizgisi tek kayıt gibi.
- **çizim:** aralıklar dosya sınırında bölünür (bir parça iki dosyaya taşmaz); her parça kendi dosyasından, dosyadaki karesiyle çizilir (job.json'da `srcs`). Yama aynı.
- **kare denetimi:** örnek kare kendi dosyasında aranır; dosya ya da ek sınırına 4 kareden yakın örnek atlanır.
- Tek dosyalı videolarda davranış aynı. Deneme (2 Aralık, Mac kabuğu): üç dosyalı sentetik videoda sınırı aşan aralıklarla çıktının 430 karesinin hepsi beklenen kaynak karesiyle aynı, ses örnek sayısı tam; tek dosyalı videoda aynı sonuç. Eski hali: motor/_yedek/2026-12-02_cok_dosya_oncesi/.

## Gürültülü kayıtta sessizlik eşiği (2 Aralık)

Aralık hesabının sessizlik eşikleri (THR -45 dB; ek yerlerindeki -40 ve -42) gürültü tabanı -50 dB ve altındaki yaka mikrofonu kayıtlarına göre kuruldu. Kaydın tabanı (ses zarfının %10'luk dilimi) bunun üstündeyse eşikler aynı kadar yukarı alınır, en çok 12 dB (kelime.kaydirma); konuşma düzeyi eşikleri (-33, -20) değişmez, kayma kesim_aralik.json'da rapor.esik_kaydirma_db. Temiz kayıtlarda kayma 0, sonuç aynı. İlk kullanım 1-video: taban -41 dB, kayma 9,1 dB; kaydırmadan önce hiç sessizlik bulunamamıştı (32 aralık, 28:59, kısalan 0), sonra 105 aralık, 24:20, kısalan 73. Denetimin (denetim.py) -45 ve -38 eşikleri de aynı kaymayla (bir sonraki çalıştırmadan itibaren; 2 Aralık gecesi çalışan akış eski haliyle sürdü). Eski hali: motor/_yedek/2026-12-02_esik_oncesi/.
- Kare denetiminin girdisi çıktının yolunu bu ortamda çözer (yol_coz); önceden Mac kabuğunda çıktı bulunamayınca ham kesim "bitmedi" görünüyordu (2 Aralık).

## Parçalı ikinci kamera (5 Aralık)

Ana olmayan kamera birden çok ardışık dosyadaysa ve kaydı arada durmuşsa (1-video: yan kamera, altı dosya, üç yerde çekim yok) dosyalar tek doğruyla eşlenemez. Böyle kamerada:
- es: her dosya ayrı eşlenir. Dosyanın ses zarfı ana sesin içinde, önceki dosyanın bitişinden sonra aranır; ardından 12 noktada GCC-PHAT, aykırı noktalar atılır; artık 20 ms'yi geçerse aşama durur. Sonuç `ham_is/eslem_parcali.json` (dosya başına c, k ve ana kameranın zamanında t0–t1). `eslem.json` değişmez: aralık aşaması ona bağlı, kesim yeniden hesaplanmaz.
- cizim: kameranın kesim listesi kendi kare hızında kurulur. Ana kameranın kesimdeki [F, F+n) aralığı çıktıda [round(F·r), round((F+n)·r)) karesidir (r = kameranın hızı / ana kameranın hızı; toplam kayma yok). Her çıktı karesinin anı, dosyasının eşlemesiyle kaynak karesine çevrilir; hiçbir dosyanın içinde olmayan kareler siyah. Kamera kendi kare hızında kalır (1-video'da 50); birleştirme motoru plan karesini zamanla seçer.
- Siyah parça kaynağın bir karesinden kurulur (döngüyle n kare, lutyuv ile siyah); kodlayıcının girdisi kaynaktan çizilen parçalarla aynı özellikte olur ve avcC her ffmpeg sürümünde tutar. Önceden lavfi siyahı kullanılıyordu; Mac'teki ffmpeg 9'da avcC tutmadı (1-video yan, 27.501. karede durdu, 5 Ara).
- fin: her kameranın kare sayısı kendi kesim listesiyle denetlenir.
- kontrol: kare kayması 384x216'da ölçülür; sorun yalnız kayma karelerin en az K-1'inde aynıysa (gerçek kayma tutarlıdır, durgun sahnede dağınık çıkar); beklenen karenin farkı en iyiden, kaynağın ardışık kare farkının yarısından az fazlaysa kayma 0 sayılır (durgun sahnedeki yanlış alarm, 1-video 21658. kare). Başka kare hızlı kameranın hareket izi kesim zamanında 5 ms'lik ızgarada karşılaştırılır (25 ms üstü sorun); kameranın siyah kaldığı pencere atlanır.
- Ayar: ham.json'da kameranın `dosya` listesi (tam yol olabilir) ve `etiket` (çıktının adı). Var olan bir çıktının adını verecek etiket kullanılmaz; kameranın eski işi (`ham_is/cizim_<ad>`) varsa önce kenara alınır, yoksa yama eski çıktının üstüne yazar.
- Deneme (5 Aralık, bulut): 29,97'lik ana kamera ve 50'lik iki dosyalı (biri +30 ppm saat farklı, arada 7 sn boşluk) yapay çekim. Eşleme artığı 0,1 ms; yan çıktının denenen on karesi dünyanın beklenen anında (±10 ms, kare yuvarlaması); siyahlar beklenen yerde; ses ve kare sayıları tam; kare denetimi temiz. Eski hali: motor/_yedek/2026-12-05-ikinci-kamera-oncesi/.

## Çıkış sesi (5 Aralık)

Videonun sesi ayrı bir kayıttan (ör. Rode) gelecekse ama kesim kameranın sesiyle kurulduysa: ham.json'da `"ses": {"kamera": "on", "kanal": 0, "cikis": "<kaydın yolu>"}`. Kesim, döküm, aralık ve eşleme kameranın sesiyle kalır (`eslem.json` değişmez, kesim yeniden hesaplanmaz); yalnız kesilmiş ses bu kayıttan kurulur.
- ses: kaydın 16 kHz (eşleme) ve 48 kHz (kesilmiş ses) kopyası `ham_is/cikis_ses_*`. Kayıt tam ölçeğe vurmuşsa (tepe −0,1 dB ve üstü) 48 kHz kopyaya önce kendi hızında adeclip, sonra 6 dB pay (`cikis_ses.json`: tepe, kırpılma, süzgeç).
- es: kayıt parça parça eşlenir (10 sn'de bir 20 sn'lik pencere, GCC-PHAT; 15 ms'den büyük kalıcı sıçramada yeni parça, sınır aradaki en uzun sessizliğin ortasında) → `ham_is/eslem_cikis.json`. Kayıt cihazları örnek atlayabiliyor (1-video'nun Rode kaydında sessiz bir arada 85–90 ms).
- fin: her aralık başının düştüğü parçanın eşlemesiyle; aralık parçanın dışına taşarsa ya da kayıt kapsamıyorsa iletide sayılır (eksik örnek sessiz). Kameraların çıktısındaki ses eski kalır; birleştirme kesilmiş sesi kullanır.
- Deneme (5 Aralık, bulut): 44,1 kHz, +20 ppm ve 70. saniyedeki sessiz arada 85 ms atlayan yapay kayıt: iki parça bulundu (19 ve 21 ppm, artık 0,1 ms); kesilmiş seste beş aralığın beşi beklenen sese 0,15–0,21 ms içinde oturdu.
