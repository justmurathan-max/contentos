"""Kareler'de Kaydet'in geri bildirimi (23 Kas): bir kez basınca düğme "Kaydedildi" olur, durum yazısı düğmelerin üstünde de görünür.
Prototip klasöründe: python3 kod/aralik_sunucu.py . 8765, sonra python3 kod/deneme_kaydet.py. Ekran görüntüleri /tmp/ekran/kk*.png."""
import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1440, 'height': 900}); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        await pg.goto('http://localhost:8765/index.html#inceleme'); await pg.wait_for_timeout(900)
        await pg.evaluate("window.__pano.git('kendini-egit','kareler')"); await pg.wait_for_timeout(700)
        await pg.click('#gKare [data-kare="c3a"]'); await pg.wait_for_timeout(1500)
        dur = lambda: pg.evaluate("({ dugme: document.querySelector('#kKaydet').textContent, kapali: document.querySelector('#kKaydet').disabled, ust: document.querySelector('#kDurum').textContent, alt: (document.querySelector('#kDurum2') || {}).textContent })")
        print('1 açılış', await dur())
        await pg.fill('#kNot', 'burayı değiştir komple'); await pg.wait_for_timeout(200)
        print('2 not yazınca', await dur())
        await pg.evaluate("document.querySelector('#kKaydet').scrollIntoView({block: 'end'})"); await pg.wait_for_timeout(200)
        await pg.click('#kKaydet'); await pg.wait_for_timeout(400)
        print('3 bir kez basınca', await dur(), '| kayıt', await pg.evaluate("JSON.stringify(window.__pano.veri.sahne.map(x => ({ id: x.id, not: x.not })))"))
        alt = await pg.evaluate("(() => { const r = document.querySelector('#kDurum2').getBoundingClientRect(); return r.top >= 0 && r.bottom <= innerHeight; })()")
        print('  alttaki yazı görünür', alt)
        await pg.screenshot(path='/tmp/ekran/kk1_kaydedildi.png')
        await pg.fill('#kNot', 'burayı değiştir komple, daha sade'); await pg.wait_for_timeout(200)
        print('4 yeniden değişince', await dur())
        print('hatalar', hata)
        await b.close()

asyncio.run(main())
