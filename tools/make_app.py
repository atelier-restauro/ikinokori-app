#!/usr/bin/env python3
"""公開ページの HTML から、アプリ版の game.html を作る。

使い方：python3 tools/make_app.py 公開ページ.html game.html

公開ページを更新したら、そのHTMLを取り出してこれを通し直す。
置きかえる文がひとつでも見つからなければ止まる（公開ページ側が変わったしるし）。

アプリ版でやること
- フォントをネットから読まず、使う文字だけにしぼって中に入れる（電波がなくても同じ字）
- 縦向きの画面いっぱい。上のノッチ・下のバーをよける
- ランキングは出さず、自分の記録（ベスト5）だけ
- 「ブラウザ」の言い方を「端末」に
- テスト版の番号と「感想を送る」（FEEDBACK_URL が空なら出さない）
- 広告（AdMob）：起動時に同意画面（UMP）→ 上のバナー → 「広告を見て〜」は本物の動画広告（リワード）。
  AD_TEST が True のあいだは Google のテスト用の広告ユニットだけを使う（本物の広告は出ない・お金も入らない）
"""
import base64, io, json, re, sys
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont

APP_VER = 'β0.8（2026-12-24）'
FEEDBACK_URL = ''  # Googleフォームができたら入れる
AD_TEST = True  # True＝Google のテスト広告。本番の広告ユニットを作ってから False にして AD_UNITS を書きかえる
AD_UNITS = {  # Google 公式のテスト用ID（https://developers.google.com/admob/android/test-ads ・ios/test-ads）
    'banner': {'android': 'ca-app-pub-3940256099942544/9214589741', 'ios': 'ca-app-pub-3940256099942544/2435281174'},
    'reward': {'android': 'ca-app-pub-3940256099942544/5224354917', 'ios': 'ca-app-pub-3940256099942544/1712485313'},
}

ROOT = Path(__file__).resolve().parent.parent
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
h = src.read_text(encoding='utf-8')


def rep(old, new, count=1):
    global h
    n = h.count(old)
    if n != count:
        sys.exit(f'見つかった数が {n}（{count} のはず）：{old[:80]}')
    h = h.replace(old, new)


# ---- 画面（縦・ノッチよけ・拡大しない） ----
rep('<meta name="viewport" content="width=device-width,initial-scale=1">',
    '<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">')
rep('<link rel="preconnect" href="https://fonts.googleapis.com">\n', '')
rep('<link href="https://fonts.googleapis.com/css2?family=DotGothic16&family=M+PLUS+1p:wght@400;700;800&display=swap" rel="stylesheet">\n', '/*FONTS*/\n')
APP_CSS = '''
/* アプリ版：画面いっぱい。上下のノッチ・バーの分だけあける */
html,body{height:100%;background:#0b0704;overscroll-behavior:none;-webkit-text-size-adjust:100%}
main{display:block;padding:0}
.game{position:fixed;left:env(safe-area-inset-left);right:env(safe-area-inset-right);top:env(safe-area-inset-top);bottom:env(safe-area-inset-bottom);height:auto!important;min-height:0!important;border-radius:0;box-shadow:none}
/* 上のバナー広告：本物の広告はアプリが画面の上に重ねて出す。ここはその下の地。高さ --adh は広告が読み込めたときだけ（読み込めなければ 0 で、ゲーム画面がそのぶん広がる） */
#adbar{position:fixed;left:0;right:0;top:env(safe-area-inset-top);height:var(--adh,0px);margin:0;border-radius:0;z-index:20;background:#0b0704;color:transparent;overflow:hidden}
body:not(.noad) .game{top:calc(env(safe-area-inset-top) + var(--adh,0px))}
.adst{display:block;margin-top:4px;font-size:12px;line-height:1.5;color:var(--mut);word-break:break-all}
.appver{display:block;margin-top:4px;font-size:12px;color:var(--mut)}
.fbk{display:inline-flex;align-items:center;min-height:44px;margin-top:10px;padding:0 14px;border-radius:10px;border:2px solid var(--cool);color:#8ff3ff;text-decoration:none;font:400 15px "DotGothic16",monospace}
</style>'''
assert '</style>' in h
h = h.replace('</style>', APP_CSS, 1)  # いちばん最初の style の終わりに（12/24 に公開ページの style が2つになった）

