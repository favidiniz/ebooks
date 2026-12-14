"""Render the static holiday flyers: python render_flyers.py  -> out/Latte_Legal_Merry_Christmas.png, out/Latte_Legal_Happy_New_Year.png"""
import os, shutil, asyncio
from pathlib import Path
from playwright.async_api import async_playwright
HERE = Path(__file__).resolve().parent
async def main():
    async with async_playwright() as p:
        chrome = os.environ.get('CHROME_PATH') or shutil.which('google-chrome')
        b = await p.chromium.launch(executable_path=chrome) if chrome else await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for f, name in [('xmas', 'Merry_Christmas'), ('ny', 'Happy_New_Year')]:
            await pg.goto((HERE / 'flyer.html').as_uri() + f'?f={f}')
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(HERE / 'out' / f'Latte_Legal_{name}.png'))
        await b.close()
asyncio.run(main())
