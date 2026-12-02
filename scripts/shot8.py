import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1300,'height':1500})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(800)
        await pg.click('nav button[data-v=org]');await pg.wait_for_timeout(300)
        await pg.screenshot(path='/home/claude/shots/st_org.png',clip={'x':0,'y':0,'width':1300,'height':500})
        await pg.click('.ohead[data-n=関東軍] [data-hq]');await pg.wait_for_timeout(300)
        await pg.evaluate("document.querySelector('details.staff').open=true");await pg.wait_for_timeout(200)
        await pg.evaluate("document.getElementById('sBody').scrollTop=500");await pg.screenshot(path='/home/claude/shots/st_kwantung.png')
        await pg.click('#close');await pg.click('nav button[data-v=list]');await pg.fill('#q','第23師団');await pg.wait_for_timeout(300)
        await pg.click('#divList li button');await pg.wait_for_timeout(300);await pg.evaluate("document.getElementById('sBody').scrollTop=600");await pg.screenshot(path='/home/claude/shots/st_div.png')
        print(errs)
        await b.close()
asyncio.run(main())
