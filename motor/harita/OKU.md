# Harita motoru

Haritanın yaratıcı kısmı Claude'da: hangi cümlede hangi öğe olacağı, ekrandaki metin ve sahnenin tarifi; sahne (sunum) videosunda hangi cümlede hangi açı ve hangi slayt. Motor geri kalanını yapar: kelime zamanları, öğelerin saniyesi ve karesi, tam ekran sayımı, çakışma denetimi, panonun haritası ve sonraki motorların okuyacağı plan.

Doğrulama (26 Kasım): Kendini Eğit'in onaylı haritası (harita_ilk5_v3) taslağa çevrilip yeniden kuruldu; 22 öğenin 20'si aynı saniye ve karede, tam ekran sayımı aynı (%42,1; malzeme gelirse %46,1). Kalan ikisi o gün elle verilmiş ayar. Siyah ekran kartlarının ve alt metinlerin kare ve zamanları Kendini Eğit'in iş dosyalarıyla aynı. 27 Kasım (açı ve slayt izi eklendi): aynı taslaktan harita, plan ve iş dosyaları öncekiyle aynı (yalnız tarih).

## Komutlar (ContentOS/motor/harita klasöründe)
- `python3 harita.py kelimeler <video>`: kesilmiş sesin dökümünden ses enerjisine oturan kelimeler (kurgu/harita_kelimeler.json) ve cümle listesi (kurgu/harita_girdi.txt: `[k0–k1] dakika:saniye cümle`). Akışta kendiliğinden çalışır. Kuyruk kuralı (27 Kasım): döküm, duraksamadan sonraki kelimeyi önceki kelimenin sönen kuyruğunda başlatabiliyor (sahne sesinde 0,2–0,9 sn erken; 7 beceride 2019 kelimenin 267'si). Kelimenin başından sonraki 0,30 sn içinde en az 0,15 sn'lik sessizlik başlıyorsa kelime o sessizlikten sonraki ilk sesle başlar. Kelime sonları değişmez. Var olan videonun kelime dosyası komut yeniden çalıştırılmadıkça aynı kalır.
- `python3 harita.py kur <video>`: Claude'un taslağından (kurgu/harita_taslak.json) kurgu/harita.json (panonun haritası, Kendini Eğit biçimi) ve kurgu/harita_ozet.txt (öğe listesi, sayım, açılar, slaytlar, uyarılar). Öğeler, açılar ya da slaytlar değişince eski sürüm harita_vN.json olarak kalır.
- `python3 harita.py plan <video>`: onaylı haritadan kurgu/plan.json (Berk parçaları ve tam ekran öğeler sırayla, zoom, ek yerleri; malzeme bekleyen koşullu öğeler ayrı; sahne videosunda açılar ve slayt izi) ve sahne işleri: is_siyah.json, is_alt.json, is_yan.json, is_haber.json, is_sahne.json. Akışta onaydan sonra kendiliğinden çalışır.

## Taslak
```json
{"tasarim_yonu": "…", "bolumler": [{"ad": "Giriş", "k0": 0}],
 "ogeler": [{"tip": "siyah", "k0": 192, "k1": 208, "ekran": ["birinci kart", "ikinci kart"], "capa": [192, 200]},
            {"tip": "animasyon", "k0": 25, "k1": 37, "ne": "sahnenin tarifi", "ekran": ["%99"], "capa": [{"k": 26, "ne": "%99"}]},
            {"tip": "broll", "k0": 77, "k1": 83, "kosul": "Malzeme gelirse"}]}
```
- k0, k1: harita_girdi.txt'teki kelime sırası. tip: animasyon, siyah, alinti, haber, harita, bolum (tam ekran); yan (kendi parçası); alt, zoom (Berk'in üstünde); broll, arsiv, ekran (malzeme gelince tam ekran).
- capa: siyah ekranda her kartın başladığı kelime, animasyonda anların kelimesi. kosul dolu öğe, malzeme yolu verilene kadar (malzeme) plana girmez.
- Elle zaman gerekirse öğeye t0, t1 (saniye) yazılır; yoksa t0 ilk kelimenin oturmuş başı, t1 son kelimenin oturmuş sonu (siyah, alıntı ve alt metinde 0,5 sn, haberde 0,4 sn okuma payı); ardından 1 sn içinde tam ekran öğe geliyorsa ona bitişir.

