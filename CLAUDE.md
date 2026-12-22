# ゼツメツ日和（旧イキノコリ！）アプリ版 — 引き継ぎメモ

ゲーム全体の引き継ぎメモ（Claude Docs）：https://claude.ai/artifact/M1sETkR2ydo9xzApTqQKVt
公開ページ（ブラウザ版）：https://claude.ai/artifact/AEeNFzBgjey7HauZcF5oB2

## 守るルール
- 返事は日本語・フランクに。専門用語は言いかえる。
- 公開ページ（ブラウザ版）を書きかえるときは、毎回かいとに確認する。このリポジトリ（アプリ版）は確認なしで更新してよい（11/27 かいと）。
- パスワード・カード番号・鍵の中身はチャットに貼らせない。
- 更新ごとに TestFlight「テストの内容」と Play の `<ja-JP>` リリースノートを出す。
- コミットの最後に Co-Authored-By と Claude-Session の2行。

## 仕組み（Re:Museum と同じ）
- ビルドは**手動**（12/05 かいと決定）。push してもビルドは始まらない（Codemagic の自動の知らせがこのリポジトリではつながっていない）。push したら、かいとが Codemagic で「Start new build」→ Android と iOS TestFlight。iOS はできると TestFlight に自動で送られ、Apple の審査にも自動で出る。Android の aab はかいとが Play のクローズドテストへ手で入れる。
- *.md・tools/・fonts/ だけの変更ではビルドしない（codemagic.yaml の changeset）。
- アプリID `jp.ikinokori.app`（変えられない）。ホーム画面の名前「ゼツメツ日和」（12/12 まで「イキノコリ！」）。縦向きのみ・iPhoneのみ（iPadは不可）。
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
- 12/05：iOS の TestFlight 審査は通った（友達に配布済み）。スティック（β0.4）は問題なし（かいと）。感想は Google フォームではなく LINE でもらう＝「感想を送る」ボタンは入れない（FEEDBACK_URL は空のまま）。
- 12/05 夜：白亜紀（波なし）もかいとが遊んで問題なし。
- 残り：上の広告の帯でせまくないか（本物の広告を入れるときに見る）／本物の広告と広告オフの買い切り・同意画面（次にやる）／正式なゲーム名（12/12 ゼツメツ日和に決定）／2027年4月までに Xcode 27 へ（いまは 26.6 に固定）。
- 決めたこと（12/05）：1時代は約3分（遊んでOK）・子どもの引き直しは広告で残さない。金星「海が干上がる」はかいとが遊んで問題なし（そのまま）。
- 12/05：β0.5（公開ページと同時）。「試作」の文字をすべて消した・子どもの引き直し（広告）をなくした（広告で使える残機は保護された卵の1回だけ）・あそびかたの大絶滅の説明を直した・1時代を約3分に（TU.grow .3→.37、遊んで確認）。アプリ版だけ：セーブの二重保存（@capacitor/filesystem。保存のたびに DATA/ikinokori_save.json にも書き、起動時にそちらの svAt が新しければ戻して読み直す）。プライバシーポリシーに AdMob と広告オフの課金を追記（サイト）。
- （12/12 に①を入れた。下の 12/12 を参照）本物の広告（上のバナー＋リワード＝保護された卵・化石ポイント2倍）と広告オフの買い切り・広告の同意画面（UMP）。Re:Museum の game.html と codemagic.yaml（AdMob・課金の部品）を参考にする。入れたら Play の「広告」「データセーフティ」の申告と App Store のプライバシー回答も直す。
- 広告の進め方（12/05 決定）：①同意画面（UMP）とテスト広告を先に（広告ユニットは Google のテスト用ID、アプリIDは本物）→ ②広告オフの買い切りは、両ストアに商品を登録してから。部品は Re:Museum と同じ（@capacitor-community/admob ^7.2.0・課金は @capgo/native-purchases ^7.19.3）。Re:Museum の codemagic.yaml の Info.plist（GADApplicationIdentifier・SKAdNetworkItems・NSUserTrackingUsageDescription）と AndroidManifest（APPLICATION_ID の meta-data）の書き方を写す。かいとの準備：AdMob でイキノコリの iOS・Android アプリを追加してアプリID（ca-app-pub-…~…）を2つもらう／AdMob「プライバシーとメッセージ → 欧州の規制」のメッセージにイキノコリの2アプリを足す。
- 12/12：β0.6（アプリ版だけ。公開ページは変えていない）＝広告の①（同意画面とテスト広告）。中身は tools/make_app.py の「広告」の段と MainActivity.java：
  - 起動時：同意の確認（UMP。EU・英国などだけ同意画面が出る）→ 広告OKなら AdMob を初期化 → iOS はトラッキングの確認 → 上にバナー（ADAPTIVE_BANNER・TOP_CENTER）。バナーの高さはアプリから届いた値＋すき間4pxを --adh に入れ、#adbar（下の地）とゲーム画面の上をそのぶん下げる。読み込めないときは 0（ゲーム画面が広がる・60秒後にやり直し）。
  - 「広告を見て〜」（保護された卵・化石ポイント2倍）は fakeAd を差しかえて本物の動画広告（リワード）。見る前にセーブ。最後まで見たら特典、途中で閉じたら「特典はなし」。同意しなかった人（広告を出せない人）には広告なしで特典を渡す。広告のあいだはゲームの音を止める（window.ADPLAY）。ブラウザ（部品なし）では今までどおり仮の3秒画面。
  - 記録→設定：「広告のプライバシー設定」（同意を見直す。必要な国の人にだけ出る）／テスト版だけ「同意画面のテスト」（同意を消して、EUにいることにして出し直す）と状態の1行（同意・広告・バナーの高さ・動画・エラー）。
  - Android の切り欠き：MainActivity がページに window.__cutTop（dp）を知らせ、バナーをその高さぶん下げる（ゲーム画面は MainActivity が切り欠きの分だけ下げているので、それに合わせる）。window.__umpId は同意画面テスト用の端末ID（ANDROID_ID の MD5・大文字）。iOS はテスト端末IDを取れないので、同意画面を見るなら VPN でEUの国につなぐ。
  - 広告ユニットは Google のテスト用ID（make_app.py の AD_TEST・AD_UNITS）。アプリIDは codemagic.yaml の vars（ADMOB_APP_ID_IOS ~8854209389・ADMOB_APP_ID_ANDROID ~6091093481。12/12 AdMob に「ストア未掲載」で追加。公開したらストアにリンクする）。部品は package.json の @capacitor-community/admob ^7.2.0。
  - AdMob「欧州の規制」：イキノコリ用のメッセージ2つ（iOS・Android・英語＋31言語）を公開済み。「同意しない」は全部の国でオン、「閉じる（同意しない）」はオフ（Re:Museum と同じ・12/12）。IDFA 説明メッセージは作らない。
  - 次（②）：本番の広告ユニット（バナー1・リワード1を各OSで）を AdMob で作る → AD_TEST=False・AD_UNITS を書きかえ／広告オフの買い切り（両ストアに商品登録してから・@capgo/native-purchases）／Play の「広告」「広告ID」「データセーフティ」と App Store のプライバシー回答（トラッキングの確認を出すので「トラッキングに使う」側）を直す。
