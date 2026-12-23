package app.dayra.sos;

import android.app.*;
import android.content.*;
import android.content.pm.ServiceInfo;
import android.media.*;
import android.net.*;
import android.os.*;
import org.json.*;

/** Stays connected so the phone rings even when the app is closed. */
public class AlertService extends Service {
    static final String RELAY = "https://ntfy.sh";
    static Core core; static volatile Runnable screen;
    ConnectivityManager.NetworkCallback net;

    static synchronized Core core(Context c) {
        if (core == null) { Context a = c.getApplicationContext();
            core = new Core(a.getFilesDir(), RELAY, new Core.Listener() {
                public void changed() { Runnable r = screen; if (r != null) r.run(); }
                public void received(String col, String id, String json, boolean isNew) { try { announce(a, col, id, new JSONObject(json), isNew); } catch (JSONException e) { /* unreadable */ } }
            }); core.start(); }
        return core;
    }
    static void start(Context c) { c.startForegroundService(new Intent(c, AlertService.class)); }
    @Override public IBinder onBind(Intent i) { return null; }
    @Override public int onStartCommand(Intent i, int f, int id) { return START_STICKY; }
    @Override public void onCreate() {
        super.onCreate(); channels(this);
        Notification n = new Notification.Builder(this, "on").setSmallIcon(R.drawable.ic_alert).setContentTitle("Dayra SOS يعمل").setContentText("بانتظار تنبيهات الشبكة").setOngoing(true).setContentIntent(open(this)).build();
        if (Build.VERSION.SDK_INT >= 34) startForeground(1, n, ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE); else startForeground(1, n);
        core(this);
        net = new ConnectivityManager.NetworkCallback() { @Override public void onAvailable(Network w) { core.kick(); } };
        getSystemService(ConnectivityManager.class).registerDefaultNetworkCallback(net);
    }
    @Override public void onDestroy() { getSystemService(ConnectivityManager.class).unregisterNetworkCallback(net); super.onDestroy(); }

    static PendingIntent open(Context c) { return PendingIntent.getActivity(c, 0, new Intent(c, MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP), PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT); }
    static void channels(Context c) {
        NotificationManager m = c.getSystemService(NotificationManager.class);
        m.createNotificationChannel(new NotificationChannel("on", "الاتصال بالشبكة", NotificationManager.IMPORTANCE_LOW));
        m.createNotificationChannel(new NotificationChannel("reply", "الردود", NotificationManager.IMPORTANCE_HIGH));
        NotificationChannel a = new NotificationChannel("alarm", "شخص في خطر", NotificationManager.IMPORTANCE_HIGH);
        a.setSound(RingtoneManager.getDefaultUri(RingtoneManager.TYPE_ALARM), new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_ALARM).build());
        a.enableVibration(true); a.setVibrationPattern(new long[]{0, 700, 300, 700, 300, 700}); a.setLockscreenVisibility(Notification.VISIBILITY_PUBLIC);
        m.createNotificationChannel(a);
    }
    static String who(String uid) { try { return new JSONObject(core.all().get("members/" + uid)).optString("name", "أحد أفراد الشبكة"); } catch (JSONException | NullPointerException e) { return "أحد أفراد الشبكة"; } }
    static String kind(String k) {
        switch (k) { case "mug": return "تعرضت لاعتداء وسرقة"; case "theft": return "تعرضت للسرقة"; case "follow": return "هناك من يلاحقني"; case "crash": return "تعرضت لحادث سير"; case "fire": return "اندلع حريق";
            case "health": return "أنا مريض وأحتاج إلى مساعدة"; case "lost": return "ضللت الطريق ولا أعرف مكاني"; case "other": return "لدي مشكلة وأحتاج إلى مساعدة"; case "test": return "هذه مجرد تجربة"; default: return "أنا في خطر"; }
    }
    static void announce(Context c, String col, String id, JSONObject o, boolean isNew) {
        NotificationManager m = c.getSystemService(NotificationManager.class); channels(c);
        if (col.equals("alerts")) {
            if (!o.optBoolean("open")) { m.cancel(id, 2); if (!isNew) m.notify(id, 3, new Notification.Builder(c, "reply").setSmallIcon(R.drawable.ic_alert).setContentTitle(who(o.optString("by")) + ": أنا بخير").setContentIntent(open(c)).setAutoCancel(true).build()); return; }
            if (!isNew || System.currentTimeMillis() - o.optLong("at") > 3600_000L) return;
            Notification n = new Notification.Builder(c, "alarm").setSmallIcon(R.drawable.ic_alert).setColor(0xffd92c1c).setCategory(Notification.CATEGORY_ALARM).setVisibility(Notification.VISIBILITY_PUBLIC)
                .setContentTitle(who(o.optString("by")) + ": " + kind(o.optString("kind"))).setContentText(o.optString("note", "").isEmpty() ? "اضغط لرؤية الموقع" : o.optString("note")).setContentIntent(open(c)).setAutoCancel(true).build();
            n.flags |= Notification.FLAG_INSISTENT; m.notify(id, 2, n); // keeps ringing until it is opened or dismissed
        } else if (col.equals("replies") && isNew && System.currentTimeMillis() - o.optLong("at") < 3600_000L) {
            String r = o.optString("r"), t = r.equals("come") ? "أنا قادم إليك" : r.equals("call") ? "اتصلت بالنجدة" : r.equals("saw") ? "رأيت التنبيه" : o.optString("text");
            m.notify(id, 3, new Notification.Builder(c, "reply").setSmallIcon(R.drawable.ic_alert).setContentTitle(who(o.optString("by"))).setContentText(t).setContentIntent(open(c)).setAutoCancel(true).build());
        }
    }
    public static class Boot extends BroadcastReceiver { @Override public void onReceive(Context c, Intent i) { if (!core(c).code().isEmpty()) start(c); } }
}
