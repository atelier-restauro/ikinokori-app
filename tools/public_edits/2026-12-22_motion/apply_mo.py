import sys
exec(open('tools/public_edits/2026-12-22_motion/motion_edits.py',encoding='utf-8').read())
h=open(sys.argv[1],encoding='utf-8').read()
for a,b in E:
    n=h.count(a);assert n==1,(a[:70],n);h=h.replace(a,b)
if len(sys.argv)>3:  # テスト用：外から呼べる口
    h=h.replace("function flt(x,y,txt,c){","window.__pop=()=>{P.pop=.2;P.happy=.4;burst(P.x,P.y,'#fff3dc',5);burst(P.x,P.y,'#ffd23f',3)};window.__ev=()=>startEvent();function flt(x,y,txt,c){",1)
open(sys.argv[2],'w',encoding='utf-8').write(h);print('ok')
