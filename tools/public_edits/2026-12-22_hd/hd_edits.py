# 12/22 生き物と地面を細かく（DPX＝描く細かさの倍率）（見た目だけ2倍の細かさ。遊びの計算は今のまま）
E=[
("let LW=150;","let LW=150;const DPX=2;/* 見た目だけ DPX 倍の細かさで描く（位置や当たり判定は今までの単位のまま） */"),
# 描く紙を DPX 倍に。描く命令は今までの単位のまま（lx を DPX 倍に拡大して描く）
("lo.width=LW;lo.height=LH;tcv.width=LW;tcv.height=LH;","lo.width=LW*DPX;lo.height=LH*DPX;lx.setTransform(DPX,0,0,DPX,0,0);lx.imageSmoothingEnabled=false;tcv.width=LW*DPX;tcv.height=LH*DPX;"),
("lx.drawImage(tcv,0,0);","lx.drawImage(tcv,0,0,LW,LH);"),
("cx.drawImage(lo,x0,y0,x1-x0,y1-y0,","cx.drawImage(lo,x0*DPX,y0*DPX,(x1-x0)*DPX,(y1-y0)*DPX,"),
# 生き物：遊ぶ画面では DPX 倍の細かさで作り、半分の大きさで置く
("const u=Math.max(3,Math.round(o.r)),key=[o.f,u,","const K=o.hd?DPX:1,u=Math.max(3,Math.round(o.r))*K,key=[o.f,u,K,"),
("const out=new Uint8Array(g);",
 """if(K>1){/* 光と影：上のふちを明るく、下のほうを暗く（下の帯は市松で混ぜる） */
    for(let x=0;x<D;x++){let t0=-1,b0=-1;for(let y=0;y<D;y++)if(g[y*D+x]){if(t0<0)t0=y;b0=y}if(t0<0||b0-t0<3)continue;
      for(let y=t0;y<=b0;y++){const i=y*D+x;if(g[i]!==2)continue;const r=(y-t0)/(b0-t0);
        if(y===t0||(y>0&&!g[i-D]))g[i]=4;else if(r>.8)g[i]=3;else if(r>.6&&(x+y)%2===0)g[i]=3}}}
  const out=new Uint8Array(g);"""),
("  const so=(x,y,c)=>{x=Math.round(x)+O;y=Math.round(y)+O;if(x>=0&&y>=0&&x<D&&y<D)out[y*D+x]=c};\n  const ex=Math.round(eye[0]),ey=Math.round(eye[1]),es=u>=7?2:1;",
 "  if(K>1){/* ふちどりを太く（2段） */const o2=new Uint8Array(out);for(let y=0;y<D;y++)for(let x=0;x<D;x++){const i=y*D+x;if(o2[i])continue;if((x>0&&o2[i-1]===1&&!g[i-1])||(x<D-1&&o2[i+1]===1&&!g[i+1])||(y>0&&o2[i-D]===1&&!g[i-D])||(y<D-1&&o2[i+D]===1&&!g[i+D]))out[i]=1}}\n  const so=(x,y,c)=>{x=Math.round(x)+O;y=Math.round(y)+O;if(x>=0&&y>=0&&x<D&&y<D)out[y*D+x]=c};\n  const ex=Math.round(eye[0]),ey=Math.round(eye[1]),es=(u/K>=7?2:1)*K;"),
("c.putImageData(im,0,0);if(SC.size>1600)SC.clear();SC.set(key,cvs);return cvs;","c.putImageData(im,0,0);cvs.hd=K;if(SC.size>1600)SC.clear();SC.set(key,cvs);return cvs;"),
("function blit(c,s,x,y,left){const O=s.width>>1;x=Math.round(x);y=Math.round(y);if(left){c.save();c.translate(x,0);c.scale(-1,1);c.drawImage(s,-O,y-O);c.restore()}else c.drawImage(s,x-O,y-O)}",
 "function blit(c,s,x,y,left){const k=s.hd||1,O=(s.width>>1)/k,w=s.width/k,h=s.height/k;x=Math.round(x*k)/k;y=Math.round(y*k)/k;if(left){c.save();c.translate(x,0);c.scale(-1,1);c.drawImage(s,-O,y-O,w,h);c.restore()}else c.drawImage(s,x-O,y-O,w,h)}"),
("const pspr=(T,ex,fr)=>spr({f:T.form,","const pspr=(T,ex,fr)=>spr({hd:1,f:T.form,"),
("const s=spr({f:'fish',m:'trilo',r:5,c:'#efe3c4'});blit(lx","const s=spr({hd:1,f:'fish',m:'trilo',r:5,c:'#efe3c4'});blit(lx"),
("blit(lx,spr({f:s2.f,","blit(lx,spr({hd:1,f:s2.f,"),
("blit(lx,spr({f:FORMS[R.T.form].fly","blit(lx,spr({hd:1,f:FORMS[R.T.form].fly"),
# 地面：DPX 倍の細かさで塗る（水は波の線、陸は砂のすじ）
("""  const p=e.pal,img=tx.createImageData(LW,LH),dat=img.data;
  for(let y=0;y<LH;y++)for(let x=0;x<LW;x++){
    const z=zoneAt(x,y),h=hash(x*7.3+y*13.1);let c;
    if(z==='water')c=h<.06?p.wl:h>.95?p.wd:p.w;else c=h<.08?p.ll:h>.92?p.ld:p.l;
    if(z==='land'&&zoneAt(x,y-1)==='water'||z==='land'&&zoneAt(x,y+1)==='water'||z==='land'&&zoneAt(x-1,y)==='water'||z==='land'&&zoneAt(x+1,y)==='water')c=p.ll;
    if(x<6||x>=LW-6){const k=Math.floor(y/5);c=e.wall[hash(k+(x<6?0:99))<.5?0:1]}
    const v=rgb(c),i=(y*LW+x)*4;dat[i]=v[0];dat[i+1]=v[1];dat[i+2]=v[2];dat[i+3]=255;
  }
  tx.putImageData(img,0,0);""",
"""  const p=e.pal,GR=(v=>v[1]>v[0]+10)(rgb(e.pal.l)),LWH=LW*DPX,img=tx.createImageData(LWH,LH*DPX),dat=img.data,PC={};const pc=c=>PC[c]||(PC[c]=rgb(c));
  for(let y=0;y<LH*DPX;y++)for(let x=0;x<LWH;x++){
    const X=x/DPX,Y=y/DPX,z=zoneAt(X,Y),h=hash(x*7.3+y*13.1);let c;
    if(z==='water'){c=h<.04?p.wl:h>.965?p.wd:p.w;const wv=hash(Math.floor(x/11)*3.1+Math.floor(y/7)*9.7);if(y%7===0&&wv<.22&&(x%11)<7)c=p.wl;else if(y%7===1&&wv<.22&&(x%11)>1&&(x%11)<6)c=p.wd}
    else{c=h<.05?p.ll:h>.94?p.ld:p.l;if(!GR){const s=Math.sin(x*.21+y*.62+Math.sin(x*.05+y*.02)*3);if(s>.95&&hash(Math.floor(x/9)*5.3+Math.floor(y/6)*2.7)<.45)c=p.ld;else if(s<-.97&&hash(Math.floor(x/9)*1.3+Math.floor(y/6)*7.1)<.4)c=p.ll}}
    if(z==='land'&&(zoneAt(X,Y-1)==='water'||zoneAt(X,Y+1)==='water'||zoneAt(X-1,Y)==='water'||zoneAt(X+1,Y)==='water'))c=(zoneAt(X,Y-.5)==='water'||zoneAt(X,Y+.5)==='water'||zoneAt(X-.5,Y)==='water'||zoneAt(X+.5,Y)==='water')?'#fff4d2':p.ll;
    if(X<6||X>=LW-6){const k=Math.floor(Y/5),lt=X<6;c=e.wall[hash(k+(lt?0:99))<.5?0:1];if(y%(5*DPX)===0)c=mix(c,'#000000',.35).reduce((a,v)=>a+v.toString(16).padStart(2,'0'),'#');else if((lt?x===6*DPX-1:x===(LW-6)*DPX))c='#1e0f05'}
    const v=pc(c),i=(y*LWH+x)*4;dat[i]=v[0];dat[i+1]=v[1];dat[i+2]=v[2];dat[i+3]=255;
  }
  tx.putImageData(img,0,0);
  if(GR){/* 草地：草の株をちらす */tx.setTransform(1,0,0,1,0,0);for(let cy=0;cy<LH*DPX;cy+=9)for(let cx2=6*DPX;cx2<(LW-6)*DPX;cx2+=9){const hh=hash(cx2*1.7+cy*3.3);if(hh>.42)continue;const x=cx2+Math.floor(hash(cx2+cy*.7)*7),y=cy+Math.floor(hash(cx2*.3+cy)*7);if(zoneAt(x/DPX,y/DPX)!=='land')continue;
    tx.fillStyle=p.ld;tx.fillRect(x,y,1,2);tx.fillRect(x-1,y-1,1,2);tx.fillRect(x+1,y-1,1,2);tx.fillRect(x-2,y-2,1,1);tx.fillRect(x+2,y-2,1,1);tx.fillStyle=p.ll;tx.fillRect(x,y-1,1,1);if(hh<.12){tx.fillStyle='#fff6c0';tx.fillRect(x,y-2,1,1)}}}
  tx.setTransform(DPX,0,0,DPX,0,0);"""),
# 岩：DPX 倍の細かさで、ふちどり・光・影・小さなひび
("const RK=e.rk||['#2a1a0e','#b8aa98','#857868'];for(const r of MAP.rocks){const X=r.x*LW,Y=r.y*LH;for(let j=-r.r;j<=r.r;j++)for(let i=-r.r;i<=r.r;i++){const q=(i*i)/(r.r*r.r)+(j*j)/(r.r*r.r*.6);if(q<=1){tx.fillStyle=q>.75?RK[0]:(i+j<-r.r*.4)?RK[1]:RK[2];tx.fillRect(X+i|0,Y+j|0,1,1)}}",
 "const RK=e.rk||['#2a1a0e','#b8aa98','#857868'];for(const r of MAP.rocks){const X=r.x*LW,Y=r.y*LH,rr=r.r*DPX;tx.setTransform(1,0,0,1,0,0);tx.fillStyle='#00000040';for(let j=-rr*.5;j<=rr*.8;j++)for(let i=-rr;i<=rr;i++){if((i*i)/(rr*rr)+(j*j)/(rr*rr*.3)<=1)tx.fillRect(X*DPX+i+3|0,Y*DPX+rr*.55+j|0,1,1)}\n    for(let j=-rr;j<=rr;j++)for(let i=-rr;i<=rr;i++){const q=(i*i)/(rr*rr)+(j*j)/(rr*rr*.6);if(q<=1){let c=q>.82?RK[0]:(i+j<-rr*.45)?RK[1]:RK[2];if(q<=.82&&i+j>rr*.5&&(i+j)%2===0)c=RK[0];if(q<=.82&&q>.6&&i+j<-rr*.2&&(i^j)&1)c=RK[1];if(Math.abs(i-j*.6-rr*.15)<.6&&q<.5)c=RK[0];tx.fillStyle=c;tx.fillRect(X*DPX+i|0,Y*DPX+j|0,1,1)}}tx.setTransform(DPX,0,0,DPX,0,0);"),
]

