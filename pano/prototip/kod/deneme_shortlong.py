"""Shortlar Long gibi denemesi (23 Kas). Prototip klasöründe: python3 kod/aralik_sunucu.py . 8765, sonra python3 kod/deneme_shortlong.py
Ekran görüntüleri /tmp/ekran/sl*.png."""
import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width': 1440, 'height': 900})
        hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        pg.on('console', lambda m: hata.append('konsol: ' + m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
        await pg.goto('http://localhost:8765/index.html#shorts'); await pg.wait_for_timeout(1200)
        # Shorts bölümünden Short 11
        await pg.click('#shListe [data-shkatla="ajan"]'); await pg.wait_for_timeout(200); await pg.click('#shListe [data-shac="short-11"]'); await pg.wait_for_timeout(1000)
        print('1 hash', await pg.evaluate('location.hash'), '| mod', await pg.evaluate('window.__pano.mod()'), '|', await pg.evaluate('window.__pano.durum()'))
        print('  üst bar seçili:', await pg.eval_on_selector('.sek [aria-current="page"]', 'e => e.dataset.ekran'), '| liste:', (await pg.inner_text('#liste')).replace('\n', ' | ')[:300])
        print('  genel bakış:', (await pg.inner_text('#gPipe')).replace('\n', ' | ')[:300])
        await pg.screenshot(path='/tmp/ekran/sl1.png')
        # Short durağı: katmanlar
        await pg.click('#gPipe .ray [data-gor="short"]'); await pg.wait_for_timeout(1500)
        print('2', await pg.evaluate('window.__pano.durum()'), '| konum:', (await pg.inner_text('#kirinti')).replace('\n', ' '))
        print('  katmanlar:', await pg.eval_on_selector_all('#serit .kat, #serit [data-kat]', 'l => l.length'), (await pg.inner_text('#serit'))[:200].replace('\n', ' | ') if await pg.query_selector('#serit') else 'şerit yok')
        await pg.screenshot(path='/tmp/ekran/sl2.png')
        # Kareler
        await pg.click('#liste [data-asmgor="kareler"]'); await pg.wait_for_timeout(1200)
        print('3', await pg.evaluate('window.__pano.durum()'), '| kart', await pg.eval_on_selector_all('#gKare [data-kare], #gKare .kk, #gKare button', 'l => l.length'))
        await pg.screenshot(path='/tmp/ekran/sl3.png')
        # konum satırından Short 11 genel bakışına
        await pg.click('#kirinti [data-shov]'); await pg.wait_for_timeout(600)
        print('4 genel bakışa', await pg.evaluate('window.__pano.durum()'))
        # İnceleme'ye geçince uzun video
        await pg.click('.sek [data-ekran="inceleme"]'); await pg.wait_for_timeout(900)
        print('5 İnceleme', await pg.evaluate('location.hash'), await pg.evaluate('window.__pano.durum()'), '| mod', await pg.evaluate('window.__pano.mod()'))
        # video ekranındaki short kartı Shorts bağlamında açar
        await pg.click('#gPipe [data-short="short-02"]'); await pg.wait_for_timeout(900)
        print('6 kart', await pg.evaluate('location.hash'), await pg.evaluate('window.__pano.durum()'), '| üst bar:', await pg.eval_on_selector('.sek [aria-current="page"]', 'e => e.dataset.ekran'))
        await pg.screenshot(path='/tmp/ekran/sl4.png')
        # konum satırında uzun videonun adı videonun ekranına (23 Kas: aşama sayfası)
        await pg.click('#kirinti [data-genel="ajan"]'); await pg.wait_for_timeout(900)
        print('7 uzun video ->', await pg.evaluate('location.hash'), await pg.evaluate('window.__pano.durum()'))
        # yeniden yükleme #short
        await pg.goto('http://localhost:8765/index.html#short'); await pg.wait_for_timeout(1200)
        print('8 #short yükle', await pg.evaluate('location.hash'), await pg.evaluate('window.__pano.durum()'))
        # Yeni short yolu: Short 02 Tarz'da; Kareler sırada
        await pg.evaluate("window.__pano.git('short-02','kareler')"); await pg.wait_for_timeout(700)
        print('9 short-02 kareler', await pg.evaluate('window.__pano.durum()'), (await pg.inner_text('#gBilgi'))[:160].replace('\n', ' | '))
        await pg.screenshot(path='/tmp/ekran/sl5.png')
        print('hatalar', hata[:8])
        await b.close()

asyncio.run(main())
