# 12/24 公開ページの直し（かいと OK）：
# ④ 下の札：左（成長・生きのびろ）の文字を折り返さない。右（体の型・系統）は長いと「・」のところで2行に分かれ、幅を半分までにする。
# ⑤ 子ども選びのカード：名前は「・」のところでだけ折れる（言葉の途中で折れない）。
# 使い方：python3 2026-12-24.py 公開ページ.html 出力.html
import sys
s = open(sys.argv[1]).read()
E = [
 # 右の札：体の型と系統を別々のかたまりに
 ("$('#route').innerHTML=`<i style=\"background:${ROUTES[rt]}\"></i>${R.T?FORMS[R.T.form].n+'・':''}${rt}${R.T&&P.shell?` 殻${P.shell}`:''}`;",
  "$('#route').innerHTML=`<i style=\"background:${ROUTES[rt]}\"></i>${R.T?`<span class=\"nw\">${FORMS[R.T.form].n}・</span>`:''}<span class=\"nw\">${rt}${R.T&&P.shell?` 殻${P.shell}`:''}</span>`;"),
 # 子ども選びの名前
 ("<b style=\"color:${ROUTES[route(k)]}\">${FORMS[k.form].n}・${route(k)}</b>",
  "<b style=\"color:${ROUTES[route(k)]}\"><span class=\"nw\">${FORMS[k.form].n}・</span><span class=\"nw\">${route(k)}</span></b>"),
]
for a, b in E:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
CSS = """<style>/* 12/24 下の札と子どもカードの折り返し */
.nw,.kid b span.nw{white-space:nowrap!important;display:inline-block!important;font-size:inherit!important;color:inherit!important}
#mtxt{display:block;white-space:nowrap;overflow:hidden}
.ctrl{grid-template-columns:minmax(0,1fr) fit-content(47%)!important}.route{white-space:normal!important;text-align:left}
@media(max-width:400px){.meter{font-size:12px!important}.route{font-size:14px!important}.kid b{font-size:15px!important}}
</style>
"""
assert s.count('</head>') == 1
s = s.replace('</head>', CSS + '</head>')
open(sys.argv[2], 'w').write(s)
print('ok')
