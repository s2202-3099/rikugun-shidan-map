import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1300,'height':860})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(800)
        await pg.evaluate("(()=>{const s=document.getElementById('slider');s.value=160;s.dispatchEvent(new Event('input'))})()")
        await pg.click('nav button[data-v=org]');await pg.wait_for_timeout(300)
        await pg.click('.ohead[data-n=第14方面軍] [data-hq]');await pg.wait_for_timeout(400);await pg.screenshot(path='/home/claude/shots/hq_sheet2.png')
        await pg.click('#close');await pg.click('.ohead[data-n=第14方面軍] [data-f]');await pg.wait_for_timeout(500);await pg.screenshot(path='/home/claude/shots/hq_filter.png')
        await pg.click('nav button[data-v=cube]');await pg.wait_for_timeout(1500);await pg.screenshot(path='/home/claude/shots/hq_cube2.png')
        await pg.set_viewport_size({'width':390,'height':800});await pg.click('#fltClear');await pg.click('nav button[data-v=map]');await pg.wait_for_timeout(500);await pg.screenshot(path='/home/claude/shots/hq_mobile.png')
        print(errs)
        await b.close()
asyncio.run(main())
