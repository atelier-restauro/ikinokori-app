# 自動テストプレイ（12/24）
ロボットがゲームの時間を早送りして遊び、エラー・画面・時代ごとの難しさを集める。公開しない道具。

    mkdir -p /home/claude/bot && cp tools/bot/*.py /home/claude/bot/
    python3 tools/bot/make_test.py game.html /home/claude/bot/game_test.html
    cd /home/claude/bot
    SHOTS=0 python3 bot.py 80 stats      # 80系統ぶん、画像なし（約6分）
    python3 analyze.py stats             # 時代ごとの表
    python3 bot.py 3 shots               # 画像つき（時代の始め・大絶滅の途中・選ぶ画面・記録）
    START="startWin('mars')" python3 bot.py 5 mars   # 観測窓（mars eur tit ven tra）
    mkdir -p se && python3 se.py           # iPhone SE・mini の大きさで主な画面（se/ に出る）

- ロボットの強さ：PR（敵をよけ始める距離, 75）・PW（よける強さ, 3）。PR=100 PW=7 の「慎重」はかえって弱い。
- ロボットは大絶滅の安全な向きを知っているので、大絶滅の難しさは人より甘く出る。成長中の死に方と時代どうしの比べに使う。
