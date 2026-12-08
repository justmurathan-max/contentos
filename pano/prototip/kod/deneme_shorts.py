"""Shorts bölümü denemesi (23 Kas). Prototip klasöründe: python3 kod/aralik_sunucu.py . 8765, sonra python3 kod/deneme_shorts.py
Ekran görüntüleri /tmp/ekran/sh*.png. Yerel denemede veritabanı yok: kararlar sayfanın yerel listesine yazılır."""
import asyncio, json
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width': 1440, 'height': 900})
        hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        pg.on('console', lambda m: hata.append('konsol: ' + m.text) if m.type == 'error' and 'favicon' not in m.text and 'Failed to load resource' not in m.text else None)
        await pg.goto('http://localhost:8765/index.html#inceleme'); await pg.wait_for_timeout(900)
        print('üst bar:', await pg.inner_text('.sek'), '| rozet:', await pg.inner_text('#shSay'))
        await pg.click('.sek [data-ekran="shorts"]'); await pg.wait_for_timeout(1500)
        d = await pg.evaluate('window.__pano.sh()'); print('ilk seçim', d)
        print('liste', await pg.eval_on_selector_all('#shAday .sh-aday', 'l => l.length'), 'blok', await pg.eval_on_selector_all('#shSerit .sh-blok', 'l => l.length'))
        print('başlık:', (await pg.inner_text('#shBas')).replace('\n', ' | '))
        await pg.screenshot(path='/tmp/ekran/sh1.png')
        # oynat
        await pg.click('[data-sh="oyna"]'); await pg.wait_for_timeout(2500)
        d = await pg.evaluate('window.__pano.sh()'); print('oynarken', d)
        su = await pg.evaluate("(()=>{const e=document.querySelector('#shMetin .kw.su');return e?e.textContent:null})()"); print('söylenen kelime:', su)
        await pg.screenshot(path='/tmp/ekran/sh2.png')
        await pg.click('#shOyn'); await pg.wait_for_timeout(300)
        # sonu sürükle: 4 sn geri
        c = await (await pg.query_selector('#shCub')).bounding_box(); k = await pg.evaluate('window.__pano.sh()')
        pen = await pg.evaluate('(()=>{const s=window.__pano.sh();return null})()')
        tm = await (await pg.query_selector('#shCub [data-shtm="son"]')).bounding_box()
        x0 = tm['x'] + tm['width'] / 2; y0 = tm['y'] + tm['height'] / 2
        await pg.mouse.move(x0, y0); await pg.mouse.down(); await pg.mouse.move(x0 - 40, y0, steps=8); await pg.mouse.up(); await pg.wait_for_timeout(400)
        d2 = await pg.evaluate('window.__pano.sh()'); print('sürükleme', k['son'], '->', d2['son'], '| durum:', await pg.inner_text('#shDurum'), '| meta:', await pg.inner_text('.sh-meta'))
        await pg.screenshot(path='/tmp/ekran/sh3.png')
        # başka adaya geç ve geri gel: taslak korunur
        await pg.click('#shUzun [data-shsec="03"]'); await pg.wait_for_timeout(500)
        await pg.click('#shUzun [data-shsec="01"]'); await pg.wait_for_timeout(500)
        d3 = await pg.evaluate('window.__pano.sh()'); print('taslak geri geldi', d3['son'] == d2['son'], d3['son'])
        # onayla -> sıradaki bekleyene geçer
        await pg.fill('#shNot', 'Başlık önerisi deneme'); await pg.click('[data-shk="onay"]'); await pg.wait_for_timeout(500)
        print('onay sonrası seçim', (await pg.evaluate('window.__pano.sh()'))['sec'])
        kk = await pg.evaluate("JSON.stringify(window.__pano.veri.kesit)"); print('kayıt', kk)
        await pg.click('[data-shk="ele"]'); await pg.wait_for_timeout(400)
        await pg.click('[data-shk="sonra"]'); await pg.wait_for_timeout(400)
        print('üç karar sonrası seçim', (await pg.evaluate('window.__pano.sh()'))['sec'], '| rozet', await pg.inner_text('#shSay'), '| özet', (await pg.inner_text('#shSerit .sh-lej')).replace('\n', ' '))
        await pg.click('#shUzun [data-shsec="01"]'); await pg.wait_for_timeout(500)
        print('01 durumu:', await pg.inner_text('.sh-ayr .sh-etiket.durum'), '| buton:', await pg.inner_text('[data-shk="onay"]'), '| ', await pg.inner_text('#shDurum'))
        await pg.screenshot(path='/tmp/ekran/sh4.png')
        # Claude'a gidecek
        await pg.evaluate("window.__pano.kontrol({son:'2026-01-01T00:00:00Z'})"); await pg.wait_for_timeout(200)
        await pg.click('#kutuBtn'); await pg.wait_for_timeout(300)
        print('kutu:', (await pg.inner_text('#kpop')).replace('\n', ' | ')[:300])
        await pg.screenshot(path='/tmp/ekran/sh5.png')
        await pg.click('#kpop [data-kutugit^="shorts:"]'); await pg.wait_for_timeout(600)
        print('kutudan', await pg.evaluate('location.hash'), (await pg.evaluate('window.__pano.sh()'))['vid'])
        # Ajan
        await pg.click('#shListe [data-shvid="ajan"]'); await pg.wait_for_timeout(800)
        d = await pg.evaluate('window.__pano.sh()'); print('Ajan seçim', d)
        print('Ajan liste', await pg.eval_on_selector_all('#shAday .sh-aday b', 'l => l.map(e => e.textContent)'))
        await pg.screenshot(path='/tmp/ekran/sh6.png', full_page=True)
        await pg.click('.sh-ayr [data-shac]'); await pg.wait_for_timeout(900)
        print('shortu aç ->', await pg.evaluate('location.hash'), await pg.evaluate('window.__pano.durum()'))
        # video ekranı: Kendini Eğit'in Shorts yarısı
        await pg.evaluate("window.__pano.git('kendini-egit','pipeline')"); await pg.wait_for_timeout(700)
        print('KE Shorts yarısı:', (await pg.inner_text('#gPipe [aria-label="Shorts"]')).replace('\n', ' | '))
        await pg.screenshot(path='/tmp/ekran/sh7.png')
        await pg.click('#gPipe [data-shgit]'); await pg.wait_for_timeout(700)
        print('Kesit seç ->', await pg.evaluate('location.hash'), (await pg.evaluate('window.__pano.sh()'))['vid'])
        # kendi aralığını ekle -> Yeni kesit
        await pg.click('#shBas [data-shmenu]'); await pg.wait_for_timeout(150); await pg.click('#shBas [data-yenikesit]'); await pg.wait_for_timeout(1200)
        print('kendi aralığı ->', await pg.evaluate('location.hash'), await pg.evaluate('window.__pano.durum()'))
        # dar ekran
        await pg.set_viewport_size({'width': 390, 'height': 844}); await pg.click('.sek [data-ekran="shorts"]'); await pg.wait_for_timeout(900)
        await pg.screenshot(path='/tmp/ekran/sh8.png', full_page=True)
        await pg.set_viewport_size({'width': 1180, 'height': 820}); await pg.wait_for_timeout(500)
        await pg.screenshot(path='/tmp/ekran/sh9.png')
        print('hatalar', hata[:10])
        await b.close()

asyncio.run(main())
