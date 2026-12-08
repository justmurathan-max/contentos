# Siyah ekranın canlı sayfası (sahne/kit/siyah.html) kitin hesabıyla aynı mı: prototip klasöründe, `python3 kod/aralik_sunucu.py . 8765` açıkken.
import asyncio, json, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--enable-gpu-rasterization'])
        pg = await b.new_page(viewport={'width': 1920, 'height': 1080})
        hata = []; pg.on('pageerror', lambda e: hata.append(str(e))); pg.on('console', lambda m: hata.append(m.text) if m.type == 'error' else None)
        await pg.goto('http://localhost:8765/sahne/kit/siyah.html'); await pg.wait_for_timeout(500)
        sp = json.load(open('kod/girdi/ke_s1a.json'))
        await pg.evaluate("async () => { await window.fontHazir(); }")
        await pg.evaluate("s => window.kur({taban: s, sure: s.sure / s.fps})", sp)
        for t in [0.4, 1.0, 1.6, 2.4, 3.0]:
            await pg.evaluate(f"window.ciz({t})"); await pg.wait_for_timeout(50)
            await pg.screenshot(path=f'/tmp/ekran/biz_a_{t}.png', clip={'x': 0, 'y': 0, 'width': 1920, 'height': 1080})
        # yeni metinle ölçü kontrolü: aynı satırlar → w100 Python ile aynı mı
        await pg.evaluate("s => window.kur({taban: s, sure: s.sure / s.fps, satirlar: s.satirlar.concat([]).map(x=>x+' '), olay: {son: s._son}})", sp)
        print('JS yeniden hesap', await pg.evaluate("JSON.stringify(window.__siyah())"))
        print('python', json.dumps({'v0': sp['olcek']['v0'], 'w100': sp['_w100'], 'satirZaman': sp['satirZaman'], 'kern': sp['kern']}))
        print('hatalar', hata)
        await b.close()
asyncio.run(main())
