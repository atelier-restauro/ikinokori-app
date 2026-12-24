# game.html から自動テスト用の写し game_test.html を作る（中から関数を呼べる __ev と、早送り用の __fast を足すだけ）
# 使い方：python3 tools/bot/make_test.py game.html 作業フォルダ/game_test.html
import sys
s = open(sys.argv[1]).read()
s = s.replace('function loop(n){', 'function loop(n){if(window.__fast){last=n;requestAnimationFrame(loop);return}', 1)
s = s.replace('requestAnimationFrame(loop);\n}', 'window.__ev=s=>eval(s);requestAnimationFrame(loop);\n}', 1)
assert 'window.__ev' in s and 'window.__fast' in s
open(sys.argv[2], 'w').write(s)
