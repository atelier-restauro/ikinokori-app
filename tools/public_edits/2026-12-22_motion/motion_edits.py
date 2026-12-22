# 12/22 動き：生き物のゆらゆら・食べたときのポン・大絶滅の瞬間の光と揺れ・画面とボタンの動き
E=[
("P.happy=.4;burst(e.x,e.y,'#fff3dc',5);","P.happy=.4;P.pop=.2;burst(e.x,e.y,'#fff3dc',5);burst(e.x,e.y,'#ffd23f',3);"),
("P.happy=Math.max(0,P.happy-dt);","P.happy=Math.max(0,P.happy-dt);P.pop=Math.max(0,(P.pop||0)-dt);"),
("blit(lx,pspr(R.T,P.happy>0||P.fzT>0?1:P.scared?2:0,fr),P.x,P.y,P.left);","blit(lx,pspr(R.T,P.happy>0||P.fzT>0?1:P.scared?2:0,fr),P.x,P.y,P.left,1+Math.sin(Math.min(1,(P.pop||0)/.2)*Math.PI)*.35);"),
("const k=s.hd||1,O=(s.width>>1)/k,w=s.width/k,h=s.height/k;x=Math.round(x*k)/k;y=Math.round(y*k)/k;",
 "const k=s.hd||1,sc=arguments[5]||1,O=(s.width>>1)/k*sc,w=s.width/k*sc,h=s.height/k*sc;if(k>1&&c===lx)y+=Math.sin(t*7+x*.9+y*.3)*.5;/* ゆらゆら（半ドット） */x=Math.round(x*k)/k;y=Math.round(y*k)/k;"),
("let ents=[],parts=[],floats=[],","let FLASH=0;let ents=[],parts=[],floats=[],"),
("state=R.miniEv?'event':'play';if(R.miniEv){","state=R.miniEv?'event':'play';if(R.miniEv){FLASH=1;shake=Math.max(shake,14);/* 大絶滅が始まる瞬間 */"),
("cx.imageSmoothingEnabled=false;cx.drawImage(lo,sx,sy,LW*S,LH*S);\n  if(drag","cx.imageSmoothingEnabled=false;cx.drawImage(lo,sx,sy,LW*S,LH*S);\n  if(FLASH>0){/* 大絶滅が来た瞬間の光 */cx.fillStyle='rgba(255,246,220,'+(FLASH*.85).toFixed(3)+')';cx.fillRect(0,0,W,H);FLASH=Math.max(0,FLASH-.035)}\n  if(drag"),
("</style>","""/* 12/22 動き：パネルとメニューが下からすっと出る・ロゴがふわふわ・押すとぷにっと沈む */
@keyframes zpin{from{transform:translateY(18px);opacity:0}to{transform:none;opacity:1}}
@keyframes zbob{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}
.panel.on{animation:zpin .22s ease-out}
.ov.on .modes,.ov.on .kids,.ov.on>p,.ov.on>h2{animation:zpin .28s ease-out backwards}
.ov.on .menu{animation:zpin .3s .06s ease-out backwards}
.logo{animation:zbob 2.4s steps(6) infinite}
.go:active,.menu button:active,.kid:active,.mini:active,.back:active,.tabs button:active{transform:translateY(3px) scale(.97)!important}
@media(prefers-reduced-motion:reduce){.panel.on,.ov.on .modes,.ov.on .kids,.ov.on>p,.ov.on>h2,.ov.on .menu,.logo{animation:none}}
</style>"""),
]
