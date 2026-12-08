"""Playground yükleme denemesi (23 Kas): form Örnek video seçili açılır, yükleme düğmesi görünür, dosya seçme ve sürükle bırak.
Prototip klasöründe: python3 kod/aralik_sunucu.py . 8765, sonra python3 kod/deneme_pgyukle.py <küçük video>"""
import asyncio, sys, base64
from playwright.async_api import async_playwright
V = sys.argv[1] if len(sys.argv) > 1 else '/tmp/kucuk.mp4'

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1440, 'height': 900})
        # sahte yükleme yeteneği (yalnız denemede): db ve dikte yok, assets.upload adres döner
        await pg.add_init_script("window.claude = { use: n => n === 'assets' ? { upload: async f => ({ url: 'blob:deneme/' + f.name, id: 'a1' }) } : null };")
        hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)))
        await pg.goto('http://localhost:8765/index.html#playground'); await pg.wait_for_timeout(800)
        await pg.click('#ek-playground [data-pgyeni]'); await pg.wait_for_timeout(400)
        print('Örnek video seçili:', await pg.get_attribute('[data-pgtur="video"]', 'aria-pressed'), '| düğme:', await pg.inner_text('#pgTurAlan [data-pgdosya]'), '| görünür:', await pg.is_visible('#pgTurAlan [data-pgdosya]'), '|', await pg.inner_text('#pgDosyaAd'))
        await pg.screenshot(path='/tmp/ekran/pg1.png')
        await pg.set_input_files('#pgDosya', V); await pg.wait_for_timeout(800)
        print('seçilen:', await pg.inner_text('#pgDosyaAd'), '| uyarı:', await pg.inner_text('#pgUyari'))
        # sürükle bırak
        await pg.click('[data-pgtur="sifir"]'); await pg.wait_for_timeout(200)
        print('sıfırdan: yükleme gizli', not await pg.is_visible('#pgTurAlan [data-pgdosya]'))
        await pg.click('[data-pgtur="video"]'); await pg.wait_for_timeout(200)
        b64 = base64.b64encode(open(V, 'rb').read()).decode()
        await pg.evaluate("""(b64) => { const bin = atob(b64), u = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i);
          const f = new File([u], 'birakilan.mp4', { type: 'video/mp4' }), dt = new DataTransfer(); dt.items.add(f);
          const z = document.querySelector('#pgTurAlan .pgbirak');
          z.dispatchEvent(new DragEvent('dragover', { bubbles: true, cancelable: true, dataTransfer: dt }));
          z.dispatchEvent(new DragEvent('drop', { bubbles: true, cancelable: true, dataTransfer: dt })); }""", b64)
        await pg.wait_for_timeout(800)
        print('bırakılan:', await pg.inner_text('#pgDosyaAd'), '| uyarı:', await pg.inner_text('#pgUyari'))
        await pg.screenshot(path='/tmp/ekran/pg2.png')
        print('hatalar', hata[:5])
        await b.close()

asyncio.run(main())
