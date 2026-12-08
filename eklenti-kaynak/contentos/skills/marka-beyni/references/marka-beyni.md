# Marka Beyni

Kanalın kurgu ve motion kuralları, tek gerçek. ContentOS'un çekirdek dosyası. Sürüm 1.20, 23 Kasım 2026.

## 0. Bu dosya nasıl okunur, nasıl yazılır
- ContentOS'un bütün modülleri kuralı buradan okur. Başka bir belgeyle çelişirse bu dosya geçerlidir.
- Her satır bugünün kuralıdır, tek değer. Kural değişince yerinde güncellenir; eski hali «ContentOS - Marka Gunlugu» belgesine tek satır düşer.
- Kesin ölçüler (px, kare, eğri katsayısı) burada tekrarlanmaz; kitte ve tarif belgesinde durur. Burada kural ve nereye bakılacağı yazar (bölüm 17).
- İşaretler: **[K]** Murathan'ın kararı, yalnız o değiştirir. **[Ö]** editörün videolarından ölçüm. **[V]** varsayılan; Claude'un seçimi, itiraz gelirse değişir. Parantezdeki tarih kararın günü.
- Kapsam uzun form. Shorts bölüm 13'te ve her tarzın kendi profilinde; uzun form kuralı shorts'a kendiliğinden uygulanmaz.
- Hedef boy 20 KB altı. Büyüyorsa bir ölçü ya da video notu yanlış yere yazılıyordur.

## 1. Kanal ve his
- Kanal Berk Sezgin: girişimcilik ve yapay zekâ. Uzun form konuşan kafa (10–30 dk) ve ondan kesilen shorts (Instagram, TikTok, Reels).
- Dil: karanlık, sıcak bir stüdyoda konuşan girişimci; fikirler gerçek kanıtla ve tek bir dünyanın içinde gezen kamerayla görünür olur. [Ö]
- His: otorite, premium, sade. "AI slop" görüntüsü ve yapay zekâ hissi en aza. [K]
- Her videonun tasarımı o videoya özgüdür: her şey videonun kendi senaryosundan baştan tasarlanır; belli başlı şeyler dışında önceki videonun sahnesi, nesnesi ya da kalıbı taşınmaz. Motorun işi şablon çoğaltmak değil, her videoya özgün tasarım çıkarmak. [K, 20 Kas]
- Sabit sayılan belli başlı şeyler: renk paleti ve neon ışık (bölüm 3), yazı (4), hareket eğrisi (5), kamera (6), ses ve müzik dili (11–12) ve hazır biçimler (siyah ekran, alıntı kartı, alt metin, yan metin, haber kartı). Renk dışındaki maddeler Claude'un okuması; Murathan düzeltirse değişir. [V, 20 Kas]
- Tarz kanalın önceki videolarındaki editörün dilidir; o tarz bozulmadan Claude üretir. [K, Eki]
- Kural kaynağı beğenilen 14 video ve 5 İş Modeli. Kapsam dışı videolardan (Geride Kalmadın, Steve Jobs, YZ Servisleri 2.0, Claude videoları ve diğerleri) yalnız Canva'da seçilen 14 an (E1–E14) kullanılır. [K, 24 Eki]

## 2. Biçim
- Uzun form yatay 16:9. Kaynak 4K, 25 fps. Çıktının kare hızı kaynağınkidir; 60'a çevrilmez. [V]
- Editörün ölçümleri 30 fps içindir; süreler saniye olarak taşınır. 30 fps etiketli kit klibi 25'e yeniden zamanlanır (yoksa %83 hızda oynar). [V, 26 Eki]
- Kurgu sürümleri onaya kadar 1080p; onaylanan son sürüm 4K. [K, 20 Kas]
- Uzun formda altyazı yok. [K, Eki]
- Kurguya renk ayarı yapılmış kaynak girer; birleştirici ikinci kez renk uygulamaz. [V, 26 Eki]
- Ses: konuşma −15 LUFS, toplam −14 LUFS, gerçek tepe −1 dBTP'yi geçmez. [V]

