import sys
src,dst=sys.argv[1],sys.argv[2]
h=open(src,encoding='utf-8').read()
css=open('tools/public_edits/2026-12-22_theme/theme.css',encoding='utf-8').read()
js=open('tools/public_edits/2026-12-22_theme/theme.js',encoding='utf-8').read()
E=[
("</style>", css+"</style>"),
("</main>\n<script>\n{", "</main>\n"+js+"<script>\n{"),
("ov.innerHTML=`<h2>何度絶滅しても、生命はまた始まる。</h2><div class=\"modes\">",
 "ov.innerHTML=`<div class=\"logowrap\"><img class=\"logo\" alt=\"ゼツメツ日和\" src=\"${window.LOGO||'data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=='}\"><div class=\"logosub\">何度でも進化する、ドット絵サバイバル</div></div><h2>何度絶滅しても、生命はまた始まる。</h2><div class=\"modes\">"),
]
for a,b in E:
    assert h.count(a)==1,(a[:60],h.count(a))
    h=h.replace(a,b)
open(dst,'w',encoding='utf-8').write(h)
