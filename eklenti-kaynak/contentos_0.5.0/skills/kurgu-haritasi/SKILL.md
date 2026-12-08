---
name: kurgu-haritasi
description: "Kesilmiş videonun kurgu haritasını çıkarır ve panonun Harita ekranına koyar: yapı, haberler, siyah ekranlar, yan metinler, alt metinler, tam ekran animasyonlar, ekran kaydı ve B-roll yerleri, malzeme listesi; hepsi script üstünde, tür tür onaylı. Kullanıcı \"kurgu haritası\", \"yapıyı çıkar\", \"nereye ne koyalım\", \"kurguyu planla\", \"malzeme listesi çıkar\" dediğinde ve kesimden sonraki durakta açılır."
---

# Kurgu haritası

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın. Harita onaylanmadan hiçbir şey çizilmez (kilit 1).

## Girdi

Kesilmiş video, kelime zamanları, script. Önce Marka Beyni'nin 6, 7, 8 ve 15. bölümlerini okursun.

## Motor

Haritanın yaratıcı kısmı sende; zamanı, kareyi, sayımı, denetimi ve planı harita motoru çıkarır: `motor/harita` (tarifi klasördeki OKU.md).

- Akış kesim onayından sonra `kurgu/harita_girdi.txt`'i kendisi çıkarır: kesilmiş videonun cümleleri, kelime sırası `[k0–k1]` ve zamanıyla. Haritayı bu dosyadan kurarsın.
- Haritayı `kurgu/harita_taslak.json` olarak yazarsın: her öğe için `tip`, `k0`, `k1`, `ekran`, `ne`; gerekirse `capa` (siyah ekranda her kartın başladığı kelime, animasyonda anların kelimesi), `kosul` (malzeme gelirse), `kaynak` (haber), elle zaman için `t0`, `t1`.
- `python3 motor/harita/harita.py kur <id>` saniyeleri, kareleri, tam ekran sayımını ve uyarıları çıkarır (`kurgu/harita.json`, `kurgu/harita_ozet.txt`). Uyarı (çakışma, boş metin) varsa önce düzeltirsin. Panonun Harita ekranına bu dosya gider; `pano` alanı kelimeleri ve tür adlarını hazır verir.
- Harita bitince `python3 motor/akis.py isaretle <id> harita`; Murathan onaylayınca `python3 motor/akis.py onay <id> harita`. Plan (`kurgu/plan.json`) ve sahne işleri (`is_siyah`, `is_alt`, `is_yan`, `is_haber`, `is_sahne`) akışta kendiliğinden çıkar. Harita değişirse onay kendiliğinden yeniden açılır.

## Sıra (tür tür, her tür ayrı onay; Marka Beyni 7)

1. **Yapı.** Videonun geri dönen haritası ve bölüm kartlarının yerleri; müziğin değişeceği bölüm başları. Genel şablon yok; «Acilis Haritasi Soru Seti» belgesindeki soru setiyle bu scriptten çıkarılır. Harita yalnız kendi maddesi söylenirken döner. Üç seçenek duran kareyle gösterilir.
2. **Haberler ve kanıt.** İddiayı kanıtlayan Türkçe haber, kendi kanal ve ürün ekranları. Aday bağlantıları bulur, vurgulanacak ifadeyi ve söylendiği anı yazarsın.
3. **Siyah ekranlar.** Videonun en önemli birkaç cümlesi; yeri ve ekrana yazılacak hali.
4. **Yan metinler.** Sayılan maddeler liste halinde; okunması gereken önemli bir cümle varsa cümle halinde, seyrek.
5. **Alt metinler.** Önemli cümle sonları; iki dengeli satır, büyük harf. İlk 5 dakikadan sonra yoğunluğun yerini bunlar tutar.
6. **Tam ekran animasyonlar.** Konuşmayla anlatılamayan ilişki, süreç, kıyas. Her biri için tek cümle: ne gösterecek, hangi cümleler boyunca.
7. **Ekran kaydı ve B-roll.** Berk'in ekrana baktığı her aralık tam ekran bir öğeyle kapanmak zorunda: aralıkları bakış ölçümüyle bulursun. Gereken her kayıt ve görüntüye kod verirsin (SR ekran kaydı, SS ekran görüntüsü, STOK B-roll). Malzeme Murathan'dan gelir.

Anlık zoom ayrı onaya gelmez: yerini sen seçersin (iddia, ilke, karşıtlık, kişisel itiraf; yan metin ve alt metinle çakışmayan, tam ekrandan en az 1 sn sonra), revizyonla gelişir.

Videonun dünyası (ana nesne, benzetme, hareket) haritayla birlikte önerilir; Kareler durağında aynı sahnelerde üç dört yön duran kareyle gösterilir (`contentos:sahne-kartlari`).

## Ölçü

- İlk yaklaşık 5 dakika yoğun, sonrası sakin; Berk ekrandan uzun süre uzaklaşmaz.
- Ajan videosu (29 dk) ölçüdür: harita 7 yer, siyah ekran 7, yan metin 4 liste, haber 6, alt metin 10, tam ekran animasyon 15, anlık zoom 13. Yeni videoda süreyle oranlar, fazlasını önermezsin.
- Aynı cümleye iki öğe binmez. Alt metin ve siyah ekran aynı cümleyi paylaşmaz.
- İnsan ve ajan ikiliği yoksa videonun tek vurgu rengini burada önerir, onaylatırsın.

## Çıktı

1. **Panonun Harita ekranı:** script bölüm bölüm, her öğe söylendiği kelimelerin üstünde, başında türü; türe göre süzülür. Öğe kartında ne olur, ekranda ne görünür, söylenen, o anın kaynağı ve varsa Kareler'deki karesi. Veri sayfaya gömülü `haritaMetin`dir (`{kelimeler: [{k, b, s}], bolumler, ogeler, sayim, yon}`): `veri_kur.py` harita dosyasından ve kelime zamanlarından kurar. Durak `duraklar.harita`: `{tip: 'harita', surum, surumId}`. Tür onayı `harita/<video>__<tür>`; öğeye bağlı not `notlar` (`durak: 'harita'`, `oge`), `contentos:revizyon`a gider.
2. **Malzeme listesi:** kod, videodaki zaman, süre, ne gösterilecek, anlatımda geçen cümle; Murathan'a gidecek halde yazılır. Panoda durağın `eksik` listesine de girer.
3. **Plan:** onaylı haritadan motor çıkarır (`kurgu/plan.json`). Zaman kelimeye bağlıdır, saniyeyi ve kareyi motor hesaplar.

## Onay ve kayıt

Her türün onayını panodan alır, sıradakine geçersin; hepsi bitince haritanın bütününü bir kez daha onaylatırsın. Onay tarihini `onaylar.harita`ya, malzemeyi `acik_malzeme`ye yazarsın; `asama: 3`. Harita uzun bir duraksa türler birkaç sohbete bölünür; her sohbetin sonunda devir notu (çekirdek, "Bir sohbet, bir iş").

Malzemesi gelmeyen yer çizimi bekletmez: yer tutucu kartla geçilir.

## Dış editör için

Video dış editöre gidecekse harita yerine `video-kurgu-briefi` becerisiyle cümle cümle brief hazırlarsın.
