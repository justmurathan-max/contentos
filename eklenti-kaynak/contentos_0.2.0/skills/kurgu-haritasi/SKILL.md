---
name: kurgu-haritasi
description: "Kesilmiş videonun kurgu haritasını çıkarır: yapı, siyah ekranlar, alt metinler, yan metinler, haberler, tam ekran animasyonlar, ekran kaydı yerleri ve malzeme listesi; hepsi script üstünde işaretli ve onaylı. Kullanıcı \"kurgu haritası\", \"yapıyı çıkar\", \"nereye ne koyalım\", \"kurguyu planla\", \"malzeme listesi çıkar\" dediğinde ve ham kesimden sonraki adımda açılır."
---

# Kurgu haritası

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın. Harita onaylanmadan hiçbir şey çizilmez (kilit 1).

## Girdi

Kesilmiş video, kelime zamanları, script. Önce Marka Beyni'nin 6, 7, 8 ve 15. bölümlerini okursun.

## Sıra (aşama aşama, her aşama ayrı onay)

1. **Yapı.** Videonun geri dönen haritası: açılışta kurulur, bölüm başlarında döner. Genel şablon yok; «Acilis Haritasi Soru Seti» belgesindeki soru setiyle bu scriptten çıkarılır. Harita yalnız kendi maddesi söylenirken döner. Üç seçenek duran kareyle gösterilir.
2. **Siyah ekranlar.** Videonun en önemli birkaç cümlesi; yeri ve ekrana yazılacak hali.
3. **Alt metinler.** Önemli cümle sonları; iki dengeli satır, büyük harf. İlk 5 dakikadan sonra yoğunluğun yerini bunlar tutar.
4. **Yan metinler.** Sayılan maddeler liste halinde; okunması gereken önemli bir cümle varsa cümle halinde, seyrek.
5. **Haberler ve kanıt.** İddiayı kanıtlayan Türkçe haber, kendi kanal ve ürün ekranları. Haber için aday bağlantıları bulur, vurgulanacak ifadeyi ve söylendiği anı yazarsın.
6. **Tam ekran animasyonlar.** Konuşmayla anlatılamayan ilişki, süreç, kıyas. Her biri için tek cümle: ne gösterecek, hangi cümleler boyunca.
7. **Ekran kaydı ve malzeme.** Berk'in ekrana baktığı her aralık tam ekran bir öğeyle kapanmak zorunda: aralıkları bakış ölçümüyle bulursun. Gereken her kayıt ve görüntüye kod verirsin (SR ekran kaydı, SS ekran görüntüsü, STOK B-roll).
8. **Anlık zoom adayları.** İddia, ilke, karşıtlık, kişisel itiraf; yan metin ve alt metinle çakışmayan, tam ekrandan en az 1 sn sonra.
9. **Bölümler.** Müziğin değişeceği bölüm başları.

## Ölçü

- İlk yaklaşık 5 dakika yoğun, sonrası sakin; Berk ekrandan uzun süre uzaklaşmaz.
- Ajan videosu (29 dk) ölçüdür: harita 7 yer, siyah ekran 7, yan metin 4 liste, haber 6, alt metin 10, tam ekran animasyon 15, anlık zoom 13. Yeni videoda süreyle oranlar, fazlasını önermezsin.
- Aynı cümleye iki öğe binmez. Alt metin ve siyah ekran aynı cümleyi paylaşmaz.
- İnsan ve ajan ikiliği yoksa videonun tek vurgu rengini burada önerir, onaylatırsın.

## Çıktı

1. **Harita sayfası:** scriptin kendisi, üstünde renkle işaretli öğeler (tip başına bir renk), her işaretin yanında tip, zaman ve ekrana gelecek metin; üstte sayım. Kullanıcı sayfada okur, notunu satır göstererek verir.
2. **Malzeme listesi:** kod, videodaki zaman, süre, ne gösterilecek, anlatımda geçen cümle. Ekran kayıtları Eren'e gider; liste ona gönderilecek halde yazılır.
3. **Plan:** hattın okuyacağı plan dosyasına girecek öğe listesi (id, tip, başlangıç ve bitiş kelimesi). Zaman kelimeye bağlanır, saniyeye değil.

## Onay ve kayıt

Her aşamanın onayını alır, sonraki aşamaya geçersin; hepsi bitince haritanın bütününü bir kez daha onaylatırsın. Onay tarihini `onaylar.harita`ya, malzemeyi `acik_malzeme`ye yazarsın; `asama: 3`.

Malzemesi gelmeyen yer çizimi bekletmez: yer tutucu kartla geçilir.

## Dış editör için

Video dış editöre gidecekse harita yerine `video-kurgu-briefi` becerisiyle cümle cümle brief hazırlarsın.
