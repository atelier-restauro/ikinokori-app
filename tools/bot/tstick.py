import asyncio,pathlib
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await (await b.new_context(viewport={'width':390,'height':844})).new_page()
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.setItem('ikinokori-v2',JSON.stringify({ctrl:'rel',stickFix:1,mag:1,tut:1,best:0}))")
    await pg.goto(pathlib.Path('game_test.html').resolve().as_uri());await pg.wait_for_timeout(1500)
    ev=lambda s:pg.evaluate('s=>window.__ev(s)',s)
    await ev("startRun();'x'");await pg.wait_for_timeout(300)
    if await ev("state")=='mini': pass
    x0=await ev("P.x");
    await pg.mouse.move(200,500);await pg.mouse.down();await pg.mouse.move(260,500,steps=5)
    await pg.wait_for_timeout(800);x1=await ev("P.x")
    # 円の外へ大きく動かして中心がついてくるか
    await pg.mouse.move(380,500,steps=10);await pg.wait_for_timeout(100)
    print('player moved', round(x0), '->', round(x1), ' stick center follows:', await ev("Math.round(drag.ox)"), ' mag drawn:', await ev("typeof magX!=='undefined'?magX:'-'"))
    await pg.mouse.up();print(errs);await b.close()
asyncio.run(main())