## Sahne videosu: açılar ve slaytlar (27 Kasım)
Taslağa üç anahtar daha girer:
```json
{"kamera": "on",
 "acilar": [{"k": 0, "aci": "on"}, {"k": 4, "aci": "yan"}, {"k": 10, "aci": "slayt"}, {"k": 14, "aci": "split", "kam": "yan"}],
 "slaytlar": [{"k": 0, "no": 1, "dosya": "s001.jpg"}, {"k": 10, "no": 2, "dosya": "s002.jpg", "tur": "A2"}, {"k": 22, "no": 4, "dosya": "s004.jpg", "tur": "B2"}]}
```
- `acilar`: k. kelimenin başında açı değişir ve bir sonraki girişe kadar sürer. `aci`: kamera adı (ham.json'daki ad; Berk tam ekran), `split` (Berk solda sütunda, slayt sağda; `kam` sütunun kamerası, `z` yakınlık), `slayt` (slayt tam ekran). `kamera`: açı yazılmayan yerin kamerası.
- `slaytlar`: slayt izi. k. kelimede o slayt girer; görünsün görünmesin sürer. `tur`: A2 yeni slayt (kesme + oturma), B2 aynı slaydın sonraki adımı (yumuşak beliriş), B3 ekleme, A3 çapraz geçiş; boşsa kesme. Dosyalar kurgu/slaytlar klasöründe.
- Değişim karesi: kelimenin oturmuş başından en çok 0,10 sn önce (kelimeden önceki boşluğun yarısını geçmez). Yakında kesim birleşimi varsa (14 kare öncesine, 8 kare sonrasına kadar) değişim o kesimin karesine oturur: açı da slayt da kesimle girer. Aynı kelimeye yazılan açı ve slayt aynı karede değişir. `k` yerine `t` (saniye) ya da `f` (kare) verilebilir.
- Slaytın göründüğü açıya (split, slayt) girilirken yarım saniye içinde giren slayt o karede ve kesmeyle girer (A2): az önce görünmeyen slayttan yumuşak geçiş çizilmez. Tam ekran slayta geçiş güçlü dursun diye slaydın girişi açının kelimesine yazılır.
- Split içinde yalnız sütunun kamerası değişiyorsa (art arda iki `split` girişi, `kam` farklı) slayt yerinde durur: o karedeki slayt adımı kesmeye çevrilmez, geçiş türü taslaktaki gibi kalır (27 Kasım, split'te iki kamera denemesi). Kamera değişimi kesim birleşimine yazılırsa sütundaki sıçrama gizlenir.
- Uyarılar: 1 saniyeden kısa açı, art arda aynı açı, baştan başlamayan açı izi, split ya da slayt var ama slayt izi boş.
- Plana girenler: sıradaki Berk parçasının kamerası (`kam`), `split` ve `slayt` parçaları, `slaytlar` (kareyle), `kamera`, `izle`. Tek kameralı videonun haritası ve planı değişmez (bu anahtarlar yazılmaz).

## Yan kadraj öğesi (27 Kasım, kurgu örnekleri)
Sahne videosunda yan metin, Berk'in o kameradaki görüntüsünün üstüne gelir (ayrı klip değil):
```json
{"tip": "yank", "id": "yl1", "k0": 64, "k1": 87, "f0": 1010, "f1": 1377, "kam": "on", "bicim": "liste",
 "ayar": {"giris": 0, "cikis": 0, "z": 2.2, "sol": 0.80, "sol_duz": [0.38, 0.62]},
 "ekran": ["SÜREKLİ", "CLAUDE'U KURCALIYOR", "DAHA İYİ PROMPTLAR", "DAHA İYİ SKİLLER", "YENİ ÖZELLİKLER"], "capa": [66, 70, 74, 79, 83]}
```
- `kam`: hangi kameranın görüntüsü. `bicim`: `liste` (Ajan dili: üst yazı, başlık, maddeler; `capa`: başlığın, her maddenin ve «hepsi eşit» anının kelimesi) ya da `cumle` (kitin paragraf hali; `ekran` tek metin, kalın yerler `*…*`). `ayar`: birleştirme motorunun yan kadraj ayarları (birlestirme/OKU.md); yalnız yazılanlar plana girer.
- `f0`, `f1` (kare) verilebilir: liste tam ekran slayttan sonra geliyorsa slaydın bittiği kare, cümlede kitin yakınlaşmayı başlattığı kare (ilk kelimeden 0,68 sn önce). Verilmezse k0 ve k1'in oturmuş zamanları.
- Yan kadrajın kelimelerine açı yazılmaz; öğe bitince açı izi kaldığı yerden sürer (bir sonraki açı girişi öğenin bittiği kelimeye yazılır).
- Plana girenler: sırada `yank` parçası (kamera ve ayarlarla) ve `ust`te aynı kimlikle katman (x 0, y 0). is_yan.json'a biçimi, kareleri ve kamerasıyla yazılır. Katmanı çizen iş şimdilik videoya özel (7 beceri: kurgu/kod/mac/edit_ornekleri_2026-11-27).

Sürüm 1.3, 27 Kasım 2026.
