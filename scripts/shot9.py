import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1300,'height':1400})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(800)
        await pg.evaluate("(()=>{const s=document.getElementById('slider');s.value=69;s.dispatchEvent(new Event('input'))})()")
        await pg.click('nav button[data-v=org]');await pg.wait_for_timeout(300)
        await pg.click('.ohead[data-n=支那駐屯軍]');await pg.wait_for_timeout(200)
        await pg.screenshot(path='/home/claude/shots/ot_org.png',clip={'x':0,'y':0,'width':1300,'height':700})
        await pg.click('.ohead[data-n=支那駐屯軍] [data-hq]');await pg.wait_for_timeout(300);await pg.screenshot(path='/home/claude/shots/ot_sheet.png')
        await pg.click('[data-ihq]');await pg.wait_for_timeout(300);await pg.screenshot(path='/home/claude/shots/ihq1.png')
        await pg.evaluate("(()=>{const s=document.getElementById('slider');s.value=123;s.dispatchEvent(new Event('input'))})()");await pg.wait_for_timeout(300)
        await pg.evaluate("document.getElementById('sBody').scrollTop=700");await pg.screenshot(path='/home/claude/shots/ihq2.png')
        print(errs)
        await b.close()
asyncio.run(main())
