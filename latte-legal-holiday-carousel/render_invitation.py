"""Render the anniversary invitation: python render_invitation.py -> out/Latte_Legal_Anniversary_Invitation(_Story).png"""
import os, shutil, asyncio
from pathlib import Path
from playwright.async_api import async_playwright
HERE = Path(__file__).resolve().parent
async def main():
    async with async_playwright() as p:
        chrome = os.environ.get('CHROME_PATH') or shutil.which('google-chrome')
        b = await p.chromium.launch(executable_path=chrome) if chrome else await p.chromium.launch()
        for v, name, h in [('feed', 'Latte_Legal_Anniversary_Invitation', 1350), ('story', 'Latte_Legal_Anniversary_Invitation_Story', 1920)]:
            pg = await b.new_page(viewport={'width': 1080, 'height': h})
            await pg.goto((HERE / 'invitation.html').as_uri() + f'?v={v}')
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=str(HERE / 'out' / f'{name}.png'))
            await pg.close()
        await b.close()
asyncio.run(main())
