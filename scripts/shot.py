import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        for name,vp in [('mobile',{'width':390,'height':800}),('desk',{'width':1400,'height':860})]:
            pg=await b.new_page(viewport=vp,device_scale_factor=2 if name=='mobile' else 1)
            errs=[];pg.on('console',lambda m:errs.append(m.text) if m.type in('error','warning') else None);pg.on('pageerror',lambda e:errs.append('PAGEERR '+str(e)))
            await pg.goto('file:///home/claude/work/site/index.html');await pg.wait_for_timeout(800)
            await pg.screenshot(path=f'/home/claude/shots/{name}_map.png')
            await pg.click('nav button[data-v=cube]');await pg.wait_for_timeout(1500)
            await pg.screenshot(path=f'/home/claude/shots/{name}_cube.png')
            await pg.click('nav button[data-v=list]');await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'/home/claude/shots/{name}_list.png')
            await pg.click('#divList button[data-i="3"]');await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'/home/claude/shots/{name}_sheet.png')
            await pg.click('nav button[data-v=cube]');await pg.wait_for_timeout(1200)
            await pg.screenshot(path=f'/home/claude/shots/{name}_cube_sel.png')
            await pg.click('nav button[data-v=map]');await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'/home/claude/shots/{name}_map_sel.png')
            print(name,errs[:8])
        await b.close()
asyncio.run(main())
