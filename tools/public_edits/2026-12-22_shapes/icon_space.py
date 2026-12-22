import asyncio,base64
from playwright.async_api import async_playwright
JS=r"""()=>{const N=128,c=document.createElement('canvas');c.width=N;c.height=N;const g=c.getContext('2d');
 const P=(x,y,col)=>{if(x<0||y<0||x>=N||y>=N)return;g.fillStyle=col;g.fillRect(x|0,y|0,1,1)};
 const hs=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
 /* 宇宙 */const sp=['#0a0820','#100c2e','#17113c','#1f1648'];for(let y=0;y<N;y++)for(let x=0;x<N;x++){const t=(x+ (N-y))/(2*N);let k=Math.min(3,Math.floor(t*4));let col=sp[k];if(k<3&&(t*4-k)>.6&&(x+y)%2===0)col=sp[k+1];P(x,y,col)}
 /* 星雲のもや（右下から左上へ薄く） */for(let y=0;y<N;y++)for(let x=0;x<N;x++){const d=Math.abs((x-y)-10)/14;if(d<1&&hs(x*3.1+y*7.7)<(1-d)*.35)P(x,y,(x+y)%2?'#3a2470':'#2a1c5a')}
 /* 星 */for(let k=0;k<70;k++){const x=Math.floor(hs(k*2.1)*N),y=Math.floor(hs(k*5.3)*N),b=hs(k*9.7);P(x,y,b>.85?'#ffffff':b>.5?'#c8c8ff':'#8a86c8')}
 for(const[x,y]of[[40,14],[100,92],[16,40],[64,72]]){P(x,y,'#ffffff');P(x-1,y,'#9a96d8');P(x+1,y,'#9a96d8');P(x,y-1,'#9a96d8');P(x,y+1,'#9a96d8')}
 /* 地球（左下） */const ex=26,ey=104,R=50;
 for(let y=-R-3;y<=R+3;y++)for(let x=-R-3;x<=R+3;x++){const d=Math.hypot(x,y);const X=ex+x,Y=ey+y;
  if(d>R+1&&d<=R+3){P(X,Y,d<=R+2?'#5ad0ff':'#2a5aa8');continue}
  if(d>R)continue;if(d>R-1){P(X,Y,'#06122a');continue}
  const nx=x/R,ny=y/R,lit=(nx*.65-ny*.75);/* 右上から光 */
  const vn=(X2,Y2,sc,sd)=>{const fx=X2/sc,fy=Y2/sc,ix=Math.floor(fx),iy=Math.floor(fy),tx=fx-ix,ty=fy-iy,sm=v=>v*v*(3-2*v),a=hs(ix*7.1+iy*13.3+sd),b=hs((ix+1)*7.1+iy*13.3+sd),c2=hs(ix*7.1+(iy+1)*13.3+sd),d2=hs((ix+1)*7.1+(iy+1)*13.3+sd);return a+(b-a)*sm(tx)+(c2-a)*sm(ty)+(a-b-c2+d2)*sm(tx)*sm(ty)};const land=vn(x+60,y+60,14,1)*1.1+vn(x+60,y+60,6,9)*.55;
  let col=land>.98?(land>1.3?'#c8a060':'#4a9a3a'):'#1f6ab8';
  if(land>.98&&land<1.03)col='#e8d8a0';
  const cl=Math.sin(x*.16+y*.05+vn(x+60,y+60,9,5)*3)+Math.sin(x*.06-y*.2)*.8;if(cl>1.3)col='#f4f8ff';
  if(lit<-.25){col=land>.98?(cl>1.25?'#8a90b8':'#1f4a28'):'#123a70';if(lit<-.55&&(x+y)%2===0)col='#0a1e44'}else if(lit>.55&&(x+y)%3===0)col=cl>1.25?'#ffffff':land>.98?'#7ac85a':'#4a9ae0';
  P(X,Y,col)}
 /* 隕石の炎の尾（右上から地球へ） */const hx=80,hy=46,dx=-(N-hx),dy=hy;const L=Math.hypot(dx,dy),ux=dx/L,uy=dy/L,px=-uy,py=ux;
 for(let s=0;s<L+6;s+=.5){const t=s/L,x0=N+2+ux*s,y0=-2+uy*s,w=1+t*7;for(let r=-w;r<=w;r+=.5){const a=Math.abs(r)/w;const col=a>.75?'#ff5a2b':a>.45?(t>.7?'#ffd23f':'#ff9a3a'):(t>.8?'#fff6c0':'#ffe46a');if(hs(Math.floor(s)*.7+r)>.08||t>.5)P(x0+px*r,y0+py*r,col)}}
 for(let k=0;k<14;k++){const s=hs(k*3.3)*L*.8,o=(hs(k*1.9)-.5)*14;P(N+ux*s+px*o,uy*s+py*o,'#ffb040')}
 /* 隕石の本体 */for(let y=-9;y<=9;y++)for(let x=-9;x<=9;x++){const q=x*x+y*y;if(q>81)continue;let col=q>64?'#2a1408':(x-y>6?'#ffd27a':(x-y>1?'#a89a88':(x+y>6&&(x+y)%2?'#4f4236':'#7a6a58')));if(q<64&&hs(x*4.1+y*9.3)>.9)col='#4f4236';P(hx+x,hy+y,col)}
 const o=document.createElement('canvas');o.width=1024;o.height=1024;const q=o.getContext('2d');q.imageSmoothingEnabled=false;q.drawImage(c,0,0,1024,1024);return o.toDataURL()}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('about:blank')
    u=await pg.evaluate(JS);open('icon_space.png','wb').write(base64.b64decode(u.split(',')[1]));print(errs[:2])
    await b.close()
asyncio.run(main())
