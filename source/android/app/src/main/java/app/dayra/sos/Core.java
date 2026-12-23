package app.dayra.sos;

import java.io.*;
import java.net.*;
import java.nio.charset.StandardCharsets;
import java.security.*;
import java.util.*;
import java.util.regex.*;
import javax.crypto.Cipher;
import javax.crypto.spec.*;

/** The circle: end-to-end encrypted documents relayed through an ntfy server. No Android classes here, so it runs in plain JVM tests. */
public class Core {
    public interface Listener { void changed(); void received(String col, String id, String json, boolean isNew); }
    static final String ABC = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
    static final Pattern ID = Pattern.compile("\"id\":\"([\\w-]+)\""), MSG = Pattern.compile("\"message\":\"([A-Za-z0-9+/=]+)\"");
    final File dir; final String base; final Listener on;
    final Properties conf = new Properties(), docs = new Properties(), out = new Properties();
    public static int MAX = 10; static long capWait = 15000; // people in one circle; a newcomer hears who is in before counting
    volatile boolean online, stop, full; volatile HttpURLConnection stream; int epoch; long seq;

    public Core(File dir, String base, Listener on) {
        this.dir = dir; this.base = base; this.on = on;
        load(conf, "conf"); load(docs, "docs"); load(out, "out");
        for (Object k : out.keySet()) seq = Math.max(seq, Long.parseLong((String) k) + 1);
        if (conf.getProperty("uid") == null) { conf.setProperty("uid", UUID.randomUUID().toString()); store(conf, "conf"); }
    }
    void load(Properties p, String n) { try (InputStream i = new FileInputStream(new File(dir, n))) { p.load(i); } catch (IOException | IllegalArgumentException e) { /* first run */ } }
    void store(Properties p, String n) {
        File t = new File(dir, n + ".tmp");
        try (FileOutputStream o = new FileOutputStream(t)) { p.store(o, null); o.getFD().sync(); } catch (IOException e) { return; }
        t.renameTo(new File(dir, n));
    }
    public String uid() { return conf.getProperty("uid"); }
    public synchronized String code() { return conf.getProperty("code", ""); }

    public String newCode() {
        SecureRandom r = new SecureRandom(); StringBuilder s = new StringBuilder();
        for (int i = 0; i < 16; i++) s.append(ABC.charAt(r.nextInt(32)));
        join(s.toString()); return code();
    }
    /** Joining clears the previous circle's data but keeps this person's own name. */
    public boolean join(String c) {
        c = c.toUpperCase(Locale.ROOT).replaceAll("[^A-Z0-9]", "");
        if (!c.matches("[" + ABC + "]{16}")) return false;
        synchronized (this) {
            if (c.equals(code())) return true;
            String mine = docs.getProperty("members/" + uid());
            docs.clear(); out.clear(); epoch++; online = false;
            conf.setProperty("code", c); conf.setProperty("last", "all");
            full = false; store(conf, "conf"); store(docs, "docs"); store(out, "out");
            if (mine != null) put("members", uid(), mine);
        }
        final int ep = epoch; Thread t = new Thread(() -> { try { Thread.sleep(capWait); } catch (InterruptedException e) { return; } if (ep == epoch && others() >= MAX) { leave(); full = true; on.changed(); } }); t.setDaemon(true); t.start();
        kick(); on.changed(); return true;
    }
    synchronized int others() { int n = 0; for (String k : docs.stringPropertyNames()) if (k.startsWith("members/") && !k.endsWith(uid()) && !docs.getProperty(k).contains("\"gone\":true")) n++; return n; }
    /** Tell the circle, then forget its code, people and alerts. Do not call on the main thread. */
    public void leave() {
        String c = code(); if (c.isEmpty()) return;
        try { post(c, "members/" + uid(), "{\"gone\":true}"); } catch (IOException | GeneralSecurityException e) { /* offline: they keep seeing the name */ }
        synchronized (this) { String k = "members/" + uid(), mine = docs.getProperty(k); docs.clear(); out.clear(); epoch++; online = false; conf.remove("code"); if (mine != null) docs.setProperty(k, mine); store(conf, "conf"); store(docs, "docs"); store(out, "out"); }
        kick(); on.changed();
    }
    boolean post(String c, String key, String json) throws IOException, GeneralSecurityException {
        HttpURLConnection h = (HttpURLConnection) new URL(base + "/" + topic(c)).openConnection();
        h.setConnectTimeout(10000); h.setReadTimeout(10000); h.setRequestMethod("POST"); h.setDoOutput(true); h.setRequestProperty("Firebase", "no");
        int i = key.indexOf('/');
        try (OutputStream o = h.getOutputStream()) { o.write(seal(c, "1\n" + uid() + "\n" + key.substring(0, i) + "\n" + key.substring(i + 1) + "\n" + json).getBytes(StandardCharsets.US_ASCII)); }
        boolean ok = h.getResponseCode() == 200; h.disconnect(); return ok;
    }
    public synchronized void put(String col, String id, String json) {
        docs.setProperty(col + "/" + id, json); store(docs, "docs");
        if (!code().isEmpty()) { out.setProperty(String.format(Locale.ROOT, "%012d", seq++), col + "/" + id); store(out, "out"); }
        notifyAll();
    }
    public synchronized Map<String, String> all() { Map<String, String> m = new TreeMap<>(); for (String k : docs.stringPropertyNames()) m.put(k, docs.getProperty(k)); return m; }
    public synchronized Set<String> pending() { Set<String> s = new TreeSet<>(); for (Object v : out.values()) s.add((String) v); return s; }

