package jp.ikinokori.app;

import android.os.Build;
import android.os.Bundle;
import android.provider.Settings;
import android.view.View;
import android.view.ViewGroup;
import android.view.WindowManager;
import android.webkit.WebView;
import androidx.core.graphics.Insets;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.core.view.WindowInsetsControllerCompat;
import com.getcapacitor.BridgeActivity;
import com.getcapacitor.WebViewListener;
import java.security.MessageDigest;

// ・通知バー・ナビゲーションバーを隠す（上からスワイプすると一時的に出る）
// ・カメラの切り欠き（ノッチ・パンチホール）の分だけ、ゲーム画面を下げる（Android 15 以降は画面が切り欠きの裏まで広がるため）
// ・端末の「文字の大きさ」設定で画面が崩れないよう、文字の拡大は 100% に固定
// ・ゲームの画面に、切り欠きの高さ（window.__cutTop・dp）と、広告の同意画面テスト用の端末ID（window.__umpId）を知らせる
//   （上のバナー広告を切り欠きのすぐ下に置くため。端末IDは Google の決まりどおり ANDROID_ID の MD5 を大文字にしたもの）
public class MainActivity extends BridgeActivity {
  private float cutTopDp = 0;

  private String umpId() {
    try {
      String id = Settings.Secure.getString(getContentResolver(), Settings.Secure.ANDROID_ID);
      byte[] d = MessageDigest.getInstance("MD5").digest(id.getBytes("UTF-8"));
      StringBuilder b = new StringBuilder();
      for (byte x : d) b.append(String.format("%02X", x));
      return b.toString();
    } catch (Exception e) { return ""; }
  }

  private void tellPage(WebView wv) {
    try { wv.evaluateJavascript("window.__cutTop=" + cutTopDp + ";window.__umpId='" + umpId() + "';", null); } catch (Exception e) { }
  }

  @Override
  public void onCreate(Bundle savedInstanceState) {
    super.onCreate(savedInstanceState);
    if (Build.VERSION.SDK_INT >= 28) {
      getWindow().getAttributes().layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
    }
    getWindow().getDecorView().setBackgroundColor(0xFF0B0704);
    try {
      WebView wv = getBridge().getWebView();
      wv.getSettings().setTextZoom(100);
      getBridge().addWebViewListener(new WebViewListener() {
        @Override
        public void onPageLoaded(WebView w) { tellPage(w); }
      });
      ViewCompat.setOnApplyWindowInsetsListener(wv, (v, insets) -> {
        Insets cut = insets.getInsets(WindowInsetsCompat.Type.displayCutout());
        cutTopDp = cut.top / getResources().getDisplayMetrics().density;
        tellPage(wv);
        ViewGroup.LayoutParams p = v.getLayoutParams();
        if (p instanceof ViewGroup.MarginLayoutParams) {
          ViewGroup.MarginLayoutParams m = (ViewGroup.MarginLayoutParams) p;
          if (m.topMargin != cut.top || m.bottomMargin != cut.bottom || m.leftMargin != cut.left || m.rightMargin != cut.right) {
            m.setMargins(cut.left, cut.top, cut.right, cut.bottom);
            v.setLayoutParams(m);
          }
        }
        return WindowInsetsCompat.CONSUMED;
      });
    } catch (Exception e) { }
    hideBars();
  }

  @Override
  public void onResume() {
    super.onResume();
    hideBars();
  }

  @Override
  public void onWindowFocusChanged(boolean hasFocus) {
    super.onWindowFocusChanged(hasFocus);
    if (hasFocus) hideBars();
  }

  private void hideBars() {
    WindowCompat.setDecorFitsSystemWindows(getWindow(), false);
    WindowInsetsControllerCompat c = WindowCompat.getInsetsController(getWindow(), getWindow().getDecorView());
    c.setSystemBarsBehavior(WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
    c.hide(WindowInsetsCompat.Type.systemBars());
  }
}
