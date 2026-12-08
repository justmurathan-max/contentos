import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width': 1440, 'height': 900})
        hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        pg.on('console', lambda m: hata.append('konsol: ' + m.text + ' @ ' + str(m.location.get('url'))) if m.type == 'error' and 'favicon' not in str(m.location.get('url')) else None)
        await pg.goto('http://localhost:8765/index.html#inceleme'); await pg.wait_for_timeout(900)
        await pg.evaluate("window.__pano.git('short-02','kesit')"); await pg.wait_for_timeout(2000)
        print('kesit', await pg.evaluate("window.__pano.kst()"), await pg.evaluate("window.__pano.durum()"))
        await pg.screenshot(path='/tmp/ekran/kst1.png')
        # tutamak sürükle: son'u 6 sn öne
        c = await (await pg.query_selector('#kstCub')).bounding_box()
        k = await pg.evaluate("window.__pano.kst()")
        a, bb = k['bas'] - 30, k['son'] + 30
        xs = c['x'] + c['width'] * (k['son'] - a) / (bb - a)
        await pg.mouse.move(xs, c['y'] + 17); await pg.mouse.down(); await pg.mouse.move(xs - c['width'] * 6 / (bb - a), c['y'] + 17, steps=8); await pg.mouse.up(); await pg.wait_for_timeout(500)
        print('sürükle sonrası', await pg.evaluate("window.__pano.kst()"), await pg.inner_text('.kst-sure'))
        await pg.click('[data-kst="son"]'); await pg.wait_for_timeout(3000)
        print('sonunu dinle', await pg.evaluate("window.__pano.kst()"))
        await pg.click('[data-kst="kaydet"]'); await pg.wait_for_timeout(300)
        print('kayıt', await pg.evaluate("JSON.stringify(window.__pano.veri.kesit)"), await pg.inner_text('#kstDurum'))
        await pg.screenshot(path='/tmp/ekran/kst2.png')
        # yeni kesit
        await pg.evaluate("window.__pano.shAc('ajan')"); await pg.wait_for_timeout(800)   # 23 Kas: yeni kesit Shorts bölümünden
        await pg.click('#shBas [data-shmenu]'); await pg.wait_for_timeout(150); await pg.click('#shBas [data-yenikesit="ajan"]'); await pg.wait_for_timeout(1500)
        print('yeni', await pg.evaluate("window.__pano.kst()"), await pg.evaluate("window.__pano.durum()"))
        await pg.fill('#kstAra', 'yapay zeka benim işimi'); await pg.click('[data-kst="ara"]'); await pg.wait_for_timeout(800)
        i = await pg.evaluate("(()=>{const e=document.querySelector('#kstMetin .kw.su');return e?+e.dataset.kw:-1})()")
        print('ara', i)
        await pg.evaluate(f"document.querySelector('#kstMetin [data-kw=\"{i}\"]').click()"); await pg.wait_for_timeout(300)
        await pg.evaluate(f"document.querySelector('#kstMetin [data-kw=\"{i+40}\"]').click()"); await pg.wait_for_timeout(600)
        print('seçim', await pg.evaluate("window.__pano.kst()"), await pg.inner_text('.kst-sure'))
        await pg.screenshot(path='/tmp/ekran/kst3.png')
        await pg.click('[data-kst="oner"]'); await pg.wait_for_timeout(400)
        print('öneri', await pg.evaluate("JSON.stringify(window.__pano.veri.kesit.filter(k=>k.yeni))"))
        await pg.screenshot(path='/tmp/ekran/kst4.png')
        print('hatalar', hata[:10])
        await b.close()
asyncio.run(main())
