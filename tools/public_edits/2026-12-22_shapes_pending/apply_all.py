import sys
src,dst=sys.argv[1],sys.argv[2]
exec(open('tools/public_edits/2026-12-22_shapes_pending/sp_edits.py',encoding='utf-8').read())
h=open(src,encoding='utf-8').read()
for a,b in E:
    n=h.count(a);assert n==1,(a[:60],n);h=h.replace(a,b)
# 形の置きかえ（恐竜は上で新しくなったものをそのまま使う）
H=h;exec(open('tools/public_edits/2026-12-22_shapes_pending/shapes.py',encoding='utf-8').read().replace("H=open('/home/claude/work/public.html',encoding='utf-8').read()",""))
assert h.count(OLD_REGION)==1 and h.count(OLD_TRILO)==1
h=h.replace(OLD_REGION,NEW_REGION).replace(OLD_TRILO,NEW_TRILO)
if len(sys.argv)>3:h=h.replace("function blit(c,s,x,y,left){","window.__spr=spr;window.__SP=SP;function blit(c,s,x,y,left){",1)
open(dst,'w',encoding='utf-8').write(h);print('ok')
