import sys
exec(open('tools/public_edits/2026-12-22_hd/hd_edits.py',encoding='utf-8').read())
h=open(sys.argv[1],encoding='utf-8').read()
for a,b in E:
    n=h.count(a)
    assert n>=1,(a[:70],n)
    h=h.replace(a,b)
open(sys.argv[2],'w',encoding='utf-8').write(h)
print('ok',len(E))