- 12/12 名前が決まった（かいと）：**ゼツメツ日和**（英語名 **Perfect Day for Extinction**）。説明「何度でも進化する、ドット絵サバイバル」（App Store はサブタイトル、Play はタイトルの後ろに「 ― 」でつなぐ）。ウェブ検索では同じ名前のゲームは見つからなかった（似た名前に Steam の「Extinction Day」〔2026年4月・人類を滅ぼす戦略ゲーム〕）。商標（J-PlatPat）はまだ見ていない。12/12 に書きかえた：公開ページの題名と系統の1枚絵の文字（「ゼツメツ日和　観測記録 No.…」）・画像のファイル名（zetsumetsu-biyori_No….png）＝tools/public_edits/2026-12-12.py、アプリのホーム画面の名前（capacitor.config.json の appName・codemagic.yaml の CFBundleDisplayName）。β0.6 のビルドに入る。セーブの名前（ikinokori-v2・ikinokori_save.json）とアプリID jp.ikinokori.app は変えない（つづきが消えるため）。まだ：ストア掲載（Play・App Store Connect）・AdMob のアプリ名・プライバシーポリシーのページ（サイトの ikinokori-privacy.html）。タイトル画面にゲーム名の文字は出ていない（もともと）。
- 予定（12/12 かいと）：テスター集め（ココナラ・Re:Museum と同じ人でよい）は年内に始める → 年明けにゆっくり残りを進めて **2027年2月に公開**。美術館泥棒（別ゲーム）も並行中で、そちらはまだストア未登録。
- コンセプト「チープドット」（12/19 かいと）：音はいまの電子音のまま（生成AIの曲〔Gemini の Lyria など〕は入れない）。見た目もドット絵のまま。ただし 12/22 かいと「グラフィックや UI をかっこよく作り込めるならやりたい」＝ドット絵の枠の中でかっこよくするのは OK（写実的・なめらかな絵に変えるのはなし）。進め方は、まず1画面の前後比べを見せてから。
- テスト用：金星「暑くなる海」から始まる引き継ぎコード（/tmp にしか残っていない。必要なら作り直す：vsave の era 16・図鑑30種）。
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
