import asyncio,pathlib
from playwright.async_api import async_playwright
SETUP=open('bot.py').read().split('SETUP = r"""')[1].split('"""')[0]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await (await b.new_context(viewport={'width':390,'height':844})).new_page()
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto(pathlib.Path('game_test.html').resolve().as_uri());await pg.wait_for_timeout(1500)
    ev=lambda s:pg.evaluate('s=>window.__ev(s)',s)
    await ev("window.__fast=1;window.__cfg={pr:75,pw:3};'x'");await ev(SETUP);await ev("startTut();'x'")
    seen=[]
    for i in range(1500):
      st=await ev("state");ts=await ev("R.ts")
      if not seen or seen[-1]!=ts: seen.append(ts)
      if st=='tutp': await ev("$('#cgo').click();'x'")
      elif st=='mini': await ev("ov.querySelector('[data-m]').click();'x'")
      elif st in("play","event"): await ev("for(let k=0;k<40;k++){__bot();if(R.ts===2&&R.tt>.4&&P.dcd<=0)dashGo(1,0);if(R.ts===0){const a=performance.now()/300+k/5;P.tx=LW/2+Math.cos(a)*60;P.ty=LH/2+Math.sin(a)*60}update(.05)};'x'")
      elif st=='done': print('tutorial finished',seen);break
      else: await ev("for(let k=0;k<20;k++)update(.05);'x'")
    else: print('not finished',st,seen)
    print(errs);await b.close()
asyncio.run(main())
