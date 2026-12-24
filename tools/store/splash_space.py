# 起動画面 splash.png（2732×2732）：アイコンと同じ「宇宙・地球・隕石」＋ロゴ（12/24）
# 342マスのドット絵を8倍（2736）にして中央の2732を切り出す。
# iPhone の縦画面では中央の幅およそ1260（158マス）だけが見えるので、ロゴと隕石の頭はその中に入れる。
# 使い方：python3 tools/store/splash_space.py  （リポジトリ直下で。splash.png を上書き）
import asyncio, base64, pathlib
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]
FONT = (ROOT / 'fonts' / 'DotGothic16-Regular.ttf').as_uri()
HTML = f"""<!doctype html><style>@font-face{{font-family:DotGothic16;src:url('{FONT}')}}body{{font-family:DotGothic16}}</style><body>x</body>"""
JS = r"""async()=>{await document.fonts.load('16px DotGothic16');
 const N=342,c=document.createElement('canvas');c.width=N;c.height=N;const g=c.getContext('2d');
 const P=(x,y,col)=>{x|=0;y|=0;if(x<0||y<0||x>=N||y>=N)return;g.fillStyle=col;g.fillRect(x,y,1,1)};
 const hs=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
 const vn=(X2,Y2,sc,sd)=>{const fx=X2/sc,fy=Y2/sc,ix=Math.floor(fx),iy=Math.floor(fy),tx=fx-ix,ty=fy-iy,sm=v=>v*v*(3-2*v),a=hs(ix*7.1+iy*13.3+sd),b=hs((ix+1)*7.1+iy*13.3+sd),c2=hs(ix*7.1+(iy+1)*13.3+sd),d2=hs((ix+1)*7.1+(iy+1)*13.3+sd);return a+(b-a)*sm(tx)+(c2-a)*sm(ty)+(a-b-c2+d2)*sm(tx)*sm(ty)};
 /* 宇宙：上ほど暗く、下（地球のまわり）ほど明るい紫 */const sp=['#08061a','#0a0820','#0d0a27','#100c2e','#140f35','#17113c','#1b1442','#1f1648'],BY=[0,2,3,1];
 for(let y=0;y<N;y++)for(let x=0;x<N;x++){const t=y/N*7;let k=Math.min(7,Math.floor(t));let col=sp[k];if(k<7&&(t-k)*4>BY[(x%2)+(y%2)*2]+.5)col=sp[k+1];P(x,y,col)}
 /* 星雲のもや */for(let y=0;y<N;y++)for(let x=0;x<N;x++){const d=Math.abs((x*.6-y)+40)/30;if(d<1&&hs(x*3.1+y*7.7)<(1-d)*.3)P(x,y,(x+y)%2?'#3a2470':'#2a1c5a')}
 /* 星 */for(let k=0;k<260;k++){const x=Math.floor(hs(k*2.1)*N),y=Math.floor(hs(k*5.3)*N*.8),b=hs(k*9.7);P(x,y,b>.85?'#ffffff':b>.5?'#c8c8ff':'#8a86c8')}
 for(const[x,y]of[[120,40],[230,200],[140,236],[100,110],[250,60],[60,190],[290,150]]){P(x,y,'#ffffff');P(x-1,y,'#9a96d8');P(x+1,y,'#9a96d8');P(x,y-1,'#9a96d8');P(x,y+1,'#9a96d8')}
 /* 地球（下の真ん中。上の弧だけ見える） */const ex=171,ey=N+70,R=150;
 for(let y=-R-4;y<=R+4;y++)for(let x=-R-4;x<=R+4;x++){const d=Math.hypot(x,y);const X=ex+x,Y=ey+y;if(Y<0||Y>=N||X<0||X>=N)continue;
  if(d>R+1&&d<=R+4){P(X,Y,d<=R+2?'#5ad0ff':d<=R+3?'#3a8ad8':'#2a5aa8');continue}
  if(d>R)continue;if(d>R-1){P(X,Y,'#06122a');continue}
  const nx=x/R,ny=y/R,lit=(nx*.55-ny*.85);/* 右上から光 */
  const land=vn(x+200,y+200,30,1)*1.1+vn(x+200,y+200,12,9)*.55;
  let col=land>.98?(land>1.3?'#c8a060':'#4a9a3a'):'#1f6ab8';
  if(land>.98&&land<1.03)col='#e8d8a0';
  const cl=Math.sin(x*.08+y*.025+vn(x+200,y+200,18,5)*3)+Math.sin(x*.03-y*.1)*.8;if(cl>1.3)col='#f4f8ff';
  if(lit<-.25){col=land>.98?(cl>1.25?'#8a90b8':'#1f4a28'):'#123a70';if(lit<-.55&&(x+y)%2===0)col='#0a1e44'}else if(lit>.8&&(x+y)%3===0)col=cl>1.25?'#ffffff':land>.98?'#7ac85a':'#4a9ae0';
  P(X,Y,col)}
 /* 隕石：右上から地球へ。頭はロゴの右上 */const hx=212,hy=92;const sx=N+20,sy=-30;const dx=hx-sx,dy=hy-sy,L=Math.hypot(dx,dy),ux=dx/L,uy=dy/L,px=-uy,py=ux;
 for(let s=0;s<L+4;s+=.5){const t=s/L,x0=sx+ux*s,y0=sy+uy*s,w=1+t*9;for(let r=-w;r<=w;r+=.5){const a=Math.abs(r)/w;const col=a>.75?'#ff5a2b':a>.45?(t>.7?'#ffd23f':'#ff9a3a'):(t>.8?'#fff6c0':'#ffe46a');if(hs(Math.floor(s)*.7+r)>.08||t>.5)P(x0+px*r,y0+py*r,col)}}
 for(let k=0;k<30;k++){const s=hs(k*3.3)*L*.85,o=(hs(k*1.9)-.5)*20;P(sx+ux*s+px*o,sy+uy*s+py*o,'#ffb040')}
 const MR=11;for(let y=-MR;y<=MR;y++)for(let x=-MR;x<=MR;x++){const q=x*x+y*y;if(q>MR*MR)continue;let col=q>(MR-1)*(MR-1)?'#2a1408':(x-y>8?'#ffd27a':(x-y>1?'#a89a88':(x+y>8&&(x+y)%2?'#4f4236':'#7a6a58')));if(q<(MR-1)*(MR-1)&&hs(x*4.1+y*9.3)>.9)col='#4f4236';P(hx+x,hy+y,col)}
 /* ロゴ（ゲームのタイトルと同じ作り：太いドット文字＋巻物） */
 const W=124,H=44,fs=16,t='ゼツメツ日和',m=document.createElement('canvas');m.width=W;m.height=H;const mg=m.getContext('2d');
 mg.font=fs+'px DotGothic16';mg.textBaseline='top';mg.fillStyle='#fff';const x0=Math.round((W-mg.measureText(t).width)/2),y0=12;mg.fillText(t,x0,y0);
 const md=mg.getImageData(0,0,W,H).data;let M=new Uint8Array(W*H);for(let i=0;i<W*H;i++)M[i]=md[i*4+3]>100?1:0;
 const T=new Uint8Array(W*H);for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=y*W+x;T[i]=M[i]||(x>0&&M[i-1])||(y>0&&M[i-W])?1:0}M=T;
 const ring=A=>{const B=new Uint8Array(W*H);for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(!A[y*W+x])for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){const X=x+dx,Y=y+dy;if(X>=0&&Y>=0&&X<W&&Y<H&&A[Y*W+X])B[y*W+x]=1}return B};
 const O1=ring(M),MO=M.map((v,i)=>v|O1[i]),O2=ring(MO);const LX=171-W/2,LY=128;const put=(x,y,col)=>P(LX+x,LY+y,col);
 for(let y=6;y<H-4;y++)for(let x=6;x<W-6;x++){let c='#f3dfae';if(y===6||y===H-5)c='#4a2a12';else if(y===7)c='#fff4d2';else if(y>=H-7)c='#d8b47a';
   if(x<12||x>W-13){c=(x<9||x>W-10)?'#a8601e':'#c98a3a';if(y===6||y===H-5||x===6||x===W-7)c='#4a2a12'}put(x,y,c)}
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=y*W+x;if(M[i]||O1[i]||O2[i])for(const k of[1,2,3])put(x+k,y+k,'#2a1408')}
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=y*W+x;if(O2[i])put(x,y,'#fff4d2');if(O1[i])put(x,y,'#3a1a08')}
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=y*W+x;if(!M[i])continue;const r=(y-y0)/fs;let c=r<.3?'#ffe46a':r<.55?'#ffc21a':r<.8?'#ff8a1a':'#e0501a';if(y>0&&!M[i-W])c='#fff6c0';put(x,y,c)}
 const o=document.createElement('canvas');o.width=2732;o.height=2732;const q=o.getContext('2d');q.imageSmoothingEnabled=false;q.drawImage(c,-2,-2,N*8,N*8);return o.toDataURL()}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg = await b.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        tmp = ROOT / 'tools' / 'store' / '_splash.html'; tmp.write_text(HTML)
        await pg.goto(tmp.as_uri())
        u = await pg.evaluate(JS); tmp.unlink()
        (ROOT / 'splash.png').write_bytes(base64.b64decode(u.split(',')[1])); print('errors:', errs[:2])
        await b.close()
asyncio.run(main())
