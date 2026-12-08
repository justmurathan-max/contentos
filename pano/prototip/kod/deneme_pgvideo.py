# Playground: bilgisayardan 20 MB üstü video, aralık ve kopya. Prototip klasöründe `python3 kod/aralik_sunucu.py . 8765` açıkken; deneme videosu /tmp/pgtest/buyuk.mp4 (ffmpeg ile, 20 MB üstü).
import asyncio, base64, json, subprocess
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width': 1440, 'height': 900})
        hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        pg.on('console', lambda m: hata.append('konsol: ' + m.text) if m.type == 'error' and 'favicon' not in str(m.location.get('url')) else None)
        await pg.goto('http://localhost:8765/index.html#playground'); await pg.wait_for_timeout(800)
        await pg.click('#pgSayfa [data-pgyeni]'); await pg.click('#pgFormu [data-pgtur="video"]'); await pg.wait_for_timeout(200)
        await pg.screenshot(path='/tmp/ekran/pgv_form.png')
        await pg.fill('#pgAd', 'Büyük video denemesi'); await pg.fill('#pgIstek', 'Bu aralığa alt metin dene.')
        await pg.set_input_files('#pgDosya', '/tmp/pgtest/buyuk.mp4')
        for _ in range(50):
            k = await pg.evaluate("window.__pano.pgKop()")
            if k and k['durum'] != 'yukle': break
            await pg.wait_for_timeout(200)
        print('açıldı', k)
        await pg.screenshot(path='/tmp/ekran/pgv_secim.png')
        # aralık: 5,0 – 15,0
        await pg.evaluate("document.querySelector('#pgKopYer video').currentTime = 5")
        await pg.wait_for_timeout(300)
        await pg.click('[data-pgkop="bas"]')
        await pg.evaluate("document.querySelector('#pgKopYer video').currentTime = 15")
        await pg.wait_for_timeout(300)
        await pg.click('[data-pgkop="son"]')
        k = await pg.evaluate("window.__pano.pgKop()"); print('aralık', k['bas'], k['son'])
        print('bilgi', await pg.inner_text('#pgKopBilgi'))
        # yükleme yerine deneme kancası: dosyayı sayfada tutar
        await pg.evaluate("() => { window.__pgYukleTest = async f => { window.__pgSon = f; return { url: '/_blob/test-' + f.size, id: 'test' }; }; }")
        await pg.click('[data-pgkop="yap"]')
        await pg.wait_for_timeout(4000)
        k = await pg.evaluate("window.__pano.pgKop()"); print('hazırlanırken', k and k['durum'], k and round(k['oran'], 2))
        print('bilgi', await pg.inner_text('#pgKopBilgi'))
        await pg.screenshot(path='/tmp/ekran/pgv_hazir.png')
        for _ in range(80):
            f = await pg.evaluate("window.__pano.pgForm()")
            if f and f.get('dosya'): break
            await pg.wait_for_timeout(250)
        print('dosya', json.dumps(f.get('dosya'), ensure_ascii=False))
        print('ad satırı', await pg.inner_text('#pgDosyaAd'))
        await pg.screenshot(path='/tmp/ekran/pgv_bitti.png')
        b64 = await pg.evaluate("async () => { const f = window.__pgSon; const a = new Uint8Array(await f.arrayBuffer()); let s = ''; for (let i = 0; i < a.length; i += 32768) s += String.fromCharCode.apply(null, a.subarray(i, i + 32768)); return btoa(s); }")
        uz = 'mp4' if 'mp4' in f['dosya']['kopya']['tur'] else 'webm'
        open(f'/tmp/pgtest/kopya.{uz}', 'wb').write(base64.b64decode(b64))
        # gönder: deneme belgesi
        await pg.click('#pgFormu button[type=submit]'); await pg.wait_for_timeout(400)
        print('detay', (await pg.inner_text('#pgSag'))[:300].replace('\n', ' | '))
        await pg.screenshot(path='/tmp/ekran/pgv_detay.png')
        # iptal ve vazgeç yolu
        await pg.click('#pgSayfa [data-pgyeni]'); await pg.click('#pgFormu [data-pgtur="video"]')
        await pg.evaluate("() => { document.querySelector('#pgDosya').value = ''; }")
        await pg.set_input_files('#pgDosya', '/tmp/pgtest/buyuk.mp4'); await pg.wait_for_timeout(1500)
        print('ikinci seçim', await pg.evaluate("window.__pano.pgKop()"), await pg.evaluate("window.__pano.pgForm()"))
        await pg.click('[data-pgkop="yap"]', timeout=5000); await pg.wait_for_timeout(1500)
        await pg.click('[data-pgkop="iptal"]'); await pg.wait_for_timeout(1200)
        k = await pg.evaluate("window.__pano.pgKop()"); print('iptal sonrası', k['durum'], k['hata'])
        await pg.click('[data-pgkop="vaz"]'); await pg.wait_for_timeout(200)
        print('vazgeç sonrası', await pg.evaluate("window.__pano.pgKop()"), await pg.inner_text('#pgDosyaAd'))
        await pg.click('#pgFormu [data-pgtur="video"]'); await pg.wait_for_timeout(100)
        print('hatalar', hata)
        await b.close()
    print(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,codec_name,width,height:format=duration,size', '-of', 'compact', f'/tmp/pgtest/kopya.{uz}'], capture_output=True, text=True).stdout)

asyncio.run(main())
