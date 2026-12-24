import asyncio,pathlib
from playwright.async_api import async_playwright
SETUP=open('bot.py').read().split('SETUP = r"""')[1].split('"""')[0]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for W,H,tag in [(375,667,'se'),(375,812,'mini')]:
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,is_mobile=True,has_touch=True)
      pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto(pathlib.Path('game_test.html').resolve().as_uri());await pg.wait_for_timeout(2000)
      ev=lambda s:pg.evaluate('s=>window.__ev(s)',s)
      await pg.screenshot(path=f'se/{tag}_1title.png')
      await ev("window.__fast=1;M.tut=1;M.best=4;save();window.__cfg={pr:100,pw:7};'x'");await ev(SETUP)
      await ev("playMenu();'x'");await pg.wait_for_timeout(700);await pg.screenshot(path=f'se/{tag}_2play.png')
      await ev("startWin('mars');__shot=[];__step(200,.05);draw();hud();'x'");await pg.wait_for_timeout(300);await pg.screenshot(path=f'se/{tag}_3mars.png')
      await ev("R.gie=GENS()-1;P.growth=1;layEggs();'x'");await pg.wait_for_timeout(700);await pg.screenshot(path=f'se/{tag}_4choose.png')
      await ev("pickKid(0);'x'");await pg.wait_for_timeout(700);await pg.screenshot(path=f'se/{tag}_5evmini.png')
      await ev("ov.querySelector('[data-m]').click();__step(300,.05);draw();hud();'x'");await pg.wait_for_timeout(300);await pg.screenshot(path=f'se/{tag}_6event.png')
      print(tag,errs[:3]);await ctx.close()
    await b.close()
asyncio.run(main())
