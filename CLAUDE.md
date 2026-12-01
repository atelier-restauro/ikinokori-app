# イキノコリ！ アプリ版 — 引き継ぎメモ

ゲーム全体の引き継ぎメモ（Claude Docs）：https://claude.ai/artifact/M1sETkR2ydo9xzApTqQKVt
公開ページ（ブラウザ版）：https://claude.ai/artifact/AEeNFzBgjey7HauZcF5oB2

## 守るルール
- 返事は日本語・フランクに。専門用語は言いかえる。
- 公開ページ（ブラウザ版）を書きかえるときは、毎回かいとに確認する。このリポジトリ（アプリ版）は確認なしで更新してよい（11/27 かいと）。
- パスワード・カード番号・鍵の中身はチャットに貼らせない。
- 更新ごとに TestFlight「テストの内容」と Play の `<ja-JP>` リリースノートを出す。
- コミットの最後に Co-Authored-By と Claude-Session の2行。

## 仕組み（Re:Museum と同じ）
- main に push → Codemagic が iOS（TestFlight へ自動で送る）と Android（aab）を自動ビルド。
- *.md・tools/・fonts/ だけの変更ではビルドしない（codemagic.yaml の changeset）。
- アプリID `jp.ikinokori.app`（変えられない）。ホーム画面の名前「イキノコリ！」。縦向きのみ・iPhoneのみ（iPadは不可）。
- iOS の署名は Re:Museum と同じやり方（ビルドのたびに配布用の証明書を作り直す）。App Store Connect の連携 `codemagic` を使う。
- Android の署名は Codemagic の鍵 `upload`（Re:Museum と共用）。versionCode は Codemagic のビルド番号そのまま。

## game.html の作り方
- 公開ページの HTML から `tools/make_app.py` で作る。ゲームそのものを直すときは、公開ページを直す → HTML を取り出す → これを通し直す、の順（アプリ版だけ直さない）。
  - 公開ページの HTML は claude-artifacts の read_file（paths に index.html）で取り出せる。
  - `python3 tools/make_app.py 公開ページ.html game.html`（fontTools と brotli が必要）
- アプリ版でやっていること：フォント（DotGothic16・M PLUS 1p、OFL）を使う文字だけにしぼって中に入れる／縦の画面いっぱい・ノッチよけ（env(safe-area-inset-*)。Android は MainActivity で切り欠きの分だけ下げる）／ランキングを出さず自分のベスト5／「ブラウザ」→「端末」／テスト版の番号（APP_VER）と「感想を送る」（FEEDBACK_URL、空なら出さない）。
- アイコン `icon.png`（1024・ドット絵64マスを16倍）、起動画面 `splash.png`（2732）。どちらもゲームの spr() で描いた。

## 状況
- 11/27：箱（このリポジトリ）を作成。game.html β0.1（2026-11-27 の公開版から）・ビルド設定・アイコン案A（地層と海、右上から隕石が落ちてくる。11/27 かいと決定）・起動画面。
- 11/27 夜：iOS ビルド1が TestFlight で「審査待ち」（外部テスト。グループ「友達テスト」・テスト情報入力済み）。Android はクローズドテストに公開済み（versionCode 2。最初のビルドは MainActivity の型のミスで失敗→直した）。Play のストア掲載・アプリのコンテンツ・レーティングも入力済み。
- 次：iOS の審査が通ったら友達に招待メールが届く（友達は TestFlight アプリを入れておく）。Android は Play Console のクローズドテスト →「テスター」タブの「ウェブで参加」リンクを友達に送る（メールリストに入れた Google アカウントで開く）。
- 11/30：β0.2。オルドビス紀の大絶滅（すべる氷）がきついとかいとの感想→公開ページも同時に更新：氷の膜は8秒で溶ける・足もとねらいの氷 4割→2割・すべる時代の落下物の予告 0.6→0.9秒。iOS の対応バージョン15以上もこのビルドから。
- 11/30：β0.3（公開ページと同時）。地球の大絶滅の特別な動きは白亜紀の地割れだけ（白亜紀は下からの溶岩なし＝dir:'none'・隕石の数は元に戻す）。オルドビス紀・デボン紀・ペルム紀（溶岩だまり→下から溶岩の波）・三畳紀（暗闇なし）は「波＋落下物」。すべる氷は TRAPPIST 夜のふちへ。エンドレスは2回目から4割で特別な動き（氷河期＋すべる氷／温暖化＋暗闇／小惑星＋地割れ／噴火＋沸き出す溶岩）。スティックは完全固定（TU.stickFollow・flipMin を 1e9）。のぞき窓はチュートリアル2段目で出す／出さない（M.mag、0で出さない）＋設定にオン／オフ。チュートリアルは10段。画面上にバナー広告の仮の帯（#adbar・高さ50。M.adfree で消える。アプリでは画面の上に固定）。
- 12/01：β0.4（公開ページと同時）。スティックを調査（Suzy Cube の開発者記事・Unity Joystick Pack など）をもとに調整：全速になる距離 48→30px（円も30px）・速さは遊びを出たら35%から直線（20pxで70%）・遊び 10→8px・中心は30pxを超えたらついてくる（設定「スティックの中心」で固定も選べる M.stickFix）・2回タップのダッシュは250ms・24px以内、1回目は150ms以内の短いタップだけ。切り返しで指を戻す距離は約110→40px。数値は TU の stickFull・stickDead・stickMin・stickFollow。
- 公開ページへの変更は tools/public_edits/ に残す（edit_version に渡した組）。
- （済）次のビルドで入るもの：iOS の対応バージョンを 15 以上に（ITMS-90068、[skip ci] で入れただけ）。iOS 27 SDK は Codemagic の xcode: latest で自動。
- TestFlight の「テストの内容」（β0.1）：チュートリアルの分かりやすさ／白亜紀のきつさ／恐竜・翼竜になれたか／ノッチやバーで隠れないか／音／閉じて開き直してもつづきが残るか。
- 友達テスト：3〜5人・iOS と Android のクローズドテスト。ランキングは試さない。Play で一般公開するには、このアプリで12人以上が14日続けてクローズドテストに参加している必要がある（アプリごと）。
- プライバシーポリシー：https://atelier-restauro.github.io/ikinokori-privacy.html （サイトのリポジトリ直下 ikinokori-privacy.html。11/27。問い合わせは remuseum.m@gmail.com）。広告・課金を入れるときは書きかえる。
- 「感想を送る」のGoogleフォームは、かいとが作ったら FEEDBACK_URL に入れる。

## 気をつけること（テストで見る）
- iOS の localStorage は消えることがある（Re:Museum は Filesystem にも保存して対策した）。テストで消えたら同じ対策を入れる。
- 系統の1枚絵の保存は、アプリでは「長押しで保存」の画面になる。保存できるか確認。
- iPhone のマナーモードでは音が鳴らない。
