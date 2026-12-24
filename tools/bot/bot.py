# ゼツメツ日和 自動テストプレイ（12/24）
# 使い方: python3 bot.py 走らせる系統の数 [出力フォルダ]
# game_test.html（game.html に __ev と __fast を足した写し）を開き、ゲームの時間を早送りしてロボットに遊ばせる。
import asyncio, json, sys, random, time, pathlib
from playwright.async_api import async_playwright

DEBUG = 0
import os
START = os.environ.get('START','startRun()')
SEEN=set()
SHOTS = os.environ.get('SHOTS','1')=='1'
RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 3
OUT = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else 'out'); OUT.mkdir(exist_ok=True)
URL = pathlib.Path('game_test.html').resolve().as_uri()

SETUP = r"""
window.__log=[];window.__cfg=window.__cfg||{pr:75,pw:3};window.__shot=[];
const _L=(o)=>{o.sim=window.__sim||0;o.mode=R&&R.mode;o.era=R&&R.era;o.gen=R&&R.gen;o.form=R&&R.T&&R.T.form;o.size=P.r;window.__log.push(o)};
{const f=die;die=function(c){_L({t:'die',cause:c,st:state,stock:R.stock.length});return f(c)}}
{const f=survive;survive=function(){_L({t:'survive',loss:R.eraLoss});return f()}}
{const f=extinct;extinct=function(c,ev){_L({t:'extinct',cause:c,ev});return f(c,ev)}}
{const f=startEra;startEra=function(a){const r=f(a);_L({t:'era'});window.__shot.push('era');return r}}
{const f=startEvent;startEvent=function(){_L({t:'event'});const r=f();return r}}
{const f=layEggs;layEggs=function(){_L({t:'eggs'});return f()}}
{const f=pickKid;pickKid=function(i){const r=f(i);_L({t:'kid',newform:R.T.form});return r}}
{const f=hurt;hurt=function(c,e){if(P.inv<=0)_L({t:'hurt',cause:c,by:e?(e.kind+':'+(e.sid!=null&&SP[e.sid]?SP[e.sid].n:'')):'',pal:P.pal,shell:P.shell});return f(c,e)}}
window.__bot=function(){
  if(state!=='play'&&state!=='event')return;
  let vx=0,vy=0;const thr=eatThr();
  for(const e of ents){if(e.dead)continue;const dx=P.x-e.x,dy=P.y-e.y,d=Math.hypot(dx,dy)||1;let w=0;
    if(e.kind==='pred'&&e.r>P.r*1.06&&P.fzT<=0&&!e.panic){const PR=window.__cfg.pr,PW=window.__cfg.pw;w=d<PR?(PR-d)/PR*PW:0};
    if(e.kind==='pred'&&e.panic&&e.r>P.r*1.06)w=d<30?(30-d)/30*2:0;
    if(e.kind==='apex'&&e.mode!=='leave'&&e.mode!=='tired')w=d<130?(130-d)/130*4.5:0;
    if(e.kind==='rock'){const rr=e.r+P.r+16;
      /* 動く石は少し先の位置もよける */const fx=e.x+(e.vx||0)*.35,fy=e.y+(e.vy||0)*.35,fd=Math.hypot(P.x-fx,P.y-fy)||1;
      if(d<rr)w=(rr-d)/rr*6;if(fd<rr){vx+=(P.x-fx)/fd*(rr-fd)/rr*6;vy+=(P.y-fy)/fd*(rr-fd)/rr*6}}
    vx+=dx/d*w;vy+=dy/d*w}
  if(state==='event'){const g=hzG(P.x,P.y,P.r);if(g<55){const[ex,ey]=hzEsc(P.x,P.y);const w=(55-g)/55*7;vx+=ex*w;vy+=ey*w}
    for(const q of pools){const dx=P.x-q.x,dy=P.y-q.y,d=Math.hypot(dx,dy)||1,m=q.r+P.r+14;if(d<m){vx+=dx/d*(m-d)/m*6;vy+=dy/d*(m-d)/m*6}}
    for(const c of cracks){const d0=crD(c,P.x,P.y);if(d0<16){const gx=crD(c,P.x+1,P.y)-d0,gy=crD(c,P.x,P.y+1)-d0,l=Math.hypot(gx,gy)||1;vx+=gx/l*(16-d0)/16*6;vy+=gy/l*(16-d0)/16*6}}}
  let best=null,bs=1e9;for(const e of ents){if(e.dead)continue;let ok=e.kind==='food'||e.kind==='fossil'||((e.kind==='prey'||e.kind==='pred')&&e.r<P.r*thr&&!e.panic)||(e.kind==='apex'&&e.mode==='tired');
    if(!ok)continue;if(state==='event'&&hzG(e.x,e.y,4)<25)continue;const d=Math.hypot(e.x-P.x,e.y-P.y);if(d<bs){bs=d;best=e}}
  if(best){const dx=best.x-P.x,dy=best.y-P.y,d=Math.hypot(dx,dy)||1,w=state==='event'?.5:1.2;vx+=dx/d*w;vy+=dy/d*w}
  vx+=(LW/2-P.x)/LW*.8;vy+=(LH/2-P.y)/LH*.8;
  const v=Math.hypot(vx,vy);if(v>.02){P.tx=P.x+vx/v*40;P.ty=P.y+vy/v*40}else{P.tx=P.x;P.ty=P.y}
};
window.__step=function(n,dt){let k=0;for(;k<n;k++){if(state!=='play'&&state!=='event'&&state!=='zoom')break;if(state==='zoom'&&recShown)break;__bot();update(dt);window.__sim=(window.__sim||0)+dt;
  if(k%15===0){try{draw()}catch(e){window.__log.push({t:'drawerr',msg:String(e&&e.stack||e)})}}
  if(window.__shot.length)break}
  return state};
'ok'"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        pg = await ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append({'t': 'pageerror', 'msg': str(e)}))
        pg.on('console', lambda m: m.type == 'error' and errs.append({'t': 'console', 'msg': m.text}))
        await pg.goto(URL); await pg.wait_for_timeout(1500)
        ev = lambda s: pg.evaluate('s=>window.__ev(s)', s)
        await ev("window.__fast=1;M.tut=1;M.mag=0;save();'x'")
        await ev(f"window.__cfg={{pr:{os.environ.get('PR',75)},pw:{os.environ.get('PW',3)}}};'x'");print(await ev(SETUP))
        shots = 0; runs = 0; t0 = time.time()
        await ev(START+";'x'")
        stuck = 0; last = None
        while runs < RUNS:
            ta=time.time();st = await ev(f"__step(4000,.05)");sim=await ev("window.__sim|0")
            if DEBUG: print(f'{time.time()-t0:6.1f}s step {time.time()-ta:.2f}s state={st} sim={sim}',flush=True)
            if await ev("window.__shot.length"):
                await ev("window.__shot=[];'x'")
                # 時代の始めから少し進めて1枚、大絶滅の途中で1枚
                await ev("__step(200,.05);draw();hud();'x'")
                info = await ev("`${R.mode}_e${R.era}_g${R.gen}_${R.T.form}`")
                shots += 1; SHOTS and await pg.screenshot(path=str(OUT / f'{shots:03d}_{info}_play.png'))
                continue
            if st in ('play', 'event'):
                continue
            ov = await ev("ov.classList.contains('on')")
            key = st + (str(await ev("R.miniEv")) if st=='mini' else '')
            if SHOTS and st in ('choose','mini','rescue') and key not in SEEN:
                SEEN.add(key); await pg.wait_for_timeout(700); shots += 1
                await pg.screenshot(path=str(OUT / f'{shots:03d}_{key}_overlay.png'))
            if st == 'choose':
                n = await ev("R.kids.length")
                await ev(f"pickKid({random.randrange(n)});'x'")
            elif st == 'mini':
                ev_ = await ev("R.miniEv")
                await ev("{const b=ov.querySelectorAll('[data-m]');b[Math.floor(Math.random()*b.length)].click()};'x'")
                if ev_:
                    # 大絶滅の15秒あたりで1枚
                    await ev("__step(300,.05);draw();hud();'x'")
                    info = await ev("`${R.mode}_e${R.era}_g${R.gen}_${R.T.form}`")
                    shots += 1; SHOTS and await pg.screenshot(path=str(OUT / f'{shots:03d}_{info}_event.png'))
            elif st == 'rescue':
                await ev("ov.querySelector('[data-act=rescue]').click();'x'"); await pg.wait_for_timeout(3600)
            elif st == 'clear':
                await pg.wait_for_timeout(700); shots += 1; SHOTS and await pg.screenshot(path=str(OUT / f'{shots:03d}_clear.png'))
                await ev("ov.querySelector('[data-act=next]').click();'x'")
            elif st == 'title' or (st in ('zoom',) ):
                pass
            if st == 'zoom' or (await ev("recShown&&state==='zoom'")):
                pass
            if await ev("state==='zoom'&&recShown"):
                runs += 1
                if SHOTS: await pg.wait_for_timeout(700)
                shots += 1; SHOTS and await pg.screenshot(path=str(OUT / f'{shots:03d}_record.png'))
                # 系統の1枚絵
                if SHOTS: await ev("ov.querySelector('[data-act=img]').click();'x'"); await pg.wait_for_timeout(1500)
                shots += 1; SHOTS and await pg.screenshot(path=str(OUT / f'{shots:03d}_lineage.png'))
                (OUT / 'log.json').write_text(json.dumps({'log': await ev("window.__log"), 'errs': errs}, ensure_ascii=False))
                print(f'run {runs} done  {time.time()-t0:.0f}s', flush=True)
                if runs < RUNS:
                    await ev(START+";'x'")
                continue
            cur = await ev("state+'|'+(R&&R.era)+'|'+(R&&R.gen)")
            stuck = stuck + 1 if cur == last else 0; last = cur
            if stuck > 20:
                print('STUCK', cur); shots += 1; SHOTS and await pg.screenshot(path=str(OUT / f'{shots:03d}_stuck.png')); break
        log = await ev("window.__log")
        (OUT / 'log.json').write_text(json.dumps({'log': log, 'errs': errs}, ensure_ascii=False, indent=0))
        print('errors', len(errs), errs[:5])
        await b.close()
asyncio.run(main())
