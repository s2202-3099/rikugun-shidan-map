import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1300,'height':860})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(800)
        await pg.evaluate("(()=>{const s=document.getElementById('slider');s.value=160;s.dispatchEvent(new Event('input'))})()")
        await pg.wait_for_timeout(300);await pg.screenshot(path='/home/claude/shots/hq1.png')
        await pg.mouse.move(820,560)
        for _ in range(4): await pg.mouse.wheel(0,-300); await pg.wait_for_timeout(60)
        await pg.wait_for_timeout(300);await pg.screenshot(path='/home/claude/shots/hq2.png')
        # open HQ 14HA sheet
        await pg.evaluate("(()=>{const d=DATA.divs.findIndex(x=>x.id==='H41');})()")
        await pg.click('nav button[data-v=org]');await pg.wait_for_timeout(300);await pg.screenshot(path='/home/claude/shots/hq_org.png')
        await pg.click('nav button[data-v=list]');await pg.fill('#q','第14方面軍');await pg.wait_for_timeout(300)
        await pg.click('#divList li button');await pg.wait_for_timeout(400);await pg.screenshot(path='/home/claude/shots/hq_sheet.png')
        await pg.fill('#q','独立混成第30旅団');await pg.wait_for_timeout(300);await pg.click('#divList li button');await pg.wait_for_timeout(400);await pg.screenshot(path='/home/claude/shots/brig_sheet.png')
        await pg.click('nav button[data-v=cube]');await pg.wait_for_timeout(1500);await pg.screenshot(path='/home/claude/shots/hq_cube.png')
        print(errs)
        await b.close()
asyncio.run(main())
