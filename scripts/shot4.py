import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        for name,vp in [('m',{'width':390,'height':800}),('d',{'width':1300,'height':860})]:
            pg=await b.new_page(viewport=vp,device_scale_factor=2 if name=='m' else 1)
            errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
            await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(700)
            await pg.evaluate("(()=>{const s=document.getElementById('slider');s.value=132;s.dispatchEvent(new Event('input'))})()")
            await pg.wait_for_timeout(300);await pg.screenshot(path=f'/home/claude/shots/v4_{name}_map.png')
            await pg.click('nav button[data-v=org]');await pg.wait_for_timeout(400);await pg.screenshot(path=f'/home/claude/shots/v4_{name}_org.png')
            await pg.click('nav button[data-v=list]');await pg.wait_for_timeout(300)
            await pg.click('#divList button[data-i="6"]');await pg.wait_for_timeout(500)
            await pg.evaluate("document.getElementById('sBody').scrollTop=900");await pg.wait_for_timeout(200)
            await pg.screenshot(path=f'/home/claude/shots/v4_{name}_sheet.png')
            await pg.click('#close');await pg.click('nav button[data-v=org]');await pg.wait_for_timeout(300)
            await pg.click('.flt[data-f="第17軍"]');await pg.wait_for_timeout(500);await pg.screenshot(path=f'/home/claude/shots/v4_{name}_filter.png')
            await pg.click('nav button[data-v=cube]');await pg.wait_for_timeout(1500);await pg.screenshot(path=f'/home/claude/shots/v4_{name}_cube.png')
            print(name,errs[:5])
        await b.close()
asyncio.run(main())