# ---- セーブの二重保存（WebView の保存領域は、空きが少ないと OS に消されることがあるため。Re:Museum と同じ考え方） ----
# 保存のたびに、アプリ用フォルダ（Filesystem の DATA）にも同じセーブを書く。起動時、そちらの方が新しければ（または WebView 側が消えていたら）戻して読み直す
rep("const save=()=>{try{localStorage.setItem('ikinokori-v2',JSON.stringify(M))}catch(e){}};",
    "const save=()=>{let t='';try{M.svAt=Date.now();t=JSON.stringify(M);localStorage.setItem('ikinokori-v2',t)}catch(e){}if(window.NSV)NSV(t)};")
NATIVE = """<script>/* アプリ版：セーブの二重保存 */
(()=>{const K='ikinokori-v2',P='ikinokori_save.json',F=()=>{try{const C=window.Capacitor;return C&&C.isNativePlatform&&C.isNativePlatform()&&C.Plugins&&C.Plugins.Filesystem||null}catch(e){return null}};
let T=null,Q='';const flush=async()=>{const f=F(),t=Q;if(!f||!t)return;Q='';clearTimeout(T);try{await f.writeFile({path:P,data:t,directory:'DATA',encoding:'utf8'})}catch(e){}};
window.NSV=t=>{if(!t||!F())return;Q=t;clearTimeout(T);T=setTimeout(flush,700)};
document.addEventListener('visibilitychange',()=>{if(document.hidden)flush()});
(async()=>{const f=F();if(!f)return;let n=null,c=null;try{n=JSON.parse((await f.readFile({path:P,directory:'DATA',encoding:'utf8'})).data)}catch(e){}try{c=JSON.parse(localStorage.getItem(K))}catch(e){}
  if(n&&typeof n==='object'&&(!c||(+n.svAt||0)>(+c.svAt||0))){if(sessionStorage.getItem('nsvBack'))return;sessionStorage.setItem('nsvBack','1');localStorage.setItem(K,JSON.stringify(n));location.reload()}
  else if(c&&(!n||(+c.svAt||0)>(+n.svAt||0)))window.NSV(JSON.stringify(c))})()})();
</script>"""
rep('<meta charset="utf-8">', '<meta charset="utf-8">\n' + NATIVE)

# ---- ランキング → 自分の記録 ----
rep("async function submitRank(score){", "async function submitRank(score){return;")
i0 = h.index('async function loadRank(el){')
i1 = h.index('function fakeAd(cb){')
h = h[:i0] + '''function loadRank(el){/* アプリ版：ランキングは出さず、自分のベスト5 */
  if(!el)return;const d=today(),L=Object.entries(M.daily).filter(([,v])=>v>0).sort((a,b)=>b[1]-a[1]).slice(0,5);
  el.innerHTML=L.length?`<table class="rk"><tbody>${L.map(([k,v],i)=>`<tr${k===d?' class="me"':''}><td>${i+1}位</td><td>${k.slice(5).replace('-','/')}${k===d?'（今日）':''}</td><td>${v}点</td></tr>`).join('')}</tbody></table>`:'<p class="empty">まだ記録はない</p>'}
''' + h[i1:]
rep('今日のランキング</h3><div id="prank"></div>', '自分のベスト5</h3><div id="prank"></div>')
rep('<div id="drank"></div>', '<p style="margin-top:6px;font-size:14px;color:#ffc21a">自分のベスト5</p><div id="drank"></div>')
rep('margin:14px 0 4px">自分の記録</h3>', 'margin:14px 0 4px">最近7日の記録</h3>')
rep("['c-daily','今日の地球','ランキング']", "['c-daily','今日の地球','自分の記録']")
rep('毎日1つ、全員が同じ時代・同じ条件で遊ぶ。最初の1回だけが正式記録。', '毎日1つ、みんなが同じ時代・同じ条件で遊ぶ。最初の1回だけが正式記録。')

