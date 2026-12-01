# 12/01 スティックの調整（調査レポートの1〜4）
# 全速になる距離 48→30px（見た目の円も30）・速さは「遊びを出たら35%から直線」・遊び 10→8px
# 中心は30pxより離れたら指についてくる（設定で「固定」も選べる M.stickFix）・2回タップのダッシュを厳しく（250ms・24px・1回目は150ms以内の短いタップ）
E=[
("stickFollow:1e9,flipMin:1e9,","stickFollow:30,flipMin:1e9,stickFull:30,stickDead:8,stickMin:.35,"),
("if(d>10){P.joyK=Math.pow(Math.min(1,(d-10)/38),1.5);","if(d>TU.stickDead){P.joyK=Math.min(1,TU.stickMin+(1-TU.stickMin)*(d-TU.stickDead)/(TU.stickFull-TU.stickDead));"),
("if(d>TU.stickFollow)","if(d>TU.stickFollow&&!M.stickFix)"),
("k=Math.min(d,44);","k=Math.min(d,TU.stickFull);"),
("cx.arc(ox,oy,44,0,7);","cx.arc(ox,oy,TU.stickFull,0,7);"),
("cx.arc(ox+vx/d*k,oy+vy/d*k,20,0,7)","cx.arc(ox+vx/d*k,oy+vy/d*k,14,0,7)"),
("cx.arc(ox+vx/d*k,oy+vy/d*k,16,0,7)","cx.arc(ox+vx/d*k,oy+vy/d*k,11,0,7)"),
("if(lastTap&&now-lastTap.t<320&&Math.hypot(e.clientX-lastTap.x,e.clientY-lastTap.y)<36){dashGo(P.fx||1,P.fy||0);lastTap=null}else lastTap={t:now,x:e.clientX,y:e.clientY}",
 "if(lastTap&&now-lastTap.t<250&&Math.hypot(e.clientX-lastTap.x,e.clientY-lastTap.y)<24){dashGo(P.fx||1,P.fy||0)}lastTap=null"),
("drag={x:e.clientX,y:e.clientY,ox:e.clientX,oy:e.clientY,t0:performance.now(),","drag={x:e.clientX,y:e.clientY,ox:e.clientX,oy:e.clientY,sx:e.clientX,sy:e.clientY,t0:performance.now(),"),
("const up=()=>{if(!drag)return;","const up=()=>{if(!drag)return;{/* 2回タップのダッシュ：1回目は150ms以内・ほぼ動かない短いタップだけ数える */const now=performance.now();lastTap=now-drag.t0<150&&Math.hypot(drag.x-drag.sx,drag.y-drag.sy)<12?{t:now,x:drag.sx,y:drag.sy}:null}"),
("if(e.target.closest('[data-mag]'))","if(e.target.closest('[data-sfix]')){M.stickFix=M.stickFix?0:1;save();renderAdTog();return}if(e.target.closest('[data-mag]'))"),
('<button data-mag="1" class="${M.mag!==0?\'on\':\'\'}">${M.mag!==0?\'オン\':\'オフ\'}</button></div>',
 '<button data-mag="1" class="${M.mag!==0?\'on\':\'\'}">${M.mag!==0?\'オン\':\'オフ\'}</button></div><div class="tog"><span>スティックの中心<br><small style="color:var(--mut)">${M.stickFix?\'固定：指を離すまで、さわった場所から動かない\':\'ついてくる：指が円の外に出ると、中心も指についてくる（切り返しが楽）\'}</small></span><button data-sfix="1" class="on">${M.stickFix?\'固定\':\'ついてくる\'}</button></div>'),
]
