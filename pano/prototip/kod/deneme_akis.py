"""Shorts akışı denemesi (23 Kas): yol rayı, Sıradaki, hızlı karar tuşları, ⋯ menüsü, sade başlık, sol listede mini yol,
short açıkken ray üstte, shorttan dönünce adayı seçili. Prototip klasöründe: python3 kod/aralik_sunucu.py . 8765,
sonra python3 kod/deneme_akis.py. Ekran görüntüleri /tmp/ekran/ak*.png."""
import asyncio
from playwright.async_api import async_playwright

YOL = '''(() => { const y = document.querySelector('#shAyr .sh-yol'); if (!y) return null; return {s: [...y.querySelectorAll('.s span')].map(e => e.className), dug: y.querySelectorAll('.l button').length, not: y.querySelector('.not').textContent}; })()'''

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width': 1440, 'height': 900}); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        pg.on('console', lambda m: hata.append('konsol: ' + m.text) if m.type == 'error' and 'favicon' not in m.text and 'Failed to load resource' not in m.text else None)
        await pg.goto('http://localhost:8765/index.html#shorts'); await pg.wait_for_timeout(1500)
        print('1 başlık', (await pg.inner_text('#shBas')).replace('\n', ' | '), '| hap var mı', await pg.evaluate("!!document.querySelector('.sh-ozet')"), '| alt liste görünür', await pg.is_visible('#shShortlar'))
        print('  sıradaki', await pg.inner_text('#siraBtn'), '|', await pg.get_attribute('#siraBtn', 'title'))
        print('2 yol (01, bekliyor)', await pg.evaluate(YOL))
        await pg.click('#shBas [data-shmenu]'); await pg.wait_for_timeout(150)
        print('3 menü', (await pg.inner_text('#shMpop')).replace('\n', ' | '), '| açık', await pg.is_visible('#shMpop'))
        await pg.mouse.click(700, 600); await pg.wait_for_timeout(150); print('  dışarı tıklayınca kapalı', not await pg.is_visible('#shMpop'))
        await pg.screenshot(path='/tmp/ekran/ak1_hub.png')
        # tuşlar
        await pg.mouse.click(5, 880); await pg.keyboard.press('o'); await pg.wait_for_timeout(500)
        d = await pg.evaluate('window.__pano.sh()'); print('4 O: seçili', d['sec'], '| oynuyor', not d['paused'])
        await pg.keyboard.press('s'); await pg.wait_for_timeout(400); print('  S: seçili', (await pg.evaluate('window.__pano.sh()'))['sec'])
        await pg.keyboard.press('e'); await pg.wait_for_timeout(400); print('  E: seçili', (await pg.evaluate('window.__pano.sh()'))['sec'])
        await pg.keyboard.press('ArrowLeft'); await pg.wait_for_timeout(300); s1 = (await pg.evaluate('window.__pano.sh()'))['sec']
        await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(300); s2 = (await pg.evaluate('window.__pano.sh()'))['sec']
        p0 = (await pg.evaluate('window.__pano.sh()'))['paused']; await pg.keyboard.press(' '); await pg.wait_for_timeout(200); p1 = (await pg.evaluate('window.__pano.sh()'))['paused']
        print('  ←', s1, '→', s2, '| boşluk duraklat/oynat', p0, '->', p1)
        await pg.click('#shUzun [data-shsec="01"]'); await pg.wait_for_timeout(300)
        print('5 yol (01, onaylı)', await pg.evaluate(YOL), '| açıklama', (await pg.inner_text('#shSerit .sh-lej')).replace('\n', ' '))
        # Ajan: shortu olan aday, raydan Tarz, konumdan geri
        await pg.click('#shListe [data-shvid="ajan"]'); await pg.wait_for_timeout(700)
        await pg.click('#shUzun [data-shsec="short-04"]'); await pg.wait_for_timeout(400)
        print('6 yol (Short 04)', await pg.evaluate(YOL))
        await pg.screenshot(path='/tmp/ekran/ak2_ajan.png')
        await pg.click('#shAyr .sh-yol [data-durak="tarz"]'); await pg.wait_for_timeout(900)
        print('7 raydan Tarz', await pg.evaluate('location.hash'), await pg.evaluate('window.__pano.durum()'))
        # 23 Kas: aşama sayfası; alttaki ray kalktı, solda shortun kartı ve aşamaları
        print('  sol', (await pg.inner_text('#liste')).replace('\n', ' | ')[:160], '| ray gizli', not await pg.is_visible('#akis'), '| konum', (await pg.inner_text('#kirinti')).replace('\n', ' '))
        await pg.screenshot(path='/tmp/ekran/ak3_short.png')
        await pg.click('#kirinti [data-genel]')
        await pg.wait_for_timeout(900)
        print('8 konumdan uzun videonun ekranına', await pg.evaluate('location.hash'), await pg.evaluate('window.__pano.durum()'))
        # Sıradaki
        await pg.click('.sek [data-ekran="shorts"]'); await pg.wait_for_timeout(600)
        await pg.click('#shListe [data-shvid="kendini-egit"]'); await pg.wait_for_timeout(600)
        s0 = (await pg.evaluate('window.__pano.sh()'))['sec']
        await pg.click('#siraBtn'); await pg.wait_for_timeout(500)
        print('9 Sıradaki (hub)', s0, '->', (await pg.evaluate('window.__pano.sh()'))['sec'], '| bilgi', await pg.evaluate("(document.querySelector('#siraBilgi')||{}).textContent || null"))
        await pg.goto('http://localhost:8765/index.html#takvim'); await pg.wait_for_timeout(1000)
        for i in range(3):
            await pg.click('#siraBtn'); await pg.wait_for_timeout(900)
            print(f'10.{i} Sıradaki', await pg.evaluate('location.hash'), await pg.evaluate('window.__pano.durum()') if await pg.evaluate("location.hash !== '#shorts'") else ('hub', (await pg.evaluate('window.__pano.sh()'))['vid']), '|', await pg.evaluate("(document.querySelector('#siraBilgi')||{}).textContent || null"))
        print('hatalar', hata)
        t = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2); th = []; t.on('pageerror', lambda e: th.append(str(e)))
        await t.goto('http://localhost:8765/index.html#shorts'); await t.wait_for_timeout(1200)
        print('11 telefon sıradaki', (await t.inner_text('#siraBtn')).replace('\n', ' '), '| yol', await t.evaluate("!!document.querySelector('#shAyr .sh-yol')"), 'hatalar', th)
        await t.screenshot(path='/tmp/ekran/ak4_tel.png')
        await b.close()

asyncio.run(main())
