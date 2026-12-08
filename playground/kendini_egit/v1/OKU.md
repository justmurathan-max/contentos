# Playground: renkli ve kalın dil, Kendini Eğit kesiti (5 Aralık 2026)

Murathan: "başka bir kesit alıp çizsene, Kendini Eğit videosundan olsun." Renkli dilin sade halleri (A–D) ikinci bir sahnede.
Playground'dur; Kendini Eğit'in kaydına ve haritasına dokunmaz.

## Kesit
- Kendini Eğit V2 444,85–461,80 sn (kısaltılmış planda 418,9–435,7; plandaki 28. öğe, haritada e28 "Google gibi kullanmak").
- Söz: "Çoğu insan yapay zekayı Google gibi kullanıyor. Soruyor, cevap alıyor, kapatıyor. Asıl işe yarayan tam tersi. Yapay zeka pazarlamayı da biliyor, finansı da. Ama seni bilmiyor. Hedefini bilmiyor. Nerede takıldığını bilmiyor."
- Akış: SEN ve YAPAY ZEKÂ; SORU yayı ve CEVAP yayı, "kapatıyor"da kapanır; "tam tersi"nde ok ters döner (SORUYU O SORAR); yapay zekânın yanında PAZARLAMA ve FİNANS yanar; "seni bilmiyor"da SEN kararır, HEDEFİN ve TAKILDIĞIN YER karanlıkta, soru işaretiyle.
- Zamanlar V2'nin kelime dökümünden (`ContentOS/videolar/kendini-egit/kurgu/v2_dokum_tam.json`).

## Dört hal
A tek renk (mor) + gümüş ikon · B iki renk (sen pembe, yapay zekâ mor) + gümüş ikon · C beyaz neon + renkli ikon · D tek renk (mor) + renkli ikon.
Gümüş ikonlar kütüphanenin fırınından (`firin.py --stil gumus`, Noto 3D), renkliler Fluent 3D; SEN her halde gümüş (Fluent'in kişi ikonu koyu zeminde görünmüyor).

## Dosyalar
- `ke_google_dortlu.mp4`: dördü 2x2, aynı anda, V2'nin sesiyle. `ke_google_kare.jpg`: aynı an.
- `ke_google_A_1080.mp4` … `ke_google_D_1080.mp4`: tek tek.
- `ke_google.html#A` (B, C, D): sahne. `python3 kare_ciz.py "ke_google.html#A" A 0 424`, sonra `python3 dortlu_yap.py`.
- Sayfa `neon/`, `fontlar/`, `ikon/gumus`, `ikon/renkli` ve `bg/` (duman zemini, ileri-geri 440 kare) bekler.
