package app.dayra.sos;

import android.Manifest;
import android.app.*;
import android.content.*;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.os.*;
import android.provider.Settings;
import android.webkit.*;
import java.io.*;
import java.util.*;
import org.json.*;

public class MainActivity extends Activity {
    static final String HOST = "app.dayra.local";
    WebView web; Core core;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b); core = AlertService.core(this); 
        if ((getApplicationInfo().flags & android.content.pm.ApplicationInfo.FLAG_DEBUGGABLE) != 0) WebView.setWebContentsDebuggingEnabled(true);
        web = new WebView(this); android.widget.FrameLayout box = new android.widget.FrameLayout(this); box.setBackgroundColor(0xff075e68); box.addView(web); setContentView(box);
        // Android 15+ draws behind the system bars, and a WebView ignores its own padding, so its container carries it
        box.setOnApplyWindowInsetsListener((v, i) -> { if (Build.VERSION.SDK_INT >= 30) { android.graphics.Insets s = i.getInsets(android.view.WindowInsets.Type.systemBars() | android.view.WindowInsets.Type.displayCutout() | android.view.WindowInsets.Type.ime()); v.setPadding(s.left, s.top, s.right, s.bottom); return android.view.WindowInsets.CONSUMED; } return v.onApplyWindowInsets(i); });
        WebSettings s = web.getSettings(); s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true); s.setAllowFileAccess(false); s.setAllowContentAccess(false);
        web.addJavascriptInterface(new Bridge(), "Native");
        web.setWebChromeClient(new WebChromeClient() {
            @Override public void onGeolocationPermissionsShowPrompt(String o, GeolocationPermissions.Callback c) {
                c.invoke(o, located(), false); } }); // asking again here would loop after a refusal
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
                Uri u = r.getUrl(); if (!HOST.equals(u.getHost())) return new WebResourceResponse("text/plain", "utf-8", new ByteArrayInputStream(new byte[0])); // the page itself never goes online
                String p = u.getPath().equals("/") ? "index.html" : u.getPath().substring(1);
                String t = p.endsWith(".html") ? "text/html" : p.endsWith(".js") ? "text/javascript" : p.endsWith(".css") ? "text/css" : p.endsWith(".json") ? "application/json" : "font/woff2";
                try { return new WebResourceResponse(t, "utf-8", getAssets().open(p)); } catch (IOException e) { return new WebResourceResponse("text/plain", "utf-8", 404, "Not found", null, new ByteArrayInputStream(new byte[0])); } }
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                Uri u = r.getUrl(); if (HOST.equals(u.getHost())) return false;
                String c = String.valueOf(u.getScheme());
                try { if (c.equals("tel")) startActivity(new Intent(Intent.ACTION_DIAL, u)); else if (c.equals("sms")) startActivity(new Intent(Intent.ACTION_SENDTO, u)); else if (c.equals("https")) startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (ActivityNotFoundException e) { android.widget.Toast.makeText(MainActivity.this, "ما لقيناش التطبيق اللي يحل هادشي", android.widget.Toast.LENGTH_LONG).show(); }
                return true; } });
        web.loadUrl("https://" + HOST + "/");
        ask(); if (!core.code().isEmpty()) AlertService.start(this);
    }
    boolean located() { return checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED || checkSelfPermission(Manifest.permission.ACCESS_COARSE_LOCATION) == PackageManager.PERMISSION_GRANTED; }
    void ask() {
        List<String> p = new ArrayList<>(Arrays.asList(Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION)); if (Build.VERSION.SDK_INT >= 33) p.add(Manifest.permission.POST_NOTIFICATIONS);
        p.removeIf(x -> checkSelfPermission(x) == PackageManager.PERMISSION_GRANTED); if (!p.isEmpty()) requestPermissions(p.toArray(new String[0]), 1); }
    @Override public void onRequestPermissionsResult(int q, String[] p, int[] g) {
        js("onNativePerm"); }
    void js(String f) { runOnUiThread(() -> web.evaluateJavascript("window." + f + "&&" + f + "()", null)); }
    @Override protected void onResume() { super.onResume(); AlertService.screen = () -> js("onNative"); js("onNative"); js("onNativePerm"); }
    @Override protected void onPause() { AlertService.screen = null; super.onPause(); }
    @Override protected void onDestroy() { web.destroy(); super.onDestroy(); }
    @Override public void onBackPressed() { web.evaluateJavascript("window.onNativeBack&&onNativeBack()", r -> { if (!"true".equals(r)) moveTaskToBack(true); }); }

    class Bridge {
        @JavascriptInterface public String state() throws JSONException {
            JSONObject o = new JSONObject(), d = new JSONObject();
            for (Map.Entry<String, String> e : core.all().entrySet()) try { d.put(e.getKey(), new JSONObject(e.getValue())); } catch (JSONException x) { /* skip a damaged entry */ }
            PowerManager w = getSystemService(PowerManager.class);
            return o.put("uid", core.uid()).put("code", core.code()).put("online", core.online).put("full", core.full).put("max", Core.MAX).put("docs", d).put("pending", new JSONArray(core.pending()))
                .put("notif", getSystemService(NotificationManager.class).areNotificationsEnabled()).put("battery", w.isIgnoringBatteryOptimizations(getPackageName())).toString(); }
        @JavascriptInterface public void put(String c, String i, String j) { core.put(c, i, j); }
        @JavascriptInterface public String create() { String c = core.newCode(); AlertService.start(MainActivity.this); return c; }
        @JavascriptInterface public boolean join(String c) { boolean k = core.join(c); if (k) AlertService.start(MainActivity.this); return k; }
        @JavascriptInterface public void leave() { new Thread(() -> { core.leave(); stopService(new Intent(MainActivity.this, AlertService.class)); }).start(); }
        @JavascriptInterface public void share(String t) { startActivity(Intent.createChooser(new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, t), null)); }
        @JavascriptInterface public void loc() { runOnUiThread(MainActivity.this::ask); }
        @JavascriptInterface public void battery() { startActivity(new Intent(Settings.ACTION_IGNORE_BATTERY_OPTIMIZATION_SETTINGS)); }
        @JavascriptInterface public void notif() { startActivity(new Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS).putExtra(Settings.EXTRA_APP_PACKAGE, getPackageName())); }
    }
}
