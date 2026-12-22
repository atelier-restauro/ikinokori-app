# 12/22 生き物の描き込み（遊ぶ画面の細かい絵＝hd のときだけ）と、大絶滅の光を時代の色に
DET=r"""  if(K>1){/* 描き込み：形ごとの模様と細部 */const on=(x,y,c,fm)=>{x=Math.round(x)+O;y=Math.round(y)+O;if(x>=0&&y>=0&&x<D&&y<D&&g[y*D+x]===(fm===undefined?2:fm))g[y*D+x]=c};
    if(f==='fish'&&!m){for(let j=-u;j<=u;j++)for(let i=-2*u;i<=u;i++){const J=Math.round(j),I=Math.round(i);if(((J%4)+4)%4===0&&(((I+((((J/4)|0)&1)?2:0))%4)+4)%4===0)on(I,J,3)}
      for(let j=-.45*u;j<=.35*u;j++)on(.3*u+Math.abs(j)*.25,j,3);for(const a of[-.45,0,.45])for(let s=0;s<1;s+=.07)on(-.8*u-s*.7*u,a*s*u+w*s*.5,3)}
    if(m==='trilo'){for(let i=-u;i<.35*u;i++)for(let j=-.13*u;j<=.13*u;j++){const c=(Math.round(i)&1)?4:0;if(c){on(i,j,4,2);on(i,j,4,3)}}for(const sg of[-1,1])for(let s=0;s<1;s+=.1)set(.35*u-s*.8*u,sg*(.52*u+s*.28*u),1)}
    if(m==='armor'){for(let j=-.7*u;j<.6*u;j++)on(.2*u,j,1,3);for(let i=.25*u;i<.9*u;i+=3)on(i,-.35*u,4,3)}
    if(f==='dino'){for(let k=0;k<3;k++)for(let s=0;s<1;s+=.1)on(-.65*u+k*.32*u+s*.12*u,-.6*u+s*.4*u,3);for(const fx of[-.4*u+(fr>0?0:1),.1*u+(fr>0?1:0)]){set(fx-1,1.05*u,5);set(fx+.35*u,1.05*u,5)}on(.95*u,-.8*u,1)}
    if((f==='rept'||f==='syn')&&m!=='snout'){const st=Math.max(3,.28*u);for(let i=-.6*u;i<.55*u;i+=st)for(let j=-.3*u;j<.05*u;j+=st){on(i,j,3);on(i+1,j,3);on(i,j+1,3)}}
    if(f==='mamm'){for(let j=-u;j<.15*u;j++)for(let i=-u;i<1.1*u;i++){const I=Math.round(i),J=Math.round(j);if(hash(I*12.9+J*78.2)<.16)on(I,J,4);else if(hash(I*5.1+J*3.7)<.06)on(I,J,3)}set(1.1*u,-.3*u,1);set(1.1*u-1,-.3*u,1)}
    if(f==='amph'){for(let k=0;k<7;k++){const i=(hash(k*3.3+u)-.5)*1.5*u,j=(hash(k*7.1+u)-.65)*.7*u;on(i,j,3);on(i+1,j,3);on(i,j+1,3);on(i+1,j+1,3)}}
    if(f==='bird'){for(let i=-.55*u;i<.35*u;i+=2)for(let j=-.45*u;j<.45*u;j++)on(i,j,2,3);for(let i=-1.25*u;i<-.6*u;i+=2)for(let j=-.5*u;j<.25*u;j++)on(i,j,2,3)}
    if(f==='ptero'){const ty=fr>0?-1.7*u:1.3*u;for(let s=0;s<1;s+=.05)on(-.2*u-.5*u*s,ty*s,4,3)}
    if(m==='claws'){for(let i=-1.1*u;i<.3*u;i+=2)on(i,-.15*u,4,2)}
  }
"""
E=[
("  if(m==='spike'){for(let x=-.7*u;",DET+"  if(m==='spike'){for(let x=-.7*u;"),
("cx.fillStyle='rgba(255,246,220,'+(FLASH*.85).toFixed(3)+')';","const fc=mix((ERAS[R.era]||ERAS[0]).hz,'#ffffff',.35);/* 光の色は時代の災厄の色から */cx.fillStyle='rgba('+fc.join(',')+','+(FLASH*.85).toFixed(3)+')';"),
]
