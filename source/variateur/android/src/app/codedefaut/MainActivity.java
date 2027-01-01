package app.codedefaut;

import android.app.Activity;
import android.content.*;
import android.graphics.Insets;
import android.net.Uri;
import android.os.*;
import android.view.WindowInsets;
import android.webkit.*;
import android.widget.*;
import java.io.*;

/** Shows the offline pages kept in the app's assets. Only a tap on a source link leaves the app, to the browser. */
public class MainActivity extends Activity {
    static final String HOST = "app.codedefaut.local", HOME = "https://" + HOST + "/";
    WebView web;

    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        web = new WebView(this);
        FrameLayout box = new FrameLayout(this); box.setBackgroundColor(getColor(R.color.body)); box.addView(web); setContentView(box);
        // Android 15+ draws behind the system bars, and a WebView ignores its own padding, so its container carries it
        box.setOnApplyWindowInsetsListener((v, i) -> {
            if (Build.VERSION.SDK_INT < 30) return v.onApplyWindowInsets(i);
            Insets s = i.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout() | WindowInsets.Type.ime());
            v.setPadding(s.left, s.top, s.right, s.bottom); return WindowInsets.CONSUMED; });
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true); s.setAllowFileAccess(false); s.setAllowContentAccess(false);
        web.setBackgroundColor(getColor(R.color.page));
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
                Uri u = r.getUrl(); String p = u.getPath();
                if (HOST.equals(u.getHost()) && p != null) try {
                    p = p.equals("/") ? "index.html" : p.substring(1);
                    String t = p.endsWith(".html") ? "text/html" : p.endsWith(".js") ? "text/javascript" : p.endsWith(".css") ? "text/css" : "application/json";
                    return new WebResourceResponse(t, "utf-8", getAssets().open(p));
                } catch (IOException e) { /* not in the app: answered below */ }
                return new WebResourceResponse("text/plain", "utf-8", 404, "Not found", null, new ByteArrayInputStream(new byte[0])); }
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                Uri u = r.getUrl(); if (HOST.equals(u.getHost())) return false;
                try { if ("https".equals(u.getScheme())) startActivity(new Intent(Intent.ACTION_VIEW, u)); }
                catch (ActivityNotFoundException e) { Toast.makeText(MainActivity.this, "Aucune application pour ouvrir ce lien", Toast.LENGTH_LONG).show(); }
                return true; } });
        if (state == null || web.restoreState(state) == null) web.loadUrl(HOME);
    }
    @Override protected void onSaveInstanceState(Bundle b) { super.onSaveInstanceState(b); web.saveState(b); }
    @Override protected void onDestroy() { web.destroy(); super.onDestroy(); }
    @Override public void onBackPressed() { if (web.canGoBack()) web.goBack(); else super.onBackPressed(); }
}
