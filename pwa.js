{
  let alarm2 = function(j) {
    var _a, _b, _c;
    const who = ((_a = docs["members/" + j.by]) == null ? void 0 : _a.name) || "أحد أفراد الشبكة";
    let n = 0;
    quiet();
    loop = setInterval(() => {
      var _a2;
      if (n++ > 40) return quiet();
      (_a2 = navigator.vibrate) == null ? void 0 : _a2.call(navigator, [400, 150, 400]);
      if ((ac == null ? void 0 : ac.state) == "running") {
        const o = ac.createOscillator(), g = ac.createGain();
        o.type = "square";
        o.frequency.setValueAtTime(880, ac.currentTime);
        o.frequency.setValueAtTime(620, ac.currentTime + 0.35);
        g.gain.value = 0.35;
        o.connect(g).connect(ac.destination);
        o.start();
        o.stop(ac.currentTime + 0.7);
      }
    }, 1e3);
    if (document.hidden && ((_b = window.Notification) == null ? void 0 : _b.permission) == "granted") (_c = navigator.serviceWorker) == null ? void 0 : _c.ready.then((r) => r.showNotification(who + (j.kind == "test" ? ": تجربة" : ": يحتاج إلى مساعدة"), { body: "اضغط لرؤية الموقع", icon: "icon-192.png", tag: "alert", requireInteraction: true })).catch(() => {
    });
  };
  var alarm = alarm2;
  const BASE = window.DY_RELAY || "https://ntfy.sh", MAX = 10, ABC = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789", te = new TextEncoder(), td = new TextDecoder();
  const load = (k, d) => {
    try {
      return JSON.parse(localStorage.getItem("dy_" + k)) || d;
    } catch {
      return d;
    }
  }, store = (k, v) => {
    try {
      localStorage.setItem("dy_" + k, JSON.stringify(v));
    } catch {
    }
  };
  const rnd = (n) => crypto.getRandomValues(new Uint8Array(n)), hex = (b) => [...b].map((x) => x.toString(16).padStart(2, "0")).join(""), b64 = (b) => btoa(String.fromCharCode(...b)), un64 = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
  const conf = load("conf", {}), docs = load("docs", {});
  let out = load("out", []), epoch = 0, online = false, full = false, ctl = null, wake = () => {
  };
  if (!conf.uid) {
    conf.uid = hex(rnd(16));
    store("conf", conf);
  }
  const sha = async (s) => new Uint8Array(await crypto.subtle.digest("SHA-256", te.encode(s))), topic = async (c) => "pa" + hex((await sha("pa-topic:" + c)).slice(0, 15)), ringOf = async (c) => "dayra" + hex((await sha("pa-ring:" + c)).slice(0, 12));
  const key = async (c) => crypto.subtle.importKey("raw", await sha("pa-key:" + c), "AES-GCM", false, ["encrypt", "decrypt"]);
  const seal = async (c, s) => {
    const iv = rnd(12), e = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-GCM", iv }, await key(c), te.encode(s)));
    const a = new Uint8Array(12 + e.length);
    a.set(iv);
    a.set(e, 12);
    return b64(a);
  };
  const unseal = async (c, s) => {
    const a = un64(s);
    return td.decode(await crypto.subtle.decrypt({ name: "AES-GCM", iv: a.slice(0, 12) }, await key(c), a.slice(12)));
  };
  const changed = () => {
    var _a;
    return (_a = window.onNative) == null ? void 0 : _a.call(window);
  }, sleep = (ms) => new Promise((r) => {
    const t = setTimeout(r, ms), w = wake;
    wake = () => {
      clearTimeout(t);
      w();
      r();
    };
  });
  const kick = () => {
    ctl == null ? void 0 : ctl.abort();
    const w = wake;
    wake = () => {
    };
    w();
  };
  const others = () => Object.entries(docs).filter(([k, v]) => k.startsWith("members/") && k != "members/" + conf.uid && !v.gone).length;
  const timed = (u, o) => {
    const a = new AbortController(), t = setTimeout(() => a.abort(), 1e4);
    return fetch(u, { ...o, signal: a.signal }).finally(() => clearTimeout(t));
  };
  const post = async (c, k, j) => {
    const i = k.indexOf("/");
    return (await timed(BASE + "/" + await topic(c), { method: "POST", headers: { Firebase: "no" }, body: await seal(c, ["1", conf.uid, k.slice(0, i), k.slice(i + 1), JSON.stringify(j)].join("\n")) })).ok;
  };
  const ring = async (c, test) => (await timed(BASE + "/", { method: "POST", body: JSON.stringify({ topic: await ringOf(c), title: test ? "Dayra SOS: تجربة" : "Dayra SOS: شخص في خطر", message: test ? "هذه مجرد تجربة. هاتفك يرنّ بشكل صحيح." : "افتح Dayra SOS الآن لترى من هو وأين.", priority: 5, tags: ["rotating_light"], click: location.origin + location.pathname }) })).ok;
  const put = (k, j) => {
    docs[k] = j;
    store("docs", docs);
    if (conf.code) {
      out.push({ k, ring: k.startsWith("alerts/") && j.open && !load("rung", []).includes(k) });
      store("out", out);
    }
    const w = wake;
    wake = () => {
    };
    w();
  };
  async function sender() {
    let back = 1e3;
    for (; ; ) {
      if (!out.length || !conf.code) {
        await sleep(6e4);
        continue;
      }
      const q = out[0], c = conf.code, ep = epoch;
      let ok = false;
      try {
        ok = q.sent || !docs[q.k] || await post(c, q.k, docs[q.k]);
        if (ok && q.ring && docs[q.k]) {
          q.sent = true;
          ok = load("rung", []).includes(q.k) || await ring(c, docs[q.k].kind == "test");
          if (ok) store("rung", [...load("rung", []), q.k].slice(-50));
        }
      } catch {
        ok = false;
      }
      if (ok) {
        if (ep == epoch) {
          out = out.filter((x) => x !== q);
          store("out", out);
        }
        back = 1e3;
        changed();
      } else {
        await sleep(back);
        back = Math.min(back * 2, 3e4);
      }
    }
  }
  async function receiver() {
    let back = 1e3;
    for (; ; ) {
      const c = conf.code, ep = epoch;
      if (!c) {
        await sleep(6e4);
        continue;
      }
      let t;
      try {
        ctl = new AbortController();
        const a = ctl, alive = () => {
          clearTimeout(t);
          t = setTimeout(() => a.abort(), 1e5);
        };
        alive();
        const r = await fetch(`${BASE}/${await topic(c)}/json?since=${conf.last || "all"}`, { signal: a.signal });
        if (!r.ok) throw 0;
        online = true;
        back = 1e3;
        changed();
        const rd = r.body.getReader(), dec = new TextDecoder();
        let buf = "";
        for (; ; ) {
          const { done, value } = await rd.read();
          if (done || ep != epoch) break;
          alive();
          buf += dec.decode(value, { stream: true });
          let i;
          while ((i = buf.indexOf("\n")) >= 0) {
            const l = buf.slice(0, i);
            buf = buf.slice(i + 1);
            if (l) await line(c, ep, l);
          }
        }
      } catch {
      }
      clearTimeout(t);
      ctl = null;
      if (online) {
        online = false;
        changed();
      }
      if (ep == epoch) {
        await sleep(back);
        back = Math.min(back * 2, 3e4);
      }
    }
  }
  async function line(c, ep, l) {
    let m;
    try {
      m = JSON.parse(l);
    } catch {
      return;
    }
    if (m.event != "message") return;
    let p = null, j;
    try {
      const s = await unseal(c, m.message), a = s.split("\n");
      p = [...a.slice(0, 4), a.slice(4).join("\n")];
      j = JSON.parse(p[4]);
    } catch {
      p = null;
    }
    if (ep != epoch) return;
    conf.last = m.id;
    store("conf", conf);
    if (!p || !j || typeof j != "object" || p[1] == conf.uid || !/^(alerts|replies|members)$/.test(p[2]) || !/^[\w-]{1,90}$/.test(p[3])) return;
    const k = p[2] + "/" + p[3], fresh = !docs[k];
    docs[k] = j;
    store("docs", docs);
    const mine = docs["members/" + conf.uid];
    if (fresh && p[2] == "members" && !j.gone && mine) put("members/" + conf.uid, mine);
    if (fresh && p[2] == "alerts" && j.open && Date.now() - j.at < 36e5) alarm2(j);
    changed();
  }
  let ac = null, loop = null;
  const quiet = () => {
    clearInterval(loop);
    loop = null;
  };
  addEventListener("pointerdown", () => {
    try {
      ac ?? (ac = new AudioContext());
      ac.resume();
    } catch {
    }
    quiet();
  }, true);
  const enter = (c) => {
    const mine = docs["members/" + conf.uid];
    for (const k in docs) delete docs[k];
    out = [];
    epoch++;
    online = full = false;
    conf.code = c;
    conf.last = "all";
    conf.ring = "";
    store("conf", conf);
    store("docs", docs);
    store("out", out);
    if (mine) put("members/" + conf.uid, mine);
    ringOf(c).then((r) => {
      if (conf.code == c) {
        conf.ring = r;
        store("conf", conf);
        changed();
      }
    });
    const ep = epoch;
    setTimeout(() => {
      if (ep == epoch && others() >= MAX) {
        leave();
        full = true;
        changed();
      }
    }, window.DY_CAPWAIT || 15e3);
    kick();
    changed();
  };
  const leave = () => {
    const c = conf.code;
    if (!c) return;
    post(c, "members/" + conf.uid, { gone: true }).catch(() => {
    });
    const mine = docs["members/" + conf.uid];
    for (const k in docs) delete docs[k];
    if (mine) docs["members/" + conf.uid] = mine;
    out = [];
    epoch++;
    online = false;
    delete conf.code;
    delete conf.ring;
    store("conf", conf);
    store("docs", docs);
    store("out", out);
    kick();
    changed();
  };
  window.Native = {
    state: () => JSON.stringify({ web: true, uid: conf.uid, code: conf.code || "", ring: conf.ring || "", online, full, max: MAX, docs, pending: out.map((q) => q.k), notif: !window.Notification || Notification.permission != "default", battery: true }),
    put: (c, i, j) => put(c + "/" + i, JSON.parse(j)),
    create: () => {
      const c = [...rnd(16)].map((x) => ABC[x & 31]).join("");
      enter(c);
      return c;
    },
    join: (c) => {
      c = c.toUpperCase().replace(/[^A-Z0-9]/g, "");
      if (!new RegExp(`^[${ABC}]{16}$`).test(c)) return false;
      if (c != conf.code) enter(c);
      return true;
    },
    leave,
    share: (t) => {
      const x = t + "\n" + location.origin + location.pathname + "#j=" + conf.code;
      (navigator.share ? navigator.share({ text: x }) : navigator.clipboard.writeText(x).then(() => {
        var _a;
        (_a = window.dyToast) == null ? void 0 : _a.call(window, "تم نسخ الدعوة. الصقها في واتساب.");
      })).catch(() => {
      });
    },
    loc() {
    },
    battery() {
    },
    notif: () => Notification.requestPermission().then(changed)
  };
  sender();
  receiver();
  addEventListener("online", kick);
  document.addEventListener("visibilitychange", () => {
    if (!document.hidden) {
      if (!online) kick();
      changed();
    }
  });
  if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {
  });
  let ask = null;
  addEventListener("beforeinstallprompt", (e) => {
    e.preventDefault();
    ask = e;
    changed();
  });
  window.dyInstall = () => ask;
  window.dyInstalled = () => matchMedia("(display-mode: standalone)").matches || navigator.standalone === true;
}
