"""Ana ekran ve aşama sayfaları denemesi (23 Kas): açılışta ana ekran, logo, düğümden aşamaya, aşama iskeleti (konum satırı,
solda kart ve aşamalar, ortada başlık ve açıklama, sağda iş kartı ve not), gelinmemiş aşamanın boş hali, short aşaması,
sütun başlığından videonun ekranı, kesit adaylarından Shorts, canlı veriyle sayılar, dar ekran.
Prototip klasöründe: python3 kod/aralik_sunucu.py . 8765, sonra python3 kod/deneme_pano.py. Ekran görüntüleri /tmp/ekran/pn*.png.
2 Ara (arayüz 5): konum satırı gizli; ana ekrana logodan, uzun videonun ekranına ağaçtaki Genel bakış'tan; onay düğmesi başlıkta; sol kart yerine ağaç."""
import asyncio, json
from playwright.async_api import async_playwright

PN = '''(() => { const say = {}; document.querySelectorAll('#pnSayfa .pn-as').forEach(r => { const b = r.querySelector('b').textContent, s = r.querySelector('.say'); say[b] = s ? +s.textContent : 0; });
  return { cip: [...document.querySelectorAll('#pnSayfa .pn-cip')].map(e => e.textContent), sira: (document.querySelector('#pnSayfa .pn-sira') || {}).textContent || null,
    sutun: [...document.querySelectorAll('#pnSayfa .pn-uz b, #pnSayfa .pn-ks b')].map(e => e.textContent), say,
    hap: [...document.querySelectorAll('#pnSayfa .pn-p')].map(e => e.textContent), siradaki: (document.querySelector('#pnSayfa .pn-p.sira') || {}).textContent || null }; })()'''

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width': 1440, 'height': 900}); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        pg.on('console', lambda m: hata.append('konsol: ' + m.text) if m.type == 'error' and 'favicon' not in m.text and 'Failed to load resource' not in m.text else None)
        await pg.goto('http://localhost:8765/index.html'); await pg.wait_for_timeout(1200)
        print('1 açılış', await pg.evaluate('location.hash') or '(boş)', '| ana ekran', await pg.is_visible('#ek-pano'), '| logo', await pg.get_attribute('#logoBtn', 'aria-current'))
        print('  ', await pg.evaluate(PN))
        # düğümden aşamaya
        await pg.click('#pnSayfa .pn-p.sira'); await pg.wait_for_timeout(900)
        print('2 düğüm', await pg.evaluate('location.hash'), await pg.evaluate('window.__pano.durum()'))
        print('  konum', (await pg.inner_text('#kirinti')).replace('\n', ' '), '| başlık', (await pg.inner_text('#asamaBas')).replace('\n', ' | '))
        print('  iş', (await pg.inner_text('#asmIs')).replace('\n', ' | '), '| onay düğmesi başlıkta', await pg.evaluate("!!document.querySelector('#bas5 #onay')"), '| ray gizli', not await pg.is_visible('#akis'))
        print('  sol', (await pg.inner_text('#liste')).replace('\n', ' | '))
        await pg.screenshot(path='/tmp/ekran/pn2_kesim.png')
        # kesim seçimi değişince iş kartı
        await pg.click('#kListe [data-kes="1"]'); await pg.wait_for_timeout(300)
        print('3 kesim 1 kalsın: iş kartı', (await pg.inner_text('#asmIs .bas')), '|', await pg.inner_text('#asmIs .alt'))
        # gelinmemiş aşama: Ses
        await pg.click('#liste [data-asmgor="ses"]'); await pg.wait_for_timeout(500)
        print('4 Ses', await pg.evaluate('window.__pano.durum()'), '| başlık', (await pg.inner_text('#asamaBas')).replace('\n', ' | '))
        print('  iş', (await pg.inner_text('#asmIs')).replace('\n', ' | '))
        print('  orta', (await pg.inner_text('#gBilgi'))[:300].replace('\n', ' | '))
        await pg.screenshot(path='/tmp/ekran/pn3_ses.png')
        await pg.click('#asmGit'); await pg.wait_for_timeout(700)
        print('5 "Önizlemeye git"', await pg.evaluate('window.__pano.durum()'), '| iş', (await pg.inner_text('#asmIs')).replace('\n', ' | '))
        await pg.screenshot(path='/tmp/ekran/pn4_onizleme.png')
        # logodan ana ekrana (konum satırı arayüz 5'te gizli)
        await pg.click('#logoBtn'); await pg.wait_for_timeout(600)
        print('6 Pano', await pg.evaluate('location.hash'), await pg.is_visible('#ek-pano'))
        # short düğümü
        await pg.click('#pnSayfa [data-pngit="short-04"][data-durak="tarz"]'); await pg.wait_for_timeout(900)
        print('7 Short 04 Tarz', await pg.evaluate('location.hash'), await pg.evaluate('window.__pano.durum()'), '| konum', (await pg.inner_text('#kirinti')).replace('\n', ' '))
        print('  iş', (await pg.inner_text('#asmIs')).replace('\n', ' | '), '| sol', (await pg.inner_text('#liste')).replace('\n', ' | ')[:200])
        await pg.screenshot(path='/tmp/ekran/pn5_tarz.png')
        await pg.click('#liste [data-asmgor="pilot"]'); await pg.wait_for_timeout(500)
        print('8 Short 04 Pilot (sırada)', (await pg.inner_text('#asmIs')).replace('\n', ' | '))
        await pg.screenshot(path='/tmp/ekran/pn6_pilot.png')
        # ağaçtan uzun videonun genel bakışına
        await pg.click('#liste [data-asmvid="ajan"][data-asmgor="pipeline"]'); await pg.wait_for_timeout(900)
        print('9 konumdan Ajan', await pg.evaluate('location.hash'), await pg.evaluate('window.__pano.durum()'), '| konum', (await pg.inner_text('#kirinti')).replace('\n', ' '), '| iş gizli', await pg.evaluate("document.querySelector('#asmIs').classList.contains('gizli')"))
        await pg.screenshot(path='/tmp/ekran/pn7_ajan_genel.png')
        await pg.click('#liste [data-asmvid="ajan"][data-asmgor="video"]'); await pg.wait_for_timeout(900)
        print('10 Ajan Video', (await pg.inner_text('#asamaBas')).replace('\n', ' | '), '| iş', (await pg.inner_text('#asmIs')).replace('\n', ' | '), '| onay', await pg.inner_text('#onay'))
        await pg.screenshot(path='/tmp/ekran/pn8_ajan_video.png')
        # logo, sütun başlığı, kesit adayları
        await pg.click('#logoBtn'); await pg.wait_for_timeout(500)
        await pg.click('#pnSayfa .pn-uz[data-pngit="kendini-egit"]'); await pg.wait_for_timeout(900)
        print('11 sütun başlığı', await pg.evaluate('location.hash'), await pg.evaluate('window.__pano.durum()'), '| kart seçili', await pg.get_attribute('#liste [data-agacv="kendini-egit"]', 'aria-current'))
        await pg.click('#logoBtn'); await pg.wait_for_timeout(500)
        await pg.click('#pnSayfa .pn-p[data-pnaday]'); await pg.wait_for_timeout(900)
        print('12 adaylar', await pg.evaluate('location.hash'), (await pg.evaluate('window.__pano.sh()'))['vid'])
        # İnceleme sekmesi: son açılan aşama
        await pg.click('.sek [data-ekran="inceleme"]'); await pg.wait_for_timeout(700)
        print('13 İnceleme sekmesi', await pg.evaluate('window.__pano.durum()'), '| konum', (await pg.inner_text('#kirinti')).replace('\n', ' '))
        # canlı veri: kesit kararları ve arka planda değişen video
        await pg.click('#logoBtn'); await pg.wait_for_timeout(400)
        await pg.evaluate('''(() => { const P = window.__pano; P.veri.kesit = [
          {id: 'kendini-egit__o01', video: 'kendini-egit', oneri: '01', karar: 'onay', bas: 27.76, son: 82.9, zaman: '2026-11-23T12:23:00Z'},
          {id: 'kendini-egit__o02', video: 'kendini-egit', oneri: '02', karar: 'sonra', zaman: '2026-11-23T08:44:48Z'},
          {id: 'kendini-egit__o03', video: 'kendini-egit', oneri: '03', karar: 'sonra', zaman: '2026-11-23T08:44:50Z'},
          {id: 'kendini-egit__o04', video: 'kendini-egit', oneri: '04', karar: 'onay', zaman: '2026-11-23T08:46:34Z'}]; P.yenile('kesit'); })()''')
        await pg.wait_for_timeout(300)
        print('14 canlı kararlarla', await pg.evaluate(PN))
        await pg.screenshot(path='/tmp/ekran/pn9_canli.png', full_page=True)
        print('hatalar', hata)
        # dar ekran
        t = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2); th = []; t.on('pageerror', lambda e: th.append(str(e)))
        await t.goto('http://localhost:8765/index.html#pano'); await t.wait_for_timeout(1200)
        print('15 telefon: ızgara gizli', not await t.is_visible('#pnSayfa .pn-kutu'), '| liste', await t.is_visible('#pnSayfa .pn-mob'), '| yatay taşma', await t.evaluate('document.documentElement.scrollWidth > innerWidth'))
        await t.screenshot(path='/tmp/ekran/pn10_tel.png')
        await t.click('#pnSayfa .pn-mob [data-pngit="kendini-egit"][data-durak="kesim"]'); await t.wait_for_timeout(900)
        print('16 telefon aşama', await t.evaluate('window.__pano.durum()'), '| yatay taşma', await t.evaluate('document.documentElement.scrollWidth > innerWidth'))
        await t.screenshot(path='/tmp/ekran/pn11_tel_kesim.png')
        print('telefon hatalar', th)
        await b.close()

asyncio.run(main())
