<script>/* 12/22 見た目：ボタンやパネルの枠をドットで描く（羊皮紙・オレンジ・灰色・濃い木）＋タイトルのロゴ */
(()=>{const R=h=>[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)];
const px=(W,H,draw,s)=>{const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d'),id=g.createImageData(W,H),d=id.data;
  draw((x,y,col)=>{if(x<0||y<0||x>=W||y>=H||!col)return;const i=(y*W+x)*4,v=R(col);d[i]=v[0];d[i+1]=v[1];d[i+2]=v[2];d[i+3]=255},W,H);g.putImageData(id,0,0);
  const o=document.createElement('canvas');o.width=W*s;o.height=H*s;const q=o.getContext('2d');q.imageSmoothingEnabled=false;q.drawImage(c,0,0,W*s,H*s);return o.toDataURL()};
const panel=(f,sh,hi,ol)=>px(16,16,(put,W,H)=>{for(let y=0;y<H;y++)for(let x=0;x<W;x++){const cx=x<2||x>W-3,cy=y<2||y>H-3,inner=(x===1||x===W-2)&&(y===1||y===H-2);
  if(cx&&cy&&!inner)continue;let c=f;if(x===0||y===0||x===W-1||y===H-1||inner)c=ol;else if(y===1||x===1)c=hi;else if(y>=H-3||x>=W-3)c=sh;put(x,y,c)}},2);
const S=document.documentElement.style,u=v=>`url(${v})`;
S.setProperty('--pz1',u(panel('#f3dfae','#c99a5a','#fff4d2','#4a2a12')));
S.setProperty('--pz2',u(panel('#f0a040','#b0621e','#ffd27a','#4a2a12')));
S.setProperty('--pz3',u(panel('#7a6a58','#4f4236','#9a8a76','#2a1a0e')));
S.setProperty('--pz4',u(panel('#6a3e1c','#4a2810','#8a5a2c','#1e0f05')));
function logo(){const W=124,H=44,fs=16,t='ゼツメツ日和',m=document.createElement('canvas');m.width=W;m.height=H;const mg=m.getContext('2d');
  mg.font=fs+'px DotGothic16';mg.textBaseline='top';mg.fillStyle='#fff';const x0=Math.round((W-mg.measureText(t).width)/2),y0=12;mg.fillText(t,x0,y0);
  const md=mg.getImageData(0,0,W,H).data;let M=new Uint8Array(W*H);for(let i=0;i<W*H;i++)M[i]=md[i*4+3]>100?1:0;
  const T=new Uint8Array(W*H);for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=y*W+x;T[i]=M[i]||(x>0&&M[i-1])||(y>0&&M[i-W])?1:0}M=T;
  const ring=A=>{const B=new Uint8Array(W*H);for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(!A[y*W+x])for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){const X=x+dx,Y=y+dy;if(X>=0&&Y>=0&&X<W&&Y<H&&A[Y*W+X])B[y*W+x]=1}return B};
  const O1=ring(M),MO=M.map((v,i)=>v|O1[i]),O2=ring(MO);
  return px(W,H,put=>{for(let y=6;y<H-4;y++)for(let x=6;x<W-6;x++){let c='#f3dfae';if(y===6||y===H-5)c='#4a2a12';else if(y===7)c='#fff4d2';else if(y>=H-7)c='#d8b47a';
      if(x<12||x>W-13){c=(x<9||x>W-10)?'#a8601e':'#c98a3a';if(y===6||y===H-5||x===6||x===W-7)c='#4a2a12'}put(x,y,c)}
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=y*W+x;if(M[i]||O1[i]||O2[i])for(const k of[1,2,3])put(x+k,y+k,'#2a1408')}
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=y*W+x;if(O2[i])put(x,y,'#fff4d2');if(O1[i])put(x,y,'#3a1a08')}
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=y*W+x;if(!M[i])continue;const r=(y-y0)/fs;let c=r<.3?'#ffe46a':r<.55?'#ffc21a':r<.8?'#ff8a1a':'#e0501a';if(y>0&&!M[i-W])c='#fff6c0';put(x,y,c)}},1)}
const set=()=>{try{window.LOGO=logo();document.querySelectorAll('img.logo').forEach(e=>e.src=window.LOGO)}catch(e){}};
try{document.fonts.load('16px DotGothic16').then(set,set)}catch(e){set()}})();
</script>
