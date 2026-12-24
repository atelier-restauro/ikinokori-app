import asyncio,pathlib,sys
from playwright.async_api import async_playwright
SETUP=open('bot.py').read().split('SETUP = r"""')[1].split('"""')[0]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for f in ['game_test.html','/home/claude/fix/old_test.html']:
     for W,H in [(375,667),(390,844)]:
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,is_mobile=True,has_touch=True)
      pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto(pathlib.Path(f).resolve().as_uri());await pg.wait_for_timeout(2000)
      ev=lambda s:pg.evaluate('s=>window.__ev(s)',s)
      tag=('new' if 'game_test' in f else 'old')+f'_{W}'
      await ev("window.__fast=1;M.tut=1;M.best=4;save();window.__cfg={pr:100,pw:7};'x'");await ev(SETUP)
      # 長い系統名の子を作る
      await ev("startWin('mars');__shot=[];R.gie=GENS()-1;let best=null;for(let i=0;i<200;i++){const k=mutate(R.T);if(route(k)==='小さく逃げる'){best=k;break}};R.kids=[best||mutate(R.T),mutate(R.T),mutate(R.T)];P.growth=1;state='choose';renderChoose();'x'")
      await pg.wait_for_timeout(700);await pg.screenshot(path=f'fix_{tag}_choose.png')
      await ev("pickKid(0);P.shell=1;'x'");await pg.wait_for_timeout(500)
      await ev("ov.querySelector('[data-m]').click();P.shell=1;__step(100,.05);draw();hud();'x'");await pg.wait_for_timeout(300);await pg.screenshot(path=f'fix_{tag}_event.png')
      await ev("state='play';P.growth=.34;__step(1,.05);draw();hud();'x'");await pg.screenshot(path=f'fix_{tag}_play.png')
      print(tag,errs[:3],await ev("$('#route').textContent"));await ctx.close()
    await b.close()
asyncio.run(main())
