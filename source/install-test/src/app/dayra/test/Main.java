package app.dayra.test;
import android.app.Activity; import android.os.*; import android.widget.TextView;
/** Does this phone accept an APK from outside the store? Shows the facts needed to find out why the main app is refused. */
public class Main extends Activity { @Override protected void onCreate(Bundle b) { super.onCreate(b); TextView t = new TextView(this); t.setTextSize(20); t.setPadding(48, 160, 48, 48); t.setTextIsSelectable(true);
  t.setText("التثبيت خدام فهاد التلفون.\nصيفط تصويرة ديال هاد الشاشة.\n\nAndroid " + Build.VERSION.RELEASE + " (API " + Build.VERSION.SDK_INT + ")\n" + Build.MANUFACTURER + " " + Build.MODEL + "\n" + Build.VERSION.INCREMENTAL + "\nSecurity " + Build.VERSION.SECURITY_PATCH + "\nABI " + Build.SUPPORTED_ABIS[0] + "\nFree " + new StatFs(getFilesDir().getPath()).getAvailableBytes() / 1048576 + " MB\nUser " + android.os.Process.myUid() / 100000);
  setContentView(t); } }
