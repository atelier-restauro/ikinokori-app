# 12/27 公開ページの直し：
# A 操作をしぼる（かいと 12/27）：操作はスティックだけ・中心は「ついてくる」だけ・のぞき窓はなし。
#   設定の3つ（操作の方式・のぞき窓・スティックの中心）を消し、チュートリアルの「のぞき窓」の段（2段目）も消す（10段→9段）。
#   セーブに前の設定（なぞる・固定・窓オン）が残っていても使わない。
# B 音：アプリを閉じる・別のアプリやタブに移ったとき、その場で音を止める（いままでは画面を描く処理の中だけで止めていて、
#   裏に回ると描く処理が止まるので音が鳴り続けた）。戻ったら一時停止の画面から「つづける」で戻る。
# 使い方：python3 2026-12-27.py 公開ページ.html 出力.html
import sys, re
s = open(sys.argv[1]).read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a))
    s = s.replace(a, b)
# --- A ---
rep("M.ctrl==='rel'", "false", 4)
rep("M.ctrl!=='rel'", "true", 4)
rep("M.mag!==0", "false", 4)   # 描く所・設定の表示と切りかえ（設定は下で消す）
rep("!M.stickFix", "true", 1)
# 設定の3行を消す
a = s.find('<div class="tog"><span>操作の方式'); b = s.find('<div class="tog"><span>BGM</span>')
assert 0 < a < b and b - a < 1500
s = s[:a] + s[b:]
# チュートリアルの「のぞき窓」の段
rep("{t:'のぞき窓',d:'自分が指の近くに来ると、指の上に観測モニター（のぞき窓）が出て、指で隠れた自分が見える。じゃまなら出さなくてもOK。あとから記録→設定でも変えられる。',choice:1,f:'me',done:()=>true},\n ", "")
# 段の番号を1つずつ前へ（2,4,6,7,9 → 1,3,5,6,8）
ts = re.findall(r"R\.ts===(\d)", s); assert ts == ['2', '4', '6', '7', '9'], ts
s = re.sub(r"R\.ts===(\d)", lambda m: f"R.ts==={int(m.group(1))-1}", s)
# --- B ---
rep("const unlock=()=>{const c=ac();if(c&&c.state==='suspended'&&!susp)c.resume()};",
    "const unlock=()=>{const c=ac();if(c&&c.state==='suspended'&&!susp)c.resume()};"
    "/* 12/27 裏に回ったらその場で止める（描く処理は裏では止まるので待たない） */"
    "const hush=()=>{if(X&&!susp){susp=true;try{X.suspend()}catch(e){}}};"
    "document.addEventListener('visibilitychange',()=>{if(document.hidden)hush()});"
    "addEventListener('pagehide',hush);addEventListener('blur',()=>{if(document.hidden)hush()});"
    "document.addEventListener('pause',hush);")
open(sys.argv[2], 'w').write(s)
print('ok')