# ---- 広告（AdMob）：同意画面 → バナー → リワード ----
# 部品は @capacitor-community/admob（Re:Museum と同じ）。ブラウザで開いたとき（部品がないとき）は今までどおり仮の3秒画面
ADS = """<script>/* アプリ版：広告（AdMob） */
(()=>{const TEST=__TEST__,UNIT=__UNITS__;
const A=()=>{try{const C=window.Capacitor;return C&&C.isNativePlatform&&C.isNativePlatform()&&C.Plugins&&C.Plugins.AdMob||null}catch(e){return null}};
const PL=()=>{try{return Capacitor.getPlatform()==='ios'?'ios':'android'}catch(e){return'android'}};
const st={init:null,consent:'',canReq:null,priv:false,err:'',banner:'',bh:0,rw:false,rwLoading:false};
const msg=e=>{try{return(e&&(e.message||e.errorMessage||e.code))||JSON.stringify(e)}catch(_){return String(e)}};
const noad=()=>document.body.classList.contains('noad');
const show=()=>{const el=document.getElementById('adst');if(el)el.textContent=line()};
/* バナーの高さ＋すき間4px（下のポーズボタンと近づきすぎないように） */
const setH=h=>{st.bh=h>0?h:0;document.documentElement.style.setProperty('--adh',(st.bh?st.bh+4:0)+'px');show()};
const wait=(f,ms)=>new Promise(r=>{const t0=Date.now(),k=()=>{if(f()||Date.now()-t0>ms)r();else setTimeout(k,100)};k()});
async function cutTop(){if(PL()!=='android')return 0;await wait(()=>typeof window.__cutTop==='number',2500);return Math.round(+window.__cutTop||0)}
function apply(ci){if(!ci)return;st.consent=ci.status||'';st.canReq=ci.canRequestAds;st.priv=ci.privacyOptionsRequirementStatus==='REQUIRED';show()}
/* 同意：毎回の起動で確認し、必要なとき（EU・英国など）だけ同意画面が出る。debug＝テスト用に「EUにいることにして」出す */
async function consent(debug){const a=A();let o={};if(debug){await wait(()=>window.__umpId!==undefined,1500);o={debugGeography:1,testDeviceIdentifiers:window.__umpId?[window.__umpId]:[]}}
  let ci=await a.requestConsentInfo(o);apply(ci);if(ci&&ci.isConsentFormAvailable&&ci.status==='REQUIRED'){ci=await a.showConsentForm();apply(ci)}return ci}
function init(){const a=A();if(!a)return Promise.resolve(false);if(st.init)return st.init;
  st.init=(async()=>{try{await consent(false)}catch(e){st.err='同意: '+msg(e)}
    if(st.canReq===false){st.init=null;show();return false}
    try{await a.initialize({initializeForTesting:TEST})}catch(e){st.err='初期化: '+msg(e);st.init=null;show();return false}
    if(PL()==='ios'){try{await a.requestTrackingAuthorization()}catch(e){}}
    try{a.addListener('bannerAdSizeChanged',z=>setH(z&&z.height||0));a.addListener('bannerAdLoaded',()=>{st.banner='on';st.err='';show()});
      a.addListener('bannerAdFailedToLoad',e=>{st.err='バナー: '+msg(e);setH(0);st.banner='';try{a.removeBanner()}catch(_){}setTimeout(banner,60000)})}catch(e){}
    setTimeout(preload,1500);show();return true})();return st.init}
async function banner(){const a=A();if(!a)return;
  if(noad()){if(st.banner){st.banner='';try{await a.removeBanner()}catch(e){}}setH(0);return}
  if(st.banner||!(await init())||noad())return;st.banner='req';
  try{await a.showBanner({adId:UNIT.banner[PL()],adSize:'ADAPTIVE_BANNER',position:'TOP_CENTER',margin:await cutTop(),isTesting:TEST})}catch(e){st.banner='';st.err='バナー: '+msg(e);show()}}
async function preload(){const a=A();if(!a||st.rw||st.rwLoading||noad())return;st.rwLoading=true;
  try{if(await init()){await a.prepareRewardVideoAd({adId:UNIT.reward[PL()],isTesting:TEST,immersiveMode:true});st.rw=true}}catch(e){st.err='動画: '+msg(e)}st.rwLoading=false;show()}
/* 動画広告：最後まで見たら {ok:true}。途中で閉じた・読み込めないときは ok:false と理由 */
async function reward(){const a=A();if(!a)return{ok:false,why:'none'};if(!(await init()))return{ok:false,why:'consent'};
  if(!st.rw){await preload();if(!st.rw)return{ok:false,why:'load'}}
  st.rw=false;return new Promise(res=>{let got=false,done=false,hs=[];
    const fin=v=>{if(done)return;done=true;hs.forEach(h=>{try{h.remove()}catch(e){}});window.ADPLAY=0;setTimeout(preload,3000);res(v)};
    Promise.all([a.addListener('onRewardedVideoAdReward',()=>{got=true}),
      a.addListener('onRewardedVideoAdDismissed',()=>setTimeout(()=>fin({ok:got,why:got?'':'skip'}),500)),
      a.addListener('onRewardedVideoAdFailedToShow',e=>{st.err='動画: '+msg(e);fin({ok:false,why:'show'})})]).then(x=>{hs=x;window.ADPLAY=1;
      a.showRewardVideoAd().then(()=>{got=true}).catch(e=>{st.err='動画: '+msg(e);fin({ok:false,why:'show'})})})})}
const line=()=>'テスト広告｜同意 '+(st.consent||'-')+'｜広告 '+(st.canReq===false?'不可':st.init?'可':'-')+'｜バナー '+(st.bh?st.bh+'px':'なし')+'｜動画 '+(st.rw?'準備OK':'-')+(st.err?'｜'+st.err:'');
window.APPAD={native:()=>!!A(),reward,
  /* 記録→設定に足すところ：プライバシー設定（必要な国だけ）と、テスト版の状態・同意画面のテスト */
  html:()=>!A()?'':(st.priv?'<div class="tog"><span>広告のプライバシー設定<br><small style="color:var(--mut)">広告の同意を見直す</small></span><button data-adpriv="1">ひらく</button></div>':'')
    +(TEST?'<div class="tog"><span>同意画面のテスト<br><small style="color:var(--mut)">EUにいることにして、同意画面をもう一度出す</small><small class="adst" id="adst">'+line()+'</small></span><button data-adtest="1">ためす</button></div>':'')};
document.addEventListener('click',async e=>{const a=A();if(!a)return;
  if(e.target.closest('[data-adpriv]')){try{await a.showPrivacyOptionsForm();apply(await a.requestConsentInfo())}catch(x){st.err='設定: '+msg(x);show()}}
  else if(e.target.closest('[data-adtest]')){try{await a.resetConsentInfo();await consent(true);if(st.canReq===false&&st.banner){st.banner='';try{await a.removeBanner()}catch(_){}setH(0)}else banner()}catch(x){st.err='テスト: '+msg(x);show()}}});
/* 広告オフの切り替えに合わせて、バナーを出す・消す */
const go=()=>{banner();new MutationObserver(banner).observe(document.body,{attributes:true,attributeFilter:['class']})};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',()=>setTimeout(go,600));else setTimeout(go,600)})();
</script>"""
ADS = ADS.replace('__TEST__', 'true' if AD_TEST else 'false').replace('__UNITS__', json.dumps(AD_UNITS))
rep('</body>', ADS + '\n</body>')
# 「広告を見て〜」：アプリでは本物の動画広告。見る前にセーブ（広告のあいだにアプリが閉じられても進みが消えないように）
rep("""function fakeAd(cb){
  if(M.adfree){cb();return}
""", """function fakeAd(cb){
  if(M.adfree){cb();return}
  if(window.APPAD&&APPAD.native()){save();const sp=$('#adov span'),sc=$('#adsec');sp.textContent='動画広告を読み込み中…';sc.textContent='';adov.classList.add('on');
    APPAD.reward().then(r=>{if(r.ok||r.why==='consent'){adov.classList.remove('on');cb();save();return}/* 同意しなかった人には広告なしで特典を渡す */
      sp.textContent=r.why==='skip'?'最後まで見なかったので、特典はなし':'いまは動画広告を出せない。少し待ってから、もう一度ためしてみて';
      setTimeout(()=>{adov.classList.remove('on');sp.textContent='動画広告'},2200)});return}
""")
# 動画広告のあいだはゲームの音を止める
rep("const ps=state==='pause'||document.hidden;", "const ps=state==='pause'||document.hidden||!!window.ADPLAY;")
# 記録→設定：広告のプライバシー設定・テスト版の状態
rep("${M.adfree?'オン':'オフ'}</button></div>`}", "${M.adfree?'オン':'オフ'}</button></div>${window.APPAD?APPAD.html():''}`}")

