import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1300,'height':900})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(800)
        await pg.click('nav button[data-v=list]');await pg.click('.seg button[data-m=ops]');await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/shots/ops_list.png')
        await pg.fill('#q','衡陽');await pg.wait_for_timeout(200);await pg.click('#divList li button');await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/shots/ops_sheet.png')
        await pg.click('#close');await pg.click('nav button[data-v=map]');await pg.wait_for_timeout(400);await pg.screenshot(path='/home/claude/shots/ops_map.png')
        await pg.click('nav button[data-v=cube]');await pg.wait_for_timeout(1500);await pg.screenshot(path='/home/claude/shots/ops_cube.png')
        print(errs)
        await b.close()
asyncio.run(main())