E.append(("for(const tr of MAP.trees){const X=tr.x*LW|0,Y=tr.y*LH|0;tx.fillStyle='#4a3020';tx.fillRect(X-1,Y-2,3,8);for(let j=-9;j<=3;j++)for(let i=-7;i<=7;i++){const q=(i*i)/49+((j+3)*(j+3))/42;if(q<=1){tx.fillStyle=q>.8?'#1f3a1a':(i+j<-5)?'#5f9a4a':'#2f5a2a';tx.fillRect(X+i,Y-6+j,1,1)}}}",
 "tx.setTransform(1,0,0,1,0,0);for(const tr of MAP.trees){const X=(tr.x*LW|0)*DPX,Y=(tr.y*LH|0)*DPX;tx.fillStyle='#00000038';for(let j=-3;j<=3;j++)for(let i=-14;i<=14;i++)if((i*i)/196+(j*j)/9<=1)tx.fillRect(X+i+3,Y+12+j,1,1);"
 +"for(let j=-4;j<16;j++)for(let i=-3;i<=3;i++){tx.fillStyle=Math.abs(i)===3?'#1e0f05':i<0?'#7a5030':i===0?'#5a3820':'#3a2410';tx.fillRect(X+i,Y+j,1,1)}"
 +"for(let j=-20;j<=8;j++)for(let i=-15;i<=15;i++){const q=(i*i)/225+((j+6)*(j+6))/196;if(q>1)continue;let c=q>.86?'#132a10':(i+j<-14)?'#6fae52':(i+j<-4)?'#3f7a32':'#2a5a24';if(q<=.86&&i+j>8&&(i+j)%2===0)c='#1f4a1a';if(q<=.86&&hash(i*3.1+j*7.3+X)>.93)c='#8fce6a';tx.fillStyle=c;tx.fillRect(X+i,Y-12+j,1,1)}}tx.setTransform(DPX,0,0,DPX,0,0);"))
# 生き物の足もとに小さな影
E.append(("function blit(c,s,x,y,left){const k=s.hd||1,","function blit(c,s,x,y,left){if(s.hd>1&&c===lx){const hw=Math.max(2,s.width/(s.hd*5)),yy=Math.round((y+s.height/(s.hd*5))*2)/2;c.fillStyle='#00000030';c.fillRect(Math.round(x-hw),yy,Math.round(hw*2),1);c.fillRect(Math.round(x-hw*.6),yy+.5,Math.round(hw*1.2),.5)}const k=s.hd||1,"))
