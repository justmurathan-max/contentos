"""Yan liste varyasyonlarını kareye çizer: varyant.html#A..D -> cikti/<harf>.png (1920x1080)."""
import asyncio, functools, http.server, sys, threading
from pathlib import Path
from playwright.async_api import async_playwright

KOK = Path(__file__).resolve().parent
HARFLER = sys.argv[1:] or ["A", "B", "C", "D"]


class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def sunucu():
    h = functools.partial(Sessiz, directory=str(KOK))
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


async def main():
    s = sunucu()
    port = s.server_address[1]
    async with async_playwright() as p:
        b = await p.chromium.launch()
        sayfa = await b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
        hatalar = []
        sayfa.on("console", lambda m: hatalar.append(m.text) if m.type == "error" else None)
        sayfa.on("pageerror", lambda e: hatalar.append(str(e)))
        for h in HARFLER:
            await sayfa.goto(f"http://127.0.0.1:{port}/varyant.html#{h}")
            await sayfa.reload()
            await sayfa.wait_for_function("window.hazir === true", timeout=20000)
            await sayfa.screenshot(path=str(KOK / "cikti" / f"{h}.png"))
            print(h, "tamam")
        await b.close()
    if hatalar:
        print("HATALAR:", *hatalar, sep="\n  ")
    s.shutdown()


asyncio.run(main())
