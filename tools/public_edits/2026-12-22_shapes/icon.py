import asyncio,base64
from playwright.async_api import async_playwright
JS=r"""(v)=>{const N=128,c=document.createElement('canvas');c.width=N;c.height=N;const g=c.getContext('2d');g.imageSmoothingEnabled=false;
 const P=(x,y,col)=>{g.fillStyle=col;g.fillRect(x|0,y|0,1,1)};
 /* 夕焼けの空：段々の帯＋ディザ */const sky=['#2a2458','#4a2e6a','#7a3a72','#b84a5a','#e0683a','#ffa84e','#ffd27a'];
 for(let y=0;y<N;y++){const t=y/84,k=Math.min(sky.length-1,Math.floor(t*sky.length)),f=t*sky.length-k;for(let x=0;x<N;x++){let col=sky[k];if(k<sky.length-1&&f>.6&&(x+y)%2===0)col=sky[k+1];P(x,y,col)}}
 /* 沈む太陽 */for(let y=-22;y<=0;y++)for(let x=-22;x<=22;x++){if(x*x+y*y<=22*22)P(64+x,84+y,(x*x+y*y>18*18)?'#ffe9a8':'#fff6d0')}
 /* 星 */for(let k=0;k<26;k++){const x=(k*47)%N,y=(k*29)%40;P(x,y,k%3?'#ffffffaa':'#fff6c0')}
 /* 隕石と炎の尾（右上） */for(let s=0;s<26;s++){const x=126-s*.95,y=1+s*.95,w=Math.min(5,1+s*.2);for(let r=-w;r<=w;r+=.5){P(x+r*.7,y+r*.7,(s>21)?'#fff6c0':(Math.abs(r)<w*.4?'#fff0a0':(s>12?'#ffd23f':'#ff7a3a')))}}
 for(let y=-7;y<=7;y++)for(let x=-7;x<=7;x++){const q=x*x+y*y;if(q<=49)P(102+x,26+y,q>36?'#2a1408':(x+y<-4)?'#d8c8b0':(x+y>5&&(x+y)%2)?'#4f4236':'#7a6a58')}
 /* 地層 */const L=['#e8b060','#c98a3a','#a8601e','#7a4a22','#5a3418','#3a200c'];
 for(let y=84;y<N;y++)for(let x=0;x<N;x++){const yy=y+Math.round(Math.sin(x*.09)*2.5);const k=Math.min(L.length-1,Math.floor((yy-84)/7.5));let col=L[k];if(((x*7+y*13)%17)===0)col='#2a1408';if((yy-84)%7.5<1)col='#4a2a12';P(x,y,col)}
 for(let x=0;x<N;x++)P(x,84+Math.round(Math.sin(x*.09)*2.5)-1,'#2a1408');
 /* 化石：アンモナイトと三葉虫 */for(let a=0;a<15;a+=.1){const r=1+a*.62;P(28+Math.cos(a)*r,112+Math.sin(a)*r*.8,'#fff4d2')}
 for(let y=-5;y<=5;y++)for(let x=-8;x<=8;x++){const q=x*x/64+y*y/25;if(q<=1&&(q>.7||(x%3===0)||Math.abs(y)<1))P(100+x,113+y,'#fff4d2')}
 /* 主役の魚：遊ぶ画面と同じ描き込みの絵 */const s=__spr({hd:1,f:'fish',r:v.r,c:'#ffd23f',ex:0,pl:1});const sx=Math.round(58-s.width/2),sy=Math.round(62-s.height/2);
 g.globalAlpha=.35;g.fillStyle='#2a1408';for(let x=-30;x<=30;x++)for(let y=-4;y<=4;y++)if(x*x/900+y*y/16<=1)g.fillRect(52+x,94+y,1,1);g.globalAlpha=1;
 g.drawImage(s,sx,sy);
 const o=document.createElement('canvas');o.width=1024;o.height=1024;const q=o.getContext('2d');q.imageSmoothingEnabled=false;q.drawImage(c,0,0,1024,1024);return o.toDataURL()}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file:///home/claude/sp/t_new_g.html');await pg.wait_for_timeout(1500)
    u=await pg.evaluate(JS,{'r':13});open('icon_new.png','wb').write(base64.b64decode(u.split(',')[1]));print(errs[:2])
    await b.close()
asyncio.run(main())
