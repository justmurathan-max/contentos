---
name: durum
description: "Videoların nerede olduğunu tek ekranda gösterir: aşama, son sürüm, onaylar, eksik malzeme, bekleyen notlar, sıradaki adım. Kullanıcı \"durum\", \"durum ne\", \"neredeyiz\", \"ne eksik\", \"hangi sürümdeyiz\", \"sırada ne var\" dediğinde açılır."
---

# Durum

Bu oturumda açılmadıysa önce `contentos:ana-yonetici` becerisini açarsın.

Önce okursun: ContentOS klasöründeki bütün `videolar/*/durum.json` dosyaları, açık videonun `gunluk.md` dosyasının son bloğu ve panodaki `videolar` belgeleri (`akis`, `sende`; `contentos:pano`). Mac'e ulaşılamıyorsa bunu tek cümleyle söyler, bildiğini proje belgelerinden verirsin ve "kayıttan değil, belgeden" diye belirtirsin.

Sonra her açık video için tek blok, kısa:

1. **Video ve aşama:** ad, hat sırasındaki adım ("7/10, denetim ve teslim").
2. **Son sürüm:** sürüm, tarih, süre, çözünürlük.
3. **Onaylar:** harita, stil karesi, önizleme, son sürüm; hangisi bekliyor.
4. **Eksik malzeme:** kod, videodaki zamanı, kimde.
5. **Bekleyen notlar ve kararlar:** en fazla beş.
6. **Shorts:** kaçı bitti, kaçı onay bekliyor.
7. **Sıradaki adım:** tek cümle ve kimde olduğu (sende mi, Murathan'da mı); panoda onu bekleyen duraklar.

Sonda, varsa, Marka Beyni'nin 16. bölümünden kullanıcıda bekleyen kararların sayısı tek satır.

Rakamları kayıttan alırsın, tahmin etmezsin; kayıtta olmayan alana "kayıtta yok" yazarsın. Övgü ve yorum yok. Bu ekran karar vermez, gösterir; sıradaki iş seninse ekrandan sonra aynı mesajda başlamayı önerirsin. Durum bir iş değildir; devir notu gerektirmez.

Motor akışına giren videolarda (ham.json'u olanlar) adım ve kimde beklediği `motor/AKIS.md`'de ve `python3 motor/akis.py durum` çıktısındadır; birleştirmenin durumu (eksik sahne, hazır parça, son önizleme ve sürüm) `python3 motor/birlestirme/birlestir.py durum <id>` çıktısında. Ekrana bunları da katarsın.
