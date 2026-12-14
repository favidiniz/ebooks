"""Render the static holiday flyers: python render_flyers.py  -> feed (1080x1350) and story (1080x1920) PNGs in out/"""
import os, shutil, asyncio
from pathlib import Path
from playwright.async_api import async_playwright
HERE = Path(__file__).resolve().parent
async def main():
    async with async_playwright() as p:
        chrome = os.environ.get('CHROME_PATH') or shutil.which('google-chrome')
        b = await p.chromium.launch(executable_path=chrome) if chrome else await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        for f, name, h in [('xmas', 'Merry_Christmas', 1350), ('ny', 'Happy_New_Year', 1350),
                           ('xmas_story', 'Merry_Christmas_Story', 1920), ('ny_story', 'Happy_New_Year_Story', 1920)]:
            await pg.goto((HERE / 'flyer.html').as_uri() + f'?f={f}')
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(HERE / 'out' / f'Latte_Legal_{name}.png'), clip={'x': 0, 'y': 0, 'width': 1080, 'height': h})
        await b.close()
asyncio.run(main())