# ---- 言い方・テスト版の表示 ----
rep('セーブ・図鑑・化石はこのブラウザに自動保存</span>',
    f'セーブ・図鑑・化石はこの端末に自動保存<small class="appver">テスト版 {APP_VER}</small>'
    + (f'<a class="fbk" href="{FEEDBACK_URL}" target="_blank" rel="noopener">感想を送る</a>' if FEEDBACK_URL else '') + '</span>')
rep("zip:'このブラウザでは読めないコード。新しめのブラウザで開いてみて。'", "zip:'この端末では読めないコード。アプリを最新にしてから、もう一度ためしてみて。'")

# ---- フォント（使う文字だけ） ----
chars = set(h)
for a, b in [(0x20, 0x7f), (0x3000, 0x3040), (0x3041, 0x3097), (0x30a0, 0x3100), (0xff01, 0xff5f)]:
    chars.update(chr(c) for c in range(a, b))
text = ''.join(sorted(c for c in chars if ord(c) >= 0x20))


def woff2(ttf):
    f = TTFont(ROOT / 'fonts' / ttf)
    o = subset.Options(); o.flavor = 'woff2'; o.layout_features = ['*']; o.name_IDs = ['*']; o.notdef_outline = True
    s = subset.Subsetter(o); s.populate(text=text); s.subset(f)
    b = io.BytesIO(); f.flavor = 'woff2'; f.save(b)
    return base64.b64encode(b.getvalue()).decode()


faces = []
for fam, ttf, w in [('DotGothic16', 'DotGothic16-Regular.ttf', 400), ('M PLUS 1p', 'MPLUS1p-Regular.ttf', 400),
                    ('M PLUS 1p', 'MPLUS1p-Bold.ttf', 700), ('M PLUS 1p', 'MPLUS1p-ExtraBold.ttf', 800)]:
    faces.append(f'@font-face{{font-family:"{fam}";font-weight:{w};font-style:normal;font-display:block;src:url(data:font/woff2;base64,{woff2(ttf)}) format("woff2")}}')
rep('/*FONTS*/\n', '<style>/* フォント：SIL Open Font License 1.1（fonts/ の OFL を参照） */\n' + '\n'.join(faces) + '\n</style>\n')

assert 'fonts.googleapis' not in h
dst.write_text(h, encoding='utf-8')
print(f'{dst}：{len(h.encode()) // 1024} KB・フォントの文字数 {len(text)}')
