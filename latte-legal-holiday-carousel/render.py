"""Render the animated carousel.
Usage:
  python render.py stills 1,2,6 4.5     -> still_<slide>_<t>.jpg previews
  python render.py video 1,2,3,4,5,6    -> out/Latte_Legal_Holiday_<n>.mp4
"""
import sys, subprocess, os, asyncio, shutil
from pathlib import Path
from playwright.async_api import async_playwright
HERE = Path(__file__).resolve().parent
DUR, FPS = 6.0, 30
mode = sys.argv[1]
slides = [int(x) for x in sys.argv[2].split(',')]
(HERE / 'out').mkdir(exist_ok=True)

async def main():
    async with async_playwright() as p:
        chrome = os.environ.get('CHROME_PATH') or shutil.which('google-chrome')
        b = await p.chromium.launch(executable_path=chrome) if chrome else await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for s in slides:
            await pg.goto((HERE / 'slide.html').as_uri() + f'?s={s}')
            await pg.evaluate('document.fonts.ready')
            await pg.wait_for_timeout(300)
            if mode == 'stills':
                for t in [float(x) for x in sys.argv[3].split(',')]:
                    await pg.evaluate(f'setT({t})')
                    await pg.screenshot(path=str(HERE / f'still_{s}_{t}.jpg'), type='jpeg', quality=85)
                continue
            tmp = HERE / 'out' / f'tmp_{s}.mp4'
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                   '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(tmp)],
                                  stdin=subprocess.PIPE)
            for i in range(int(DUR * FPS)):
                await pg.evaluate(f'setT({i / FPS})')
                ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close()
            if ff.wait() == 0:
                os.replace(tmp, HERE / 'out' / f'Latte_Legal_Holiday_{s}.mp4')
            print('done', s, flush=True)
        await b.close()
asyncio.run(main())
