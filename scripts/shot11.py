import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1300,'height':900})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(800)
        await pg.click('nav button[data-v=list]');await pg.wait_for_timeout(200)
        segs=await pg.eval_on_selector_all('.seg button','els=>els.map(e=>e.dataset.m)');print(segs)
        await pg.fill('#q','独立混成第77');await pg.wait_for_timeout(200);await pg.click('#divList li button');await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/shots/b77.png')
        await pg.click('#close');await pg.fill('#q','65旅団');await pg.wait_for_timeout(200)
        print(await pg.inner_text('#divList'))
        await pg.click('nav button[data-v=map]');await pg.wait_for_timeout(400);await pg.screenshot(path='/home/claude/shots/b_map.png')
        print(errs)
        await b.close()
asyncio.run(main())
