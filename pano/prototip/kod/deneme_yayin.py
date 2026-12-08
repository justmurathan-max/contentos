import asyncio, json, math
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1440, 'height': 900})
        hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        pg.on('console', lambda m: hata.append('konsol: ' + m.text) if m.type == 'error' and 'favicon' not in str(m.location.get('url')) else None)
        await pg.goto('http://localhost:8765/index.html#inceleme'); await pg.wait_for_timeout(900)
        await pg.evaluate("window.__pano.git('ajan','yayin')"); await pg.wait_for_timeout(800)
        print(await pg.evaluate("window.__pano.durum()"))
        await pg.screenshot(path='/tmp/ekran/yay_bos.png')
        # yalnız deneme: yapay bir eğri (yayınlanmadı; yalnız çizimi denemek için)
        N = [{'t': round(t, 1), 'y': round(100 * math.exp(-t / 2400) * (0.62 if t > 20 else 1 - 0.019 * t) + (6 if 820 < t < 860 else 0), 1)} for t in [i * 17.34 for i in range(101)]]
        doc = {'id': 'ajan', 'video': 'ajan', 'kaynak': 'DENEME', 'sure': 1734.24, 'noktalar': N,
               'anlar': [{'t0': 5, 't1': 20, 'tur': 'dusus', 'fark': 38}, {'t0': 820, 't1': 860, 'tur': 'artis', 'fark': 6}],
               'dersler': [{'metin': 'DENEME dersi.'}]}
        await pg.evaluate("d => { window.__pano.veri.tutma = [d]; window.__pano.yenile('tutma'); }", doc); await pg.wait_for_timeout(500)
        g = await (await pg.query_selector('#yayGraf svg')).bounding_box()
        await pg.mouse.move(g['x'] + g['width'] * 0.5, g['y'] + g['height'] / 2); await pg.wait_for_timeout(300)
        print('ipucu', await pg.inner_text('#yayIpucu'))
        await pg.screenshot(path='/tmp/ekran/yay_dolu.png')
        await pg.click('[data-ders="0"][data-secim="Markaya ekle"]'); await pg.wait_for_timeout(300)
        print('karar', await pg.evaluate("JSON.stringify(window.__pano.veri.kararlar.filter(k=>k.id.includes('ders')))"))
        print('hatalar', hata[:8])
        await b.close()
asyncio.run(main())
