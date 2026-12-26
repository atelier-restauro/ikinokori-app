import asyncio,pathlib
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
    pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.add_init_script("""localStorage.setItem('ikinokori-v2',JSON.stringify({ctrl:'rel',stickFix:1,mag:1,tut:1,best:0}));
      window.__sus=0;const o=AudioContext.prototype.suspend;AudioContext.prototype.suspend=function(){window.__sus++;return o.call(this)};
      window.__ctx=[];const C=window.AudioContext;window.AudioContext=function(){const c=new C();window.__ctx.push(c);return c};""")
    await pg.goto(pathlib.Path('game_test.html').resolve().as_uri());await pg.wait_for_timeout(2000)
    ev=lambda s:pg.evaluate('s=>window.__ev(s)',s)
    await pg.mouse.click(200,300);await pg.wait_for_timeout(800)
    await ev("renderAdTog();'x'")
    print('設定:',await ev("$('#adtog').innerText.replace(/\\n+/g,' | ')"))
    print('チュートリアル:',await ev("TS.length+' '+TS.map(t=>t.t).join(' / ')"))
    print('ctx', await pg.evaluate("()=>window.__ctx.map(c=>c.state)"), 'sus',await pg.evaluate("()=>window.__sus"))
    # hide without running rAF frames: stop loop then fire
    await ev("window.__fast=1;'x'")
    await pg.evaluate("()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>true});document.dispatchEvent(new Event('visibilitychange'))}")
    await pg.wait_for_timeout(300)
    print('hidden→ ctx', await pg.evaluate("()=>window.__ctx.map(c=>c.state)"), 'sus',await pg.evaluate("()=>window.__sus"))
    await pg.evaluate("()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>false});document.dispatchEvent(new Event('visibilitychange'))}")
    await ev("window.__fast=0;'x'");await pg.wait_for_timeout(500)
    print('back→ ctx', await pg.evaluate("()=>window.__ctx.map(c=>c.state)"))
    print('errors',errs)
    await b.close()
asyncio.run(main())