## 3. Renk ve ışık
- Zemin kömür (#0E0E0E–#131313), hiçbir zaman düz değil: üst ışık, vinyet, doku. [Ö]
- Yazı beyaz; ikincil griler #F4F4F4, #E0E0E0, #BCBCBC. [Ö]
- Renk süs değil anlamdır. Altın (#FBD24F): adım, değer, sonuç, öneri. Kırmızı ve pembe-kırmızı (#F6213D): problem, eleme, uyarı. Problem sahnesinde zemin kızıla döner. [Ö]
- İnsan ve "sen" = Ateş (sarı çekirdek, turuncu hale). Ajan ve yapay zekâ = Sedef (beyaz, soluk gökkuşağı yanardönerliği). Neon mavi, nane, turkuaz kullanılmaz. [K, 26 Eki]
- Tam ekran sahnelerde palet Ajan videosundaki neon renklerdir: kömür zemin, beyaz neon, Ateş, Sedef, altın, kırmızı. Tasarım bu renklere göre ayarlanır. [K, 20 Kas; Kendini Eğit]
- Bu her videoda geçerli sayılır: özgün olan nesne ve sahnedir; ayrı palet ya da malzeme rengi kurulmaz. [V, 20 Kas]
- Neon ışığın ölçüsü Ajan'ın `graf/neon/neon.js` dosyasında; zemin siyah ekran kitinin zemini. Sönük gri: dayatılan ya da sırası gelmemiş olan. [V, 20 Kas]
- İnsan ve ajan ikiliği olmayan videoda tek bir vurgu rengi seçilir, kurgu haritasında onaylanır. [V]
- Işık malzemedir: cam kenarı, eşikli parlama (yalnız beyaz ve vurgulu öğe parlar), 135° uzun gölge. Düz vektör şekil yok. [Ö]
- Mavi ya da turkuaz ortam parıltısı yok. [K, 26 Eki]
- Grafiklerde yeşil nokta, yeşil tik gibi durum süsleri yok. [K, Eki]
- Elenen görünümler: beyaz zemin + lime, saf siyah + ince çizgi + altın. [K, Eki]
- Logolar gerçek ikon ve kendi renginde; rengi değiştirilmez. [K, 28 Eki]
- B-roll paleti founder.consulting'ten [K]: siyah #0B0B0C, sıcak beyaz #F6F5F2, tek altın #E9BF64. Varsayılan işlem siyah-beyaz, altın yalnız ana nesnede. [V]

## 4. Yazı
| Nerede | Yazı | |
|---|---|---|
| Siyah ekran, alıntı kartı | Geniş, ağır, büyük harf. Kitte Anybody (genişlik 150, kalınlık 900; İ noktası kitte düzeltilmiş). Editörde Benzin. | [Ö] |
| Alt metin | Archivo, genişlik 125, kalınlık 850, büyük harf | [K, 27 Eki] |
| Tam ekran animasyon | Sayı, büyük kelime, sahne başlığı: Archivo Expanded (alt metnin ayarı). Etiket, ad, adım: Bebas Neue. Küçük harfli cümle: Inter. Düz renk, gradyan yok; sağ alta uzun gölge. | [K, 21 Kas] |
| Yan metin, liste | Kalın, beyaz, büyük harf (neon dil); numaralı halkalar | [K, 20 Kas] |
| Yan metin, cümle | Inter Light gri + Bold beyaz; kalın kelime parlar | [K, 20 Kas] |
| Etiket, hap, sayı | Dar büyük harf: Bebas Neue, Bebas Neue Pro | [Ö] |

- Az kelime: etiket 2–4 kelime, hap tek satır, cümle kartı 2–4 satır. [Ö]
- Türkçe: Anybody geniş ayarda İ noktasını kaydırır (kit dışında `locl` kapalı). Bebas Neue, JetBrains Mono ve Instrument Serif'te ₺ yok. [V]

## 5. Hareket
Kesin değerler «Hareket Dili» ve `hareket.json`; yeni sahnede "beğenilen 11" özeti esas.
- Her şey konuşmaya oturur: öğe kelimesi söylendiği anda gelir, liste satırı söylendiğinde dolar. [Ö]
- Konum ve ölçek imza eğrisiyle: cubic-bezier(0.45, 0, 0.1, 1). Varsayılan ease-in-out yok. [Ö]
- Giriş ölçekle belirme (X9R, BWP) ya da bulanıktan nete; yazı harf harf. Beklerken hafif süzülme (N10). Hareket bulanıklığı yok. [Ö]
- Öğeler 0,5–1 sn arayla gelir; aynı anda yarışan iki hareket yok. Sırası gelen öğe büyür ya da parlar, diğerleri söner. [Ö]
- Kamera öğeden öğeye yumuşak akar: duraklar arası sert kayış yok, saçılma ve geri çekilme dur-kalksız. [K, 28 Eki ve 5 Kas]
- Geçiş için cümle arasına sessizlik eklenmez; tempo konuşmanın ritminde kalır. [K, 8 Kas]
- Tam ekran sahnede büyük hareket (küçülme, öne çıkma) 1,5–1,7 sn; 1,4 hızlı, 1,9 yavaş. [V, 21 Kas]
- Çıkış çoğunlukla sert kesme. [Ö]

## 6. Kamera ve konuşan kafa
Ölçüler «Editörün Kamera Dili», itme modu.
- Berk konuşurken her plan geniş başlar ve çok yavaş yakınlaşır (saniyede yaklaşık %0,4, tavan %12). Geniş ile yakın arasında sert kadraj değişimi yok. [K, 29 Eki]
- Anlık zoom yalnız önemli cümlede: ilk kelimede girer, cümle bitince çıkar. Ölçü: 29 dakikada 13 yer. Yan metin ve alt metinle çakışmaz. [K, 29 Eki]
- Tam ekrandan ve yan metinden sonra Berk'e dönüşte ilk plan geniş. [K, Eki]
- Berk ekrana bakarken hiç görünmez; yalnız kameraya bakarken görünür. Ekrana baktığı aralıklar tam ekran öğeyle kapatılır. [K]
- Yüz hiçbir öğeyle çakışmaz [Ö]; yüz kadrajın üstten yaklaşık %34'ünde. [V]
- Tam ekran öğe ardından gelen kesime kadar uzar; araya birkaç karelik Berk sızmaz. Öğenin başı ya da sonu, ya da kadrajın sert değişimi bir kesime 12 kareden yakınsa kesime hizalanır. [V, 28–29 Eki]
- Yan öğe için sol taraf temiz; sağda mikrofon kolu var. [V]

## 7. Yapı ve yoğunluk
- İlk yaklaşık 5 dakika yoğun edit, sonrası sakin. Motion yalnız gerekli yerde; odak Berk'in anlatımı, Berk ekrandan uzun süre uzaklaşmaz. [K, Eki]
- Azalan yoğunluğun yerini önemli cümle sonlarındaki alt metin alır. Siyah ekran yalnız önemli yerlerde. [K]
- Her videonun geri dönen bir haritası var. Genel şablon yok: her videoda script üzerinden soru setiyle çıkarılır. [K]
- Harita script üstünde tür tür kurulur, her tür ayrı onaylanır: yapı (harita ve bölüm kartlarının yerleri), haberler, siyah ekran yerleri ve cümleleri, yan metin, alt metin, animasyon, ekran kaydı ve B-roll. Anlık zoom ayrı onaya gelmez; yerini Claude seçer, revizyonla gelişir. [K, 21 Kas]
- Yoğunluk ölçüsü (Ajan, 29 dk): harita kartı 7 yer, siyah ekran 7, yan metin 4 liste, haber 6, alt metin 10, tam ekran animasyon 15. [K, 25–26 Eki]
- Berk'in yanında küçük öğeler (rozet, hap, kart) ve ikonlu kelime grupları kullanılmaz. [K, 26 Eki, şimdilik]
- Kesim önerisi panonun Kesim ekranında, script üstünde verilir: kesilecek yer üstü çizili kırmızı ve numaralı, yanında kazanılan saniye ve zaman kodu. Her kesim tek tıkla kalır ya da gider, toplam süre o anda değişir. Neyin kesileceğini Murathan seçer. [K, 22 Kas]
- Ham kesimde sözcük sonuna 80 ms, sonraki sözcükten önce 120 ms pay; kesim kare sınırında ve sesin duraklamasında, birleşimde 20 ms yumuşak geçiş. [V]

## 8. Sahne tipleri
| Tip | Ne zaman | Kural | Nerede |
|---|---|---|---|
| Siyah ekran cümlesi | Videonun en önemli birkaç cümlesi | Yazı sabit harf hızıyla ağırdan akar, kelimeleri beklemez [K, 27 Eki]. Son harf konuşma bitmeden 0,3 sn önce tamam; cümle bitince 0,5 sn sürer. [V] | skill `siyah-ekran-alinti-karti` |
| Alıntı kartı | Ünlü kişi ve sözü; daha çok kullanılacak [K]. Kişi görseli de bu kartla yapılır; söz yoksa kişiyle ilgili yazı kartın altına, alıntı yazısının diliyle gelir [K, 21 Kas] | Siyah-beyaz portre; fotoğraf arşivden, künyesiyle | aynı skill |
| Alt metin | Önemli cümle sonu, dikkat çekilecek yer | İki satır büyük harf. Hepsi cümle bitmeden 0,5 sn önce ekranda, cümle bitince 0,5 sn kalır. Yazının bölgesi kararır. Beyaz parlama yok. Arkasından gelen öğe bekler. [K, 26–27 Eki] | «Alt Metin Tarifi» v3, `alt4.html` (skill yok) |
| Yan metin, liste | Sayılan maddeler (3T, 4A, 3 yol gibi) | Ajan'daki hali: panel yok, Berk sağa kayar, sol taraf düz kararır. Numaralı halkalar; madde kendi kelimesinde gelir, söylenen yanar. İçeride kadraj sıçraması yok. [K, 20 Kas] | Ajan'da `s_yan`, `s_yan2` |
| Yan metin, cümle | Bazı yerlerde, önemli bir cümle ya da kısa paragraf; seyrek [K, 20 Kas]. Kısa vurgu alt metne gider. [V] | Kitin paragraf hali: solda koyu dokulu panel, ince gri yazı, kalın kelime beyaz, harf harf giriş [K, 20 Kas]. Yazı cümle bitmeden 1–2 sn önce tamamlanır [K]. Arkasından B-roll gelmiyorsa yumuşak çıkış. | skill `yan-metin` |
| Haber kartı | İddiayı kanıtlayan haber | Türkçe kaynak [K, 28 Eki ve 5 Kas]. Gerçek sayfa, reklamsız; ifade söylendiği anda sarı fosfor. Reklam, ilgisiz kutu ve başka marka logosu maskelenir. | skill `haber-karti` |
| Tam ekran animasyon | Konuşmayla anlatılamayan ilişki, süreç, kıyas | Her videoda o videoya özgü nesne ve sahne, Ajan'daki neon renk ve ışıkla (bölüm 3 ve 9) [K, 20 Kas]. Kamera anlatılan şeride odaklanır, öbürü söner. | Videonun kendi sahne sayfaları; renk ve ışık `graf/neon/neon.js`ten |
| Harita ve bölüm kartı | Açılış ve bölüm başları | Harita yalnız kendi maddesi söylenirken döner; ara özette dönmez (Ajan'da AGENT kartı) [K, 25 Eki] | «Açılış Haritası Soru Seti» |
| Ekran kaydı | Berk'in ekranda gösterdiği iş | Malzeme Murathan'dan gelir [K, 21 Kas]. Anlatıma zaman eşlemiyle oturur. Okunan metne en az 50 px pay. Kişisel bilgi kadraja girmez. [V, 15 Kas] | `sr_ciz.py` |
| Yer tutucu | Malzemesi gelmeyen yer | Tam ekran kart: ne lazım ve videodaki zamanı. Sahte arayüz çizilmez. [V] | |

## 9. Animasyon dili, zemin, ikon
- Tam ekran sahnelerin, haritanın ve bölüm kartlarının tasarımı her videoda özgündür: videonun kendi nesnesinden ve benzetmesinden çıkar; renk ve ışık değişmez (bölüm 3). Hazır şablon, önceki videonun sahnesi ya da nesnesi taşınmaz. [K, 20 Kas]
- Videonun dünyası (ana nesne, benzetme, hareket) kurgu haritasıyla birlikte önerilir; aynı sahnelerde üç dört yön duran kareyle gösterilir, biri seçilir. [V, 21 Kas]
- Ajan'ın halkalı sahneleri (İNSAN · AJAN halkaları ve o videonun öbür sahneleri) Ajan videosunun nesneleridir; Murathan'ın İNSAN · AJAN tasarımından [K, 26 Eki]. Başka videoya taşınmaz [K, 20 Kas]; neon ışık, buzlu dolgu ve renkler ortaktır (bölüm 3).
- Yeni bir öğe tipi çizilmeden önce duran kare onaylanır; kare, editörün bir karesiyle ya da onaylı bir sahneyle yan yana gösterilir. Genel kart, karo ve rozet "AI slop" sayılır. [K, 25 Eki]
- Zemin kanalın kendi zeminlerinden, kütüphaneden seçilir (`doku/hareketli_zemin`). Dalgalı çizgiler (3) ve çapraz şerit (4) kullanılmaz. Koyu sıvı kıvrım (9) ve kızıl perde (10) duruyor, sonra kullanılacak [K, Eki]; sıvı Tarz 3'te halka içinde [K, 21 Kas].
- İkonlar hafif süzülür [K, 26 Eki]; kütüphaneden gelir ve görünür gövdesine göre ortalanır. Eksik asset çizilmez, istenir. [V]
- Tam ekran sahnede ikon çizgisi kalın; halka, dişli ve yol çizgisi ince. [K, 21 Kas; Kendini Eğit]

## 10. Kanıt ve B-roll
- Kanıt gerçektir: haber sayfası, kendi kanal ve ürün ekranları, ekran kaydı, arşiv. [Ö]
- Yapay zekâyla B-roll: birkaç saniyelik, stok video gibi gerçeğe yakın; karikatür değil. [K, Eki]
- AI B-roll çizgisi: gerçek kişi yok; Berk'in kişisel hikâyesinde yok; gerçek yer ya da olay gibi gösterilmez; marka, logo, okunur yazı, sahte arayüz yok; yüz yerine el, nesne, silüet. Ekranda 1,5–4 sn. Her klip kare şeridiyle denetlenir. [V]
- Gerçekçi AI B-roll YouTube'da "Yapay zeka" etiketi getirir; karar Murathan'da (bölüm 16).

## 11. Ses efektleri (uzun form)
Yerleştirici `ses_yerlestir.py`; editörün sözlüğü «Editörün Ses Dili».
- Ses ayrı durak, Video onayından sonra tek tur: bu sözlük uygulanır; seçim sayfası yalnız yeni öğe tipleri ve müzik için. [K, 21 Kas]
- Sade ve klas: ses yalnız ana anlarda (sahneye ilk gelen öğe, başlık, sahne sonu). Çizgi, veri atımı, kamera ve parlama sessiz. Hızlı dizide yalnız ilk ve son öğe. [K, 1–2 Kas]
- Sesler fütüristik ve teknolojik. Işıltı, ding, avize, kristal, cam, kâğıt, kalem, piyano yok. [K, 1 Kas]
- Seçilmiş sözlük (Ajan v15): Berk'ten tam ekrana girişte flanger; Berk'e dönüşte tık (Analog Click 9); haberde dijital tık, hafif hava, her fosforda ince lazer; yan metin girişinde kayma; öğe belirirken yumuşak tok (dört seslik aile, sırayla, seyrek); basamak ve seviyede yumuşak notalar; sonuçta sıcak ton; sorunda HUD hata; animasyon altında sunucu uğultusu yatağı. [K, 2 Kas]
- Alt metin, zoom ve kapanış sessiz. [K, 2 Kas] İki tam ekran arasındaki sert kesmede ses yok; kendi giriş sesi olan sahnede (haber, harita kartı, siyah ekran) geçiş sesi çalmaz. [V]
- Siyah ekran: seçilen beş kombinasyon sırayla; Berk'e dönüşte tık. [K, 31 Eki]
- Infographic Sound Effect 9 hiçbir yerde kullanılmaz; yerleştiricinin yasak listesinde. [K, 2 Kas]
- Düzey: efekt konuşmanın altında; hedefler K ağırlıklı 200 ms yükseklikle verilir (ana an yaklaşık −27). Konuşmaya 6 dB'den yakın efekt uyarı verir. [V]
- Onaylı karışımda olay eklenip çıkarılacaksa varyantlar numarayla sabitlenir. [V]
- Claude sesi duyamaz: seçim ölçümle yapılır, seçenekler panonun Ses ekranında dinletilir (listede ya da hızlı seçimde: seçilmemiş türler sırayla çalar, rakamla seçilir [K, 22 Kas]), son kulak kontrolü Murathan'da. [V]

## 12. Müzik
- Kaynak Epidemic Sound (bağlantı kurulu); açık kaynak da olabilir. [K]
- Müzik yalnız bölüm başlarında değişir (Ajan: 29 dakikada 9 parça). Geçiş 15 sn, çukursuz. [K, 1 Kas]
- Gövde konuşmanın 22 dB altında (−37 LUFS), açılış 18 dB altında (−33); Berk konuşmaya başlayınca gövde düzeyine iner. [Ö, onaylı 1–2 Kas]
- Müzik siyah ekranın altında kesilmez, kısılmaz. [K, 31 Eki]
- Karakter sakin, atmosferik, elektronik; piyanolu parça seçilmez. [V]
- Parça bölümden kısaysa Epidemic'in düzenleme özelliğiyle bölüm uzunluğunda sürümü alınır. [V]

## 13. Shorts
- Uzun formdan kesilir. Dikey 9:16; yatay kurgu yok. [K]
- Üç tarz var; her short tek tarz, tarzlar karışmaz. Tarzın bütün ayarı kendi `tarz_profili.json` dosyasında ve stil kitabında. Short, tarz tablosuna yazılmadan kurgu başlamaz. [K, 29 Eki]
  - Tarz 1, Reklam Dili (FounderOS reklamlarının stili): hazır.
  - Tarz 2, Split screen: önizleme onay bekliyor.
  - Tarz 3, hook'ta Berk, sonra akan motion: Short 11 onay bekliyor.
- Ölü alanlar boş kalır: üst y < 288, alt y > 1740, sol x < 90, sağ sütun (y > 800'de x > 900). [K]
- Berk'in arkasındaki oda koyu ve bulanık; yüz hafifçe beyazlatılır. [K]
- Sesler grafiğe bağlı, ışıltısız, düşük; ding yok. Tarz 3'te ses efekti ve müzik yok. [K]
- Halka ve hat çizgileri Ajan neonu (`neon.js`): ince çekirdek ve ışık; kamera yaklaşınca kalınlaşmaz. [K, 21 Kas; Short 11]
- Halka içi: kütüphanedeki koyu sıvı zemin (9), yavaşça akar; parlak radyal küre yok. [K, 21 Kas; Short 11]
- Panoda shortlar çıktıkları uzun videonun Shorts bölümünde durur, ayrı listelenmez; her short Kesit, Tarz, Pilot, Short durağından geçer. Tarzı Claude önerir (art arda aynı tarz yok); Murathan Tarz ekranında üç tarzın örneğini izleyip seçer ve onaylar. [K, 22 Kas]

## 14. Çalışma kuralları
- Akış: yeni video panodan açılır ve önce Ham durağından geçer (ham dosyaların yeri, ayrı mikrofon kaydı, script, renk ayarı) [K, 22 Kas]; sonra yedi durak: Kesim (kısaltma dahil, haritadan önce) → Harita → Kareler (tasarım yönü) → Önizleme (açılış dahil) → Video (1080p, revizyon) → Ses → Yayın (4K, künye). Shorts paralel şerit: Kesit → Tarz → Pilot → Short. Her durak Murathan'ın onayıyla kapanır. [K, 21–22 Kas]
- Pano (ContentOS) işin tek ekranı; üst barda İnceleme, Marka, Takvim ve Playground. Video seçilince ekran ikiye ayrılır, Long ve Shorts; ilk ekran bir bakışta anlaşılır, yalnız yazıdan oluşmaz. Murathan durakların ekranlarında izler, not bırakır, düzenler, seçer, onaylar, sorulara cevap yazar; sonra sohbete "devam" yazar. Claude önce panoyu okur, yenileri işler, son bakışını ve kısa özetini panoya yazar. Otomatik kontrol kurulmaz; yeni sürüm hazır olunca telefona bildirim gider. Ekranların ayrıntısı ve kararları panonun OKU dosyasında. [K, 22–23 Kas]
- Bir sohbet, bir iş: her sohbette bir durak, uzun durakta bir bölüm yapılır; iş ajanlara bölünmez, Claude kendisi yapar. İş bitince Claude devir notunu videonun kaydına ve panoya yazar; Murathan aynı projede yeni sohbet açıp "devam" yazar, yeni sohbet kayıttan ve panodan sürer. [K, 23 Kas]
- Revizyonda yalnız istenen yer değişir. Dar bir not tempoya, süreye ya da başka sahneye taşınmaz; değişmeyen yerler önceki sürümle kare kare aynı kalır. [K, 8 Kas]
- Revizyondan sonra her not panoda işaretlenir: yapıldıysa yeni sürüm ve zamanı, yapılmadıysa nedeni. [K, 22 Kas]
- Reddedilen sürümün önerileri kendiliğinden geri gelmez. [K, 24 Eki]
- Genel kural niteliğindeki her not aynı gün bu dosyaya yazılır, eski hali günlüğe düşer. [V]
- Teslimden önce bütün kareler taranır (birkaç karelik Berk sızması, ekrana bakan kare, kişisel bilgi), ses ölçülür, `stil_denetle.py` çalışır. Dosya yerinde değilse ya da denetim geçmediyse "bitti" denmez. [V]
- Her sürümle değişiklik derlemesi verilir: yalnız değişen yerler, kısa video. [V]
- Görsel ayar (nesne, ikon, kalınlık, hız) aynı sahnede yan yana duran kareyle seçtirilir; tek değerle tur atılmaz. [V, 21 Kas]
- Kod ve plan her sürümde Mac'e yedeklenir; bulut çalışma alanı kalıcı değil. [V]
- Marka referansı: Murathan bir videonun linkini ve saniyesini ya da ekran görüntüsünü panonun Marka bölümüne bırakır ya da sohbete yazar. Claude Chrome'da o anı açıp inceler, hareketi bizim dilimizle tarif eder; onay gelirse hareket Marka bölümüne ve bu dosyaya eklenir. [K, 22 Kas]
- Cevaplar Türkçe. [K]

## 15. Asla
1. Uzun formda altyazı.
2. Ekrana bakan Berk.
3. Anlık zoom dışında sert zoom; geniş ile yakın arası sert kadraj değişimi.
4. Işıltı, ding, avize, kristal, cam, kâğıt, kalem, piyano sesleri; Infographic Sound Effect 9.
5. Neon mavi, nane, turkuaz; renkli ortam parıltısı; lime.
6. Yeşil nokta ve yeşil tik süsleri; parlak radyal küre.
7. Dalgalı çizgi ve çapraz şerit zeminler.
8. Gradyanlı yazı; üstü çizili kelime; genel kart, karo, rozet.
9. Berk'in yanında küçük rozet, hap, kart ve ikonlu kelime grupları.
10. Sahte arayüz; gerçek kişi ya da gerçek olay gibi gösterilen AI görüntü.
11. Rengi değiştirilmiş logo.
12. İngilizce haber kartı.
13. Geçiş için cümle arasına eklenen sessizlik.
14. Toplantıda söylenen fiyat rakamı (videoda, shortta, hiçbir yerde).
15. Kadrajda kişisel bilgi.
16. Editör ses paketinin (SFX-2) dosyalarını paylaşmak ya da yedeğe koymak.
17. Bir videonun sahnesini, nesnesini ya da öğe dilini başka videoda yeniden kullanmak (sabit sayılan belli başlı şeyler dışında).
18. Tam ekran sahnede neon palet dışında renk ya da malzeme görünümü (yün kumaş, pirinç, boynuz gibi).

## 16. Açık sorular
Murathan'ın kararını bekleyenler:
1. 5 Kasım'da Murathan'a bırakılanlar: YouTube yapay zekâ etiketi (gerçekçi AI B-roll kullanılacak mı), Benzin font lisansı, editör ses paketinin lisans doğrulaması, Iheb'in kurgu dosyaları.
2. Shorts: Tarz 2 önizlemesi, Short 11 (Tarz 3) onayı ve altı kesitin tarzı (Claude'un önerileri panoda).
3. Muadil ses seçimi (panonun Ses ekranında; 22 türün 8'i seçili, «kapanma» için başka ses istendi).
4. İzleyici tutma verisinin yolu: Murathan'ın hesabına Berk'in kanalında YouTube Studio erişimi ya da Studio'dan dışa aktarılan grafik veya dosya (23 Kas; Chrome'da Berk'in kanalı yok).

## 17. Kaynak belgeler (ölçü ve tarif burada)
- Genel dil: «Marka Dili - Kurgu ve Animasyon Kitabi» (bileşen kataloğu, geçişler, ritim), «Marka Dili - 11 Video Notlari».
- Hareket: «Hareket Dili». Kamera: «Editorun Kamera Dili». Ses: «Editorun Ses Dili», «Ajan v12 Final SFX», «Ajan v13 Sade SFX», «Ajan v17 Muzik ve Tok», «Ajan SFX Muadilleri». Müzik: «Editorun Muzik Dili», «Ajan v11 Ses ve Muzik».
- Sahneler: «Siyah Ekran ve Alinti Karti Tarifi», «Alt Metin Tarifi», «Yan Metin B1 Animasyonu», «Haber Karti», «Ikon Tarifi», «Acilis Haritasi Soru Seti», «Bolum Karti Klonu - Pilot», «Tuzak Carki Klonu».
- B-roll: «AI B-roll Plani». Varlıklar ve araçlar: «Asset Kutuphanesi».
- Shorts: «Shorts Tarzlari - Genel», «Shorts Tarz 1 - Reklam Dili», «Shorts Referans Videolar - Altyazi Analizi», «Minimal Stil - Kare Analizi» (aday referans, karar değil).
- Hat: «Ajan Butun Video Kurgusu 26 Ekim» (güncel hat ve revizyonlar), «Ajan Tam Kurgu Hatti» (ilk hat).
