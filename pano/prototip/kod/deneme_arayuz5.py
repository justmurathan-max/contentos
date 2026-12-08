"""Arayüz 5 denemesi (2 Ara): solda ağaç (videolar, aşamalar, shortlar), sağ üstte aşamanın başlığı ve işi, sağ altta sohbet.
Ağaçtan video ve aşama seçimi, aç kapa, başlıkta onay, Önizleme/Video/Short'ta küçülen oynatıcı ve Animasyonlar (sayı, tıklayınca o an),
sohbet (not yaz, sil, başka aşamanın notundan o aşamaya, Claude'un sorusuna cevap, son bakış), sohbeti büyüt, Yeni video, dar ekran.
Deneme verisi yalnız bu sayfada kalır (veritabanı yok).
Prototip klasöründe: python3 kod/aralik_sunucu.py . 8765, sonra python3 kod/deneme_arayuz5.py. Ekran görüntüleri /tmp/ekran/a5_*.png."""
import asyncio, json, os
from playwright.async_api import async_playwright

KROM = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**({'executable_path': KROM} if KROM else {}), args=['--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width': 1440, 'height': 900}); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        pg.on('console', lambda m: hata.append('konsol: ' + m.text) if m.type == 'error' and 'favicon' not in m.text and 'Failed to load resource' not in m.text else None)
        A5 = lambda: pg.evaluate('window.__pano.arayuz5()')
        DUR = lambda: pg.evaluate('window.__pano.durum()')
        async def tikla(sec, bek=700):
            await pg.click(sec); await pg.wait_for_timeout(bek)
        await pg.goto('http://localhost:8765/index.html#inceleme'); await pg.wait_for_timeout(1500)
        a = await A5()
        print('1 açılış', await DUR(), '| ağaç', a['agac'], '| düzen', a['duzen'], '| sıradaki', a['sira'])
        await pg.screenshot(path='/tmp/ekran/a5_1_acilis.png')
        # ağaçtan 1. video: ilk "sende" aşaması
        await tikla('#liste [data-agacv="1-video"]', 900)
        a = await A5()
        print('2 1. video', await DUR(), '| başlık', (await pg.inner_text('#asamaBas')).replace('\n', ' | ')[:160], '| onay', a['onay'], '| sohbet', a['sohbet'])
        print('  ağaç', a['agac'], a['durak'][:9])
        print('  sohbet', (await pg.inner_text('#notlar')).replace('\n', ' | ')[:300])
        await pg.screenshot(path='/tmp/ekran/a5_2_kesim.png')
        await tikla('#liste [data-asmvid="1-video"][data-asmgor="ham"]')
        print('3 Ham', await DUR(), '| başlık', (await pg.inner_text('#asamaBas')).replace('\n', ' | ')[:120])
        await pg.screenshot(path='/tmp/ekran/a5_3_ham.png')
        # aç kapa
        await tikla('#liste [data-agacv="1-video"]', 300)
        k1 = (await A5())['agac']
        await tikla('#liste [data-agacv="1-video"]', 300)
        print('4 aç kapa', k1, '->', (await A5())['agac'], await DUR())
        # Kendini Eğit Önizleme: oynatıcı ve animasyonlar
        await tikla('#liste [data-agacv="kendini-egit"]', 900)
        print('5 Kendini Eğit', await DUR())
        await tikla('#liste [data-asmvid="kendini-egit"][data-asmgor="onizleme"]', 1200)
        a = await A5()
        print('6 Önizleme', a['duzen'], '| animasyon', a['anim'], '| oynatıcı', a['oyn'], '| eksik başlığı', await pg.inner_text('#eksikBas'))
        await pg.screenshot(path='/tmp/ekran/a5_4_onizleme.png')
        await tikla('#anim5 [data-anim="3"]', 600)
        print('7 animasyon 3', await pg.evaluate("(() => { const b = document.querySelector('#anim5 [data-anim=\"3\"]'); return [b.getAttribute('aria-label'), b.classList.contains('aktif'), window.__pano.oyn().t]; })()"))
        # sohbet: not yaz, gönder, sil
        await pg.click('#notGenel'); await pg.fill('#notMetin', 'Deneme notu: saat klibi biraz uzun'); await pg.click('#gonder'); await pg.wait_for_timeout(400)
        print('8 not gönderildi', (await pg.inner_text('#notlar')).replace('\n', ' | ')[-160:])
        await pg.screenshot(path='/tmp/ekran/a5_5_not.png')
        await tikla('#notlar .sil', 400)
        print('9 silindi', (await pg.inner_text('#notlar')).replace('\n', ' | ')[-120:])
        # Claude'un sorusu ve cevap, son bakış (yalnız bu sayfada)
        await pg.evaluate('''(() => { const P = window.__pano; P.veri.notlar = P.veri.notlar.concat([
          {id: 'nd1', video: 'kendini-egit', durak: 'onizleme', surum: 'v1', metin: '0:44 saat klibi uzun', t: 44, zaman: '2026-12-01T10:00:00Z', durum: 'soru', cevap: 'Klibi 2 saniye mi kısaltayım, yoksa Berk mi kalsın?'},
          {id: 'nd2', video: 'kendini-egit', durak: 'kareler', surum: 'v1', metin: 'Yüzde 99 sahnesinde yazı büyük', genel: true, zaman: '2026-12-01T10:05:00Z', durum: 'yapildi', yeni: {surum: 'v2', t: 18.2}},
          {id: 'nd3', video: 'kendini-egit', durak: 'harita', surum: 'v3', metin: 'Haber kartı olmasın', genel: true, zaman: '2026-12-01T10:06:00Z'}]);
          P.yenile('notlar'); P.kontrol({son: '2026-12-01T12:00:00Z', ozet: 'Önizleme notlarına baktım; saat klibi için sorum var.'}); })()''')
        await pg.wait_for_timeout(400)
        print('10 sohbet', (await pg.inner_text('#notlar')).replace('\n', ' | ')[:520])
        await pg.fill('#notlar form.yanit input', 'Kısalt'); await pg.click('#notlar form.yanit button'); await pg.wait_for_timeout(400)
        print('11 cevap', await pg.evaluate("window.__pano.veri.notlar.find(n => n.id === 'nd1').yanit"), '|', (await pg.inner_text('#notlar')).replace('\n', ' | ')[:300])
        await pg.screenshot(path='/tmp/ekran/a5_6_sohbet.png')
        await tikla('#notlar [data-not="nd3"]', 900)
        print('12 başka aşamanın notu', await DUR())
        await pg.screenshot(path='/tmp/ekran/a5_7_harita.png')
        await tikla('#liste [data-asmvid="kendini-egit"][data-asmgor="kareler"]', 1000)
        await pg.screenshot(path='/tmp/ekran/a5_8_kareler.png')
        # sohbeti büyüt
        o1 = (await A5())['oyn']
        await tikla('#liste [data-asmvid="kendini-egit"][data-asmgor="onizleme"]', 900); o1 = (await A5())['oyn']
        await tikla('#sohBoy', 500); a = await A5()
        print('13 sohbet büyük', a['buyuk'], '| oynatıcı', o1, '->', a['oyn'])
        await pg.screenshot(path='/tmp/ekran/a5_9_buyuk.png')
        await tikla('#sohBoy', 400)
        # Ajan Video: 90 animasyon, kareler yükleniyor mu
        await tikla('#liste [data-agacv="ajan"]', 900)
        print('14 Ajan', await DUR())
        await tikla('#liste [data-asmvid="ajan"][data-asmgor="video"]', 1500)
        a = await A5()
        print('15 Video', a['duzen'], '| animasyon', a['anim'], '| oynatıcı', a['oyn'], '| onay', a['onay'])
        print('   ilk kareler yüklendi', await pg.evaluate("[...document.querySelectorAll('#anim5 img')].slice(0, 8).map(i => i.naturalWidth)"))
        await pg.screenshot(path='/tmp/ekran/a5_10_video.png')
        await tikla('#liste [data-asmvid="ajan"][data-asmgor="ses"]', 1000)
        await pg.screenshot(path='/tmp/ekran/a5_11_ses.png')
        await tikla('#liste [data-asmvid="ajan"][data-asmgor="pipeline"]', 1000)
        print('16 Genel bakış', await DUR(), (await A5())['duzen'], '| başlık gizli', await pg.evaluate("document.querySelector('#bas5').classList.contains('gizli')"))
        await pg.screenshot(path='/tmp/ekran/a5_12_genel.png')
        # shortlar
        await tikla('#liste [data-agacv="short-02"]', 1100)
        a = await A5()
        print('17 Short 02', await DUR(), await pg.evaluate('location.hash'), '| ağaç', a['agac'])
        await pg.screenshot(path='/tmp/ekran/a5_13_tarz.png')
        await tikla('#liste [data-asmvid="short-02"][data-asmgor="kesit"]', 1000)
        await pg.screenshot(path='/tmp/ekran/a5_14_kesit.png')
        await tikla('#liste [data-agacv="short-11"]', 1200)
        a = await A5()
        print('18 Short 11', await DUR(), a['duzen'], '| animasyon', a['anim'], '| oynatıcı', a['oyn'])
        await pg.screenshot(path='/tmp/ekran/a5_15_short.png')
        # İnceleme sekmesi ve Sıradaki
        await tikla('#siraBtn', 1000)
        print('19 Sıradaki', await DUR(), '| düğme', (await A5())['sira'])
        # Yeni video
        await tikla('#yeniBtn', 900)
        a = await A5()
        print('20 Yeni video', await DUR(), a['duzen'], '| sohbet görünür', await pg.is_visible('#soh5'), '| ağaç', a['agac'][:2])
        await pg.screenshot(path='/tmp/ekran/a5_16_yeni.png')
        print('   yatay taşma', await pg.evaluate('document.documentElement.scrollWidth > innerWidth'))
        print('hatalar', hata)
        # dar ekran
        t = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2); th = []; t.on('pageerror', lambda e: th.append(str(e)))
        await t.goto('http://localhost:8765/index.html#inceleme'); await t.wait_for_timeout(1300)
        print('21 telefon', await t.evaluate('window.__pano.durum()'), '| yatay taşma', await t.evaluate('document.documentElement.scrollWidth > innerWidth'))
        await t.screenshot(path='/tmp/ekran/a5_17_tel.png', full_page=True)
        print('telefon hatalar', th)
        await b.close()

asyncio.run(main())
