"""Shorts bölümünde bir aday üzerinde çalışma denemesi (23 Kas): liste kapalı açılır, "Aday listesi" açar, listeden seçince kapanır,
önceki ve sonraki, baş ya da son sürüklenirken script ve süre o anda değişir. Prototip klasöründe: python3 kod/aralik_sunucu.py . 8765,
sonra python3 kod/deneme_shcalis.py. Ekran görüntüleri /tmp/ekran/sc*.png."""
import asyncio
from playwright.async_api import async_playwright

DURUM = '''(() => { const g = document.querySelector('#shGovde'), o = document.querySelector('.sh-oynk').getBoundingClientRect(), a = document.querySelector('#shAyr').getBoundingClientRect(), b = document.querySelector('#shBas [data-shliste]');
  return {kapali: g.classList.contains('lk'), liste_gorunur: !!document.querySelector('#shAday').offsetParent, dugme: b && b.textContent, basili: b && b.getAttribute('aria-pressed'),
          yan_yana: Math.abs(o.top - a.top) < 40 && a.left > o.right, onizleme_x: Math.round(o.left), ayrinti_gen: Math.round(a.width), sira: (document.querySelector('.sh-gez span') || {}).textContent || null}; })()'''
CANLI = '''(() => ({ic: document.querySelectorAll('#shMetin .kw.ic').length, sure: document.querySelector('#shSureZ').innerText, son: document.querySelector('#shSonZ').textContent,
  ara: document.querySelector('#shAraZ').textContent, blok: document.querySelector('#shUzun .sh-blok.d-secili').style.width}))()'''

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1440, 'height': 900})
        hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        pg.on('console', lambda m: hata.append('konsol: ' + m.text) if m.type == 'error' and 'favicon' not in m.text and 'Failed to load resource' not in m.text else None)
        await pg.goto('http://localhost:8765/index.html#shorts'); await pg.wait_for_timeout(1500)
        print('1 açılış', await pg.evaluate(DURUM))
        await pg.screenshot(path='/tmp/ekran/sc1_calisma.png')
        await pg.click('#shBas [data-shliste]'); await pg.wait_for_timeout(250)
        print('2 liste açık', await pg.evaluate(DURUM))
        await pg.screenshot(path='/tmp/ekran/sc2_liste.png')
        await pg.click('#shAday [data-shsec="03"]'); await pg.wait_for_timeout(400)
        print('3 listeden 03', (await pg.evaluate('window.__pano.sh()'))['sec'], await pg.evaluate(DURUM))
        await pg.click('#shAyr [data-shgez="1"]'); await pg.wait_for_timeout(300); s1 = (await pg.evaluate('window.__pano.sh()'))['sec']
        await pg.click('#shAyr [data-shgez="-1"]'); await pg.wait_for_timeout(300); s2 = (await pg.evaluate('window.__pano.sh()'))['sec']
        await pg.click('.sek [data-ekran="shorts"]'); await pg.wait_for_timeout(200)
        print('4 sonraki', s1, '| önceki', s2, '| sıra', await pg.evaluate("(document.querySelector('.sh-gez span')||{}).textContent"))
        # sonu sürükle: bırakmadan önce script ve süre değişmiş olmalı
        once = await pg.evaluate(CANLI)
        tm = await (await pg.query_selector('#shCub [data-shtm="son"]')).bounding_box()
        x0 = tm['x'] + tm['width'] / 2; y0 = tm['y'] + tm['height'] / 2
        await pg.mouse.move(x0, y0); await pg.mouse.down(); await pg.mouse.move(x0 - 70, y0, steps=10); await pg.wait_for_timeout(150)
        surerken = await pg.evaluate(CANLI)
        await pg.screenshot(path='/tmp/ekran/sc3_surukle.png')
        await pg.mouse.up(); await pg.wait_for_timeout(300)
        sonra = await pg.evaluate(CANLI)
        print('5 önce', once); print('  sürüklerken', surerken); print('  bırakınca', sonra)
        # başı sağa sürükle: işaret azalır
        tb = await (await pg.query_selector('#shCub [data-shtm="bas"]')).bounding_box()
        await pg.mouse.move(tb['x'] + tb['width'] / 2, tb['y'] + tb['height'] / 2); await pg.mouse.down(); await pg.mouse.move(tb['x'] + 60, tb['y'] + tb['height'] / 2, steps=8); await pg.wait_for_timeout(150)
        print('6 başı sürüklerken', await pg.evaluate(CANLI)); await pg.mouse.up(); await pg.wait_for_timeout(300)
        print('hatalar', hata)
        # orta genişlik ve telefon
        for w, h, ad in [(1180, 820, 'orta'), (390, 844, 'tel')]:
            q = await b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2 if w < 500 else 1); qh = []; q.on('pageerror', lambda e: qh.append(str(e)))
            await q.goto('http://localhost:8765/index.html#shorts'); await q.wait_for_timeout(1300)
            print('7', ad, await q.evaluate(DURUM), 'hatalar', qh)
            await q.screenshot(path=f'/tmp/ekran/sc4_{ad}.png', full_page=(w < 500))
            await q.close()
        await b.close()

asyncio.run(main())
