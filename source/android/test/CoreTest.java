package app.dayra.sos;
import com.sun.net.httpserver.*; import java.io.*; import java.net.*; import java.nio.file.*; import java.util.*; import java.util.concurrent.*;
/** Two phones and a stand-in for the relay server. */
public class CoreTest {
    static List<String> log = new CopyOnWriteArrayList<>(); static HttpServer s; static int port;
    static void up() throws Exception { s = HttpServer.create(new InetSocketAddress("127.0.0.1", port), 0); port = s.getAddress().getPort(); s.setExecutor(Executors.newCachedThreadPool());
        s.createContext("/", x -> { String[] u = x.getRequestURI().toString().substring(1).split("/json\\?since=");
            if (u.length == 1) { log.add(u[0] + " {\"id\":\"m" + log.size() + "\",\"event\":\"message\",\"message\":\"" + new String(x.getRequestBody().readAllBytes()) + "\"}"); x.sendResponseHeaders(200, -1); x.close(); return; }
            x.sendResponseHeaders(200, 0); OutputStream o = x.getResponseBody(); int i = u[1].equals("all") ? 0 : Integer.parseInt(u[1].substring(1)) + 1;
            try { while (true) { for (; i < log.size(); i++) if (log.get(i).startsWith(u[0] + " ")) o.write((log.get(i).substring(u[0].length() + 1) + "\n").getBytes()); o.write("{\"event\":\"keepalive\"}\n".getBytes()); o.flush(); Thread.sleep(50); } } catch (Exception e) { x.close(); } });
        s.start(); }
    static List<String> got = new CopyOnWriteArrayList<>();
    static Core phone(String n, File d) { Core c = new Core(d, "http://127.0.0.1:" + port, new Core.Listener() { public void changed() {} public void received(String a, String b, String j, boolean f) { got.add(n + ":" + a + "/" + b + ":" + f); } }); c.start(); return c; }
    static void check(String what, Callable<Boolean> t) throws Exception { long e = System.currentTimeMillis() + 9000; while (!t.call()) { if (System.currentTimeMillis() > e) { System.out.println("FAIL " + what + " " + got); System.exit(1); } Thread.sleep(30); } System.out.println("ok   " + what); }
    public static void main(String[] a) throws Exception { up(); File da = Files.createTempDirectory("a").toFile(), db = Files.createTempDirectory("b").toFile();
        Core A = phone("A", da), B = phone("B", db);
        A.put("members", A.uid(), "{\"name\":\"أنا\"}"); String code = A.newCode(); B.put("members", B.uid(), "{\"name\":\"خويا\"}");
        check("a wrong code is refused", () -> !B.join("ABC")); B.join(code.toLowerCase().replaceAll("(.{4})", "$1-"));
        check("both learn each other's name", () -> A.all().containsKey("members/" + B.uid()) && B.all().containsKey("members/" + A.uid()));
        A.put("alerts", "x1", "{\"note\":\"خطر\"}"); check("alert arrives with its Arabic text", () -> "{\"note\":\"خطر\"}".equals(B.all().get("alerts/x1")) && got.contains("B:alerts/x1:true"));
        check("the server never sees the text", () -> log.stream().noneMatch(l -> l.contains("note") || l.contains(code)));
        s.stop(0); A.put("alerts", "x2", "{}"); Thread.sleep(400); check("offline alert waits", () -> A.pending().contains("alerts/x2")); A.close();
        Core A2 = phone("A", da); up(); check("it is sent after an app restart and network return", () -> B.all().containsKey("alerts/x2") && A2.pending().isEmpty());
        Core C = phone("C", Files.createTempDirectory("c").toFile()); C.newCode(); A2.put("alerts", "x3", "{}"); check("x3 delivered", () -> B.all().containsKey("alerts/x3")); check("another circle sees nothing", () -> C.all().isEmpty());
        Core.MAX = 2; Core.capWait = 1500; C.put("members", C.uid(), "{\"name\":\"C\"}"); C.join(code); check("a circle that is full turns the next person away", () -> C.full && C.code().isEmpty() && C.others() == 0); check("and the others see that person as gone", () -> B.others() == 1); Core.MAX = 10;
        B.put("alerts", "x3", "{\"open\":false}"); check("update is not announced as new", () -> got.contains("A:alerts/x3:false")); B.leave(); check("leaving forgets the alerts and keeps my name", () -> B.code().isEmpty() && B.all().size() == 1 && A2.others() == 0); System.exit(0); } }