    static byte[] sha(String s) throws GeneralSecurityException { return MessageDigest.getInstance("SHA-256").digest(s.getBytes(StandardCharsets.UTF_8)); }
    static String topic(String code) throws GeneralSecurityException { StringBuilder s = new StringBuilder("pa"); byte[] h = sha("pa-topic:" + code); for (int i = 0; i < 15; i++) s.append(String.format("%02x", h[i])); return s.toString(); }
    static byte[] crypt(int mode, String code, byte[] iv, byte[] d) throws GeneralSecurityException {
        Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
        c.init(mode, new SecretKeySpec(sha("pa-key:" + code), "AES"), new GCMParameterSpec(128, iv)); return c.doFinal(d);
    }
    static String seal(String code, String s) throws GeneralSecurityException {
        byte[] iv = new byte[12]; new SecureRandom().nextBytes(iv); byte[] e = crypt(Cipher.ENCRYPT_MODE, code, iv, s.getBytes(StandardCharsets.UTF_8));
        byte[] a = Arrays.copyOf(iv, 12 + e.length); System.arraycopy(e, 0, a, 12, e.length); return Base64.getEncoder().encodeToString(a);
    }
    static String unseal(String code, String b) throws GeneralSecurityException {
        byte[] a = Base64.getDecoder().decode(b); return new String(crypt(Cipher.DECRYPT_MODE, code, Arrays.copyOf(a, 12), Arrays.copyOfRange(a, 12, a.length)), StandardCharsets.UTF_8);
    }

    public void start() { Thread a = new Thread(this::sender, "pa-send"), b = new Thread(this::receiver, "pa-receive"); a.setDaemon(true); b.setDaemon(true); a.start(); b.start(); }
    public void close() { stop = true; kick(); }
    /** Network came back or the circle changed: reconnect now. */
    public void kick() { HttpURLConnection s = stream; if (s != null) new Thread(s::disconnect).start(); synchronized (this) { notifyAll(); } }

    void sender() {
        long back = 1000;
        while (!stop) {
            String k = null, key = null, json = null, c; int ep;
            synchronized (this) {
                if (out.isEmpty()) { try { wait(60000); } catch (InterruptedException e) { return; } continue; }
                k = Collections.min(out.stringPropertyNames()); key = out.getProperty(k); json = docs.getProperty(key); c = code(); ep = epoch;
            }
            boolean ok = json == null;
            if (!ok) try { ok = post(c, key, json);
            } catch (IOException | GeneralSecurityException e) { ok = false; }
            synchronized (this) {
                if (ok) { if (ep == epoch) { out.remove(k); store(out, "out"); } back = 1000; }
                else { try { wait(back); } catch (InterruptedException e) { return; } back = Math.min(back * 2, 30000); }
            }
            if (ok) on.changed();
        }
    }
    void receiver() {
        long back = 1000;
        while (!stop) {
            String c, last; int ep;
            synchronized (this) { c = code(); last = conf.getProperty("last", "all"); ep = epoch; if (c.isEmpty()) { try { wait(60000); } catch (InterruptedException e) { return; } continue; } }
            try {
                HttpURLConnection h = (HttpURLConnection) new URL(base + "/" + topic(c) + "/json?since=" + last).openConnection();
                h.setConnectTimeout(10000); h.setReadTimeout(100000); stream = h; // the server sends a keepalive about every 45 s
                try (BufferedReader r = new BufferedReader(new InputStreamReader(h.getInputStream(), StandardCharsets.UTF_8))) {
                    online = true; back = 1000; on.changed(); String l;
                    while (!stop && ep == epoch && (l = r.readLine()) != null) if (l.contains("\"event\":\"message\"")) line(c, ep, l);
                }
            } catch (IOException | GeneralSecurityException e) { /* retry below */ }
            stream = null; if (online) { online = false; on.changed(); }
            synchronized (this) { if (!stop && ep == epoch) { try { wait(back); } catch (InterruptedException e) { return; } back = Math.min(back * 2, 30000); } }
        }
    }
    void line(String c, int ep, String l) {
        Matcher i = ID.matcher(l), m = MSG.matcher(l); if (!i.find()) return;
        String[] p = null;
        if (m.find()) try { p = unseal(c, m.group(1)).split("\n", 5); } catch (GeneralSecurityException | RuntimeException e) { /* not from this circle */ }
        boolean good = p != null && p.length == 5 && p[2].matches("alerts|replies|members") && p[3].matches("[\\w-]{1,90}") && !p[1].equals(uid()), fresh = false;
        synchronized (this) {
            if (ep != epoch) return;
            conf.setProperty("last", i.group(1)); store(conf, "conf");
            if (good) { String k = p[2] + "/" + p[3]; fresh = !docs.containsKey(k); docs.setProperty(k, p[4]); store(docs, "docs");
                String mine = docs.getProperty("members/" + uid()); if (fresh && p[2].equals("members") && !p[4].contains("\"gone\":true") && mine != null) put("members", uid(), mine); } // introduce myself to a newcomer
        }
        if (good) { on.received(p[2], p[3], p[4], fresh); on.changed(); }
    }
}
