if(!Object.hasOwn)Object.hasOwn=(a,k)=>Object.prototype.hasOwnProperty.call(a,k);
var _a;
{
  let hold2 = function(col, id, doc) {
    queue = queue.filter((q) => q.id != id);
    queue.push({ col, id, doc });
    ls.set("queue", queue);
    render2();
    return false;
  }, setPos2 = function(p, src) {
    pos = { lat: +p.lat.toFixed(5), lng: +p.lng.toFixed(5), at: Date.now(), src };
    ls.set("pos", pos);
  }, show2 = function(p) {
    const k = inCity(p);
    if (k != city) loadCity(k, true);
    map.setView([p.lat, p.lng], 15);
  }, drawMap2 = function(rs) {
    const keep = /* @__PURE__ */ new Set();
    for (const r of rs) {
      if (!ok(r)) continue;
      const c = cat(r.kind), on = r.id == cur && view == "detail", key = [r.kind, r.open, on].join();
      keep.add(r.id);
      let m = pinBy[r.id];
      if (!m) {
        m = pinBy[r.id] = L.marker([r.lat, r.lng]).on("click", () => openA2(r.id));
        pins.addLayer(m);
      }
      if (m._k != key) {
        m._k = key;
        m.options.title = m.options.alt = name(r) + ": " + c[3];
        m.setIcon(L.divIcon({ className: "", iconSize: [38, 38], iconAnchor: [19, 44], html: `<div class="pin k${c[1]} ${r.open ? "" : "closed"} ${on ? "on" : ""}">${svg(c[2])}</div>` }));
      }
    }
    for (const id in S.members) {
      const p = S.members[id];
      if (id == me || p.gone || !ok(p) || Date.now() - p.at > 864e5) continue;
      const k = "m" + id;
      keep.add(k);
      const t = (p.name || "؟") + "، بخير";
      let m = pinBy[k];
      if (!m) {
        m = pinBy[k] = L.marker(p, { interactive: false, keyboard: false });
        pins.addLayer(m);
      }
      m.setLatLng(p);
      if (m._k != t) {
        m._k = t;
        m.setIcon(L.divIcon({ className: "", iconSize: [0, 0], html: `<div class="who">${esc(t)}</div>` }));
      }
    }
    for (const k in pinBy) if (!keep.has(k)) {
      pins.removeLayer(pinBy[k]);
      delete pinBy[k];
    }
    if (ok(pos)) {
      meM ?? (meM = L.marker(pos, { interactive: false, keyboard: false, icon: L.divIcon({ className: "me", iconSize: [20, 20] }) }).addTo(map));
      meM.setLatLng(pos);
    }
    $("hint").hidden = !picking;
    $("hint").textContent = "اضغط على مكانك الحالي في الخريطة";
  }, render2 = function() {
    for (const v of ["home", "feed", "detail", "circle"]) $("v-" + v).hidden = v != view;
    $("nav").querySelectorAll("button").forEach((b) => b.dataset.v == view ? b.setAttribute("aria-current", "page") : b.removeAttribute("aria-current"));
    const A = all(), live = A.filter((r) => r.open && !r.ex && r.by != me), fresh = live.find((r) => !seenA.includes(r.id));
    $("cnt").hidden = !live.length;
    $("cnt").textContent = live.length;
    document.title = live.length ? `(${live.length}) Dayra SOS` : "Dayra SOS";
    $("alarm").hidden = !fresh || view == "detail" && cur == fresh.id;
    put($("alarm"), fresh ? `<b>${esc(name(fresh))}: ${cat(fresh.kind)[3]}</b><br>${ok(fresh) ? esc(area(fresh)) : "الموقع غير معروف"}، ${ago(fresh.at)}<br><button data-o="${esc(fresh.id)}">اعرض وأجب</button>` : "");
    $("where").textContent = ok(pos) ? `الموقع الذي سيُرسل: ${area(pos)}، سُجّل ${ago(pos.at)}.` : "لم تحدد موقعك بعد. سيُرسل التنبيه من دونه.";
    $("setpos").setAttribute("aria-pressed", picking);
    $("cats").querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", b.dataset.c == kind));
    $("mode").textContent = N ? !NS.code ? "لا توجد شبكة بعد. افتح «الشبكة» أولاً." : NS.online ? NS.web ? "متصل بالشبكة. سيرنّ لدى من يفتح التطبيق أو ثبّت ntfy." : "متصل بالشبكة. سترنّ هواتفهم." : "لا يوجد اتصال. ينتظر التنبيه عودة الاتصال، فأرسل SMS." : !loaded ? "جارٍ الاتصال بالشبكة..." : !navigator.onLine ? "لا يوجد إنترنت. ينتظر التنبيه عودة الاتصال، فأرسل SMS." : shared ? "متصل بالشبكة. يظهر التنبيه لديهم عندما يكون التطبيق مفتوحاً." : "الشبكة غير متصلة هنا. لن يصل التنبيه إلى أحد حتى ترسله عبر واتساب أو SMS.";
    $("ex").textContent = showEx ? "إخفاء الأمثلة" : "عرض الأمثلة";
    put($("list"), A.map((r) => {
      const c = cat(r.kind);
      return `<li class="it"><button data-o="${esc(r.id)}"><span class="ic k${c[1]}">${svg(c[2])}</span><span><b>${esc(name(r))}: ${c[3]}</b><span class="mut">${r.ex ? "مثال، " : ""}${ok(r) ? esc(area(r)) : "دون موقع"}، ${ago(r.at)}</span><span class="mut st ${r.open ? "pending" : "ok"}">${stat(r)}</span></span></button></li>`;
    }).join(""));
    $("none").hidden = !!A.length;
    const P = Object.values(S.members).filter((p) => !p.gone);
    put($("ppl"), P.map((p) => `<li><b>${esc(p.name || "؟")}${p.id == me ? " (أنت)" : ""}</b><span class="mut">${ok(p) ? `وصل بسلام ${ago(p.at)}` : ""}</span></li>`).join(""));
    $("pnone").textContent = P.length > 1 ? "" : N ? "سيظهر هنا كل من ينضم بالرمز ويكتب اسمه." : "لإضافة العائلة: اضغط زر المشاركة في الأعلى، وأرسل إليهم الدعوة مع صلاحية الكتابة (Editor)، ثم يكتب كل واحد اسمه هنا.";
    put($("cts"), contacts.map((c, i) => `<li><span><b>${esc(c.n)}</b><br><span class="mut" dir="ltr">+${esc(c.p)}</span></span><button data-x="${i}">حذف</button></li>`).join(""));
    if (N) {
      $("nat").hidden = false;
      $("nocode").hidden = !!NS.code;
      $("hascode").hidden = !NS.code;
      $("full").hidden = !NS.full;
      $("num").textContent = `${P.length} من ${NS.max || 10} أشخاص`;
      $("code").textContent = NS.code.replace(/(.{4})(?=.)/g, "$1-");
      put($("fix"), (NS.notif ? "" : '<div class="box"><b>الإشعارات متوقفة</b><p class="mut">لن يرنّ الهاتف من دونها.</p><button class="go" id="fn">تفعيل الإشعارات</button></div>') + (NS.battery ? "" : '<div class="box"><b>أبقِ التطبيق يعمل دائماً</b><p class="mut">حتى لا يوقفه Android عندما تكون الشاشة مطفأة.</p><button class="go" id="fb">السماح</button></div>') + (NS.web ? webBox() : ""));
    }
    if (view == "detail") detail2(A);
    drawMap2(A);
  }, detail2 = function(A) {
    var _a2;
    const r = A.find((x) => x.id == cur);
    if (!r) {
      view = "feed";
      return render2();
    }
    const c = cat(r.kind), mine = r.by == me && !r.ex;
    put($("dbody"), `<div class="row"><span class="ic k${c[1]}">${svg(c[2])}</span><span class="mut">${r.ex ? "مثال، " : ""}${ok(r) ? esc(area(r)) : "دون موقع"}، ${ago(r.at)}</span></div><h2 style="margin-top:10px">${esc(name(r))}: ${c[3]}</h2><p class="st ${r.open ? "pending" : "ok"}">${stat(r)}</p>${r.pat && r.at - r.pat > 6e5 ? `<p class="mut">الموقع قديم، سُجّل ${ago(r.pat)}.</p>` : ""}${r.note ? `<p style="white-space:pre-wrap;overflow-wrap:anywhere">${esc(r.note)}</p>` : ""}${ok(r) ? `<p class="row"><a href="https://www.google.com/maps?q=${r.lat},${r.lng}" target="_blank" rel="noopener">الطريق في Google Maps</a></p>` : ""}`);
    put($("own"), mine && r.open ? '<button class="go wide" id="fine">أنا بخير الآن</button>' : "");
    const t = msg(r), e = encodeURIComponent(t);
    put($("out"), mine && r.open ? `<div class="box"><b>أرسله إليهم خارج التطبيق أيضاً</b><p class="mut">تُفتح الرسالة جاهزة، وما عليك إلا الضغط على إرسال. تعمل رسائل SMS دون إنترنت.</p>${contacts.map((k) => `<div class="row" style="margin-bottom:8px"><span style="flex:1">${esc(k.n)}</span><a href="https://wa.me/${k.p}?text=${e}" target="_blank" rel="noopener">واتساب</a><a href="sms:+${k.p}?body=${e}">SMS</a></div>`).join("") || `<p class="row"><a href="https://wa.me/?text=${e}" target="_blank" rel="noopener">اختر من واتساب</a><button data-v="circle">أضف الأرقام</button></p>`}<button id="cpm">انسخ الرسالة</button></div>` : "");
    $("rep").hidden = mine || !r.open;
    const my = (_a2 = S.replies[r.id + "_" + me]) == null ? void 0 : _a2.r;
    $("rep").querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", b.dataset.r == my));
    const u = [...r.ups || [], ...Object.values(S.replies).filter((x) => x.aid == r.id && Number.isFinite(x.at)).map((x) => ({ at: x.at, text: name(x) + ": " + (Object.hasOwn(R, x.r) ? R[x.r] : x.text || "") }))].sort((a, b) => b.at - a.at);
    put($("tl"), [...u.map((x) => `<li><time>${ago(x.at)}</time>${esc(x.text)}</li>`), `<li><time>${ago(r.at)}</time>بدأ التنبيه</li>`].join(""));
  }, go2 = function(v) {
    view = v;
    picking = false;
    render2();
    $("main").scrollTop = 0;
  }, openA2 = function(id) {
    cur = id;
    if (!seenA.includes(id)) {
      seenA = [...seenA, id].slice(-200);
      ls.set("seenA", seenA);
    }
    $("up").value = "";
    go2("detail");
    const r = all().find((x) => x.id == id);
    if (ok(r)) show2(r);
  }, pull2 = function() {
    NS = JSON.parse(N.state());
    for (const c in S) S[c] = {};
    for (const k in NS.docs) {
      const i = k.indexOf("/");
      if (S[k.slice(0, i)]) S[k.slice(0, i)][k.slice(i + 1)] = { ...NS.docs[k], id: k.slice(i + 1) };
    }
    render2();
  };
  var hold = hold2, setPos = setPos2, show = show2, drawMap = drawMap2, render = render2, detail = detail2, go = go2, openA = openA2, pull = pull2;
  const $ = (i) => document.getElementById(i), esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => "&#" + c.charCodeAt(0) + ";");
  const svg = (p) => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`;
  const C = {
    danger: ["خطر", 0, '<path d="M12 3 2 20h20zM12 10v5M12 17.500v.1"/>', "أنا في خطر"],
    mug: ["اعتداء", 0, '<path d="m4 20 5-5M8 13l3 3M10 14 20 3v6l-7 8z"/>', "تعرضت لاعتداء وسرقة"],
    theft: ["سرقة", 0, '<path d="M5 8h14l1 12H4zM9 8V6a3 3 0 0 1 6 0v2"/>', "تعرضت للسرقة"],
    follow: ["ملاحقة", 0, '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>', "هناك من يلاحقني"],
    crash: ["حادث سير", 1, '<path d="M3 16v-4l2-5h14l2 5v4zM3 12h18M6 16v3M18 16v3"/>', "تعرضت لحادث سير"],
    fire: ["حريق", 1, '<path d="M12 3c1 4 6 6 6 11a6 6 0 0 1-12 0c0-2 1-4 3-5 0 2 1 3 2 3 1-3-1-5 1-9z"/>', "اندلع حريق"],
    health: ["حالة صحية", 2, '<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>', "أنا مريض وأحتاج إلى مساعدة"],
    lost: ["ضللت الطريق", 2, '<path d="M12 21s7-7 7-12a7 7 0 0 0-14 0c0 5 7 12 7 12z"/><circle cx="12" cy="9" r="2.500"/>', "ضللت الطريق ولا أعرف مكاني"],
    test: ["تجربة", 2, '<path d="m4 12 5 5L20 6"/>', "هذه مجرد تجربة"],
    other: ["مشكلة أخرى", 2, '<path d="M12 6v8M12 18v.1"/><circle cx="12" cy="12" r="10"/>', "لدي مشكلة وأحتاج إلى مساعدة"]
  };
  const cat = (k) => Object.hasOwn(C, k) ? C[k] : C.other;
  const CT = { rabat: ["الرباط وسلا", [34.012, -6.832]], kenitra: ["القنيطرة", [34.258, -6.585]] };
  const R = { come: "أنا قادم إليك", call: "اتصلت بالنجدة", saw: "رأيت التنبيه" };
  const ls = { get(k, d) {
    try {
      return JSON.parse(localStorage.getItem("pa_" + k)) ?? d;
    } catch {
      return d;
    }
  }, set(k, v) {
    try {
      localStorage.setItem("pa_" + k, JSON.stringify(v));
    } catch {
    }
  } };
  const T0 = Date.now(), mn = 6e4;
  const EX = [
    { id: "ex0", ex: 1, who: "سارة", kind: "follow", note: "خرجت من العمل، وأتجه نحو الترام.", lat: 33.9985, lng: -6.8475, at: T0 - 6 * mn, open: true, ups: [{ text: "كريم: أنا قادم إليك", at: T0 - 4 * mn }] },
    { id: "ex1", ex: 1, who: "كريم", kind: "crash", note: "تضررت السيارة، وأنا بخير.", lat: 34.2611, lng: -6.5792, at: T0 - 150 * mn, open: false, ups: [{ text: "كريم: أنا بخير", at: T0 - 95 * mn }] }
  ];
  const S = { alerts: {}, replies: {}, members: {} };
  const N = window.Native;
  let NS = N ? JSON.parse(N.state()) : null;
  let db = null, me = "local", shared = false, loaded = false, view = "home", cur = null, showEx = ls.get("ex", !N), city = ls.get("city", "rabat"), picking = false, kind = null, busy = false, places = [], queue = ls.get("queue", []), contacts = ls.get("contacts", []), seenA = ls.get("seenA", []), dirty = false;
  if (!Object.hasOwn(CT, city)) city = "rabat";
  let pos = ls.get("pos", null);
  const km = (a, b) => {
    const r = Math.PI / 180, x = (b.lng - a.lng) * r * Math.cos((a.lat + b.lat) / 2 * r), y = (b.lat - a.lat) * r;
    return 6371 * Math.hypot(x, y);
  };
  const area = (p) => {
    let b = null, d = 4;
    for (const x of places) {
      const k = km(p, { lat: x[1], lng: x[2] });
      if (k < d) {
        d = k;
        b = x[0];
      }
    }
    return b ? "بالقرب من " + b : p.lat.toFixed(4) + ", " + p.lng.toFixed(4);
  };
  const ago = (t) => {
    const m = Math.max(0, Math.round((Date.now() - t) / mn));
    return m < 1 ? "الآن" : m < 60 ? `منذ ${m} د` : m < 1440 ? `منذ ${Math.floor(m / 60)} س` : new Date(t).toLocaleDateString("ar-MA");
  };
  const ok = (p) => p && Number.isFinite(p.lat) && Number.isFinite(p.lng);
  const waiting = (id) => N ? NS.pending.includes("alerts/" + id) : queue.some((q) => q.id == id);
  const all = () => [...Object.values(S.alerts), ...queue.filter((q) => q.col == "alerts" && q.doc && !S.alerts[q.id]).map((q) => ({ ...q.doc, id: q.id })), ...showEx ? EX : []].filter((r) => Number.isFinite(r.at)).sort((a, b) => b.at - a.at);
  const name = (r) => {
    var _a2;
    return r.who || ((_a2 = S.members[r.by]) == null ? void 0 : _a2.name) || (r.by == me ? "أنا" : "أحد أفراد الشبكة");
  };
  let tt;
  const toast = (m) => {
    $("toast").textContent = m;
    $("toast").hidden = false;
    clearTimeout(tt);
    tt = setTimeout(() => $("toast").hidden = true, 6e3);
  };
  const nid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 8);
  const lim = (p) => Promise.race([p, new Promise((_, j) => setTimeout(() => j(Error("timeout")), 9e3))]);
  async function save(col, id, doc) {
    if (N) {
      N.put(col, id, JSON.stringify(doc));
      pull2();
      if (!NS.code) return false;
      for (let i = 0; i < 40 && NS.pending.includes(col + "/" + id); i++) {
        await new Promise((r) => setTimeout(r, 200));
        NS = JSON.parse(N.state());
      }
      pull2();
      return !NS.pending.includes(col + "/" + id);
    }
    if (!loaded || shared && !db || db && !navigator.onLine) return hold2(col, id, doc);
    if (db) {
      try {
        await lim(db.doc(col + "/" + id).set(doc));
      } catch {
        return hold2(col, id, doc);
      }
      S[col][id] = { ...doc, id };
      render2();
      return true;
    }
    S[col][id] = { ...doc, id };
    ls.set("data", S);
    render2();
    return false;
  }
  let fl = false;
  async function flush() {
    if (fl || !db || !navigator.onLine || !queue.length) return;
    fl = true;
    try {
      for (const q of [...queue]) {
        await lim(db.doc(q.col + "/" + q.id).set(q.doc));
        S[q.col][q.id] = { ...q.doc, id: q.id };
        queue = queue.filter((x) => x !== q);
        ls.set("queue", queue);
      }
      toast("عاد الاتصال، وأُرسل ما كان في الانتظار.");
    } catch {
    }
    fl = false;
    render2();
  }
  const guard = async (f) => {
    if (busy) return;
    busy = true;
    try {
      await f();
    } catch {
      toast("لم تنجح العملية. حاول مجدداً.");
    } finally {
      busy = false;
    }
  };
  const css = (v) => {
    const e = document.createElement("i");
    e.style.color = `var(${v})`;
    document.body.append(e);
    const c = getComputedStyle(e).color;
    e.remove();
    return c;
  };
  const map = L.map("map", { preferCanvas: true, zoomControl: false, minZoom: 11, maxZoom: 17, maxBoundsViscosity: 0.8 }).setView(CT[city][1], 13);
  L.control.zoom({ position: "topleft", zoomInTitle: "تكبير", zoomOutTitle: "تصغير" }).addTo(map);
  map.attributionControl.setPrefix(false).addAttribution("© OpenStreetMap contributors, Overture Maps");
  const rend = L.canvas({ padding: 0.3 }), dec = (a) => {
    const r = [];
    let y = 0, x = 0;
    for (let i = 0; i < a.length; i += 2) {
      y += a[i];
      x += a[i + 1];
      r.push([y / 1e5, x / 1e5]);
    }
    return r;
  };
  const styled = [], line = (d, v, w) => {
    const l = L.polyline(d, { renderer: rend, interactive: false, color: css(v), weight: w, smoothFactor: 1.2 });
    l._v = v;
    styled.push(l);
    return l;
  };
  const labels = L.layerGroup().addTo(map), pins = L.layerGroup().addTo(map), pinBy = {};
  let ring = null, meM = null, pickM = null, tiles = null, tl = {};
  const RW = { d: ["--r3", 2], c: ["--r2", 3], b: ["--r2", 4], a: ["--r1", 5], t: ["--tram", 1.5] }, roadL = {};
  const zoomW = () => {
    const z = map.getZoom(), f = z < 13 ? 0.6 : z < 15 ? 1 : 1.9;
    for (const k in roadL) roadL[k].setStyle({ weight: RW[k][1] * f });
    labels.clearLayers();
    for (const p of places) if (z >= 14 || p[3] == 1) labels.addLayer(L.marker([p[1], p[2]], { interactive: false, keyboard: false, icon: L.divIcon({ className: "pl" + (p[3] == 1 ? " m" : ""), html: esc(p[0]), iconSize: [150, 20] }) }));
  };
  const streets = () => {
    if (!tiles) return;
    const b = map.getBounds().pad(0.1), on = map.getZoom() >= 15;
    for (const k in tiles) {
      const [i, j] = k.split("_"), w = org[0] + i * 0.02, s = org[1] + j * 0.02, see = on && b.intersects([[s - 4e-3, w - 4e-3], [s + 0.024, w + 0.024]]);
      if (see) {
        tl[k] ?? (tl[k] = line(tiles[k].map(dec), "--r4", 2.5));
        if (!map.hasLayer(tl[k])) {
          tl[k].addTo(map);
          tl[k].bringToBack();
          sea == null ? void 0 : sea.bringToBack();
        }
      } else if (tl[k]) map.removeLayer(tl[k]);
    }
  };
  let sea = null, org = [0, 0], seq = 0;
  async function loadCity(k, fly) {
    city = k;
    ls.set("city", k);
    const n = ++seq;
    drawCity();
    if (fly) map.setMaxBounds(null).setView(CT[k][1], 13);
    try {
      const m = await (await fetch(k + ".json")).json();
      if (n != seq) return;
      for (const l of [...Object.values(roadL), ...Object.values(tl), sea]) l == null ? void 0 : l.remove();
      for (const q in roadL) delete roadL[q];
      tl = {};
      tiles = null;
      styled.length = 0;
      places = m.places;
      org = m.box;
      map.setMaxBounds([[org[1] - 0.02, org[0] - 0.02], [org[3] + 0.02, org[2] + 0.02]]);
      sea = L.polygon(m.sea.map((p) => p.map(dec)), { renderer: rend, interactive: false, stroke: false, fillOpacity: 1, fillColor: css("--sea") }).addTo(map);
      for (const q of ["d", "c", "b", "a", "t"]) if (m.roads[q]) roadL[q] = line(m.roads[q].map(dec), ...RW[q]).addTo(map);
      zoomW();
      render2();
      const t = await (await fetch(k + "-streets.json")).json();
      if (n == seq) {
        tiles = t;
        streets();
      }
    } catch {
      if (n == seq) toast("لم تُحمَّل الخريطة كاملة. لا يزال التنبيه يعمل.");
    }
  }
  const drawCity = () => {
    $("city").innerHTML = Object.entries(CT).map(([k, c]) => `<button data-city="${k}" aria-pressed="${k == city}">${c[0]}</button>`).join("");
  };
  map.on("zoomend", zoomW).on("moveend", streets);
  const recolor = () => {
    styled.forEach((l) => l.setStyle({ color: css(l._v) }));
    sea == null ? void 0 : sea.setStyle({ fillColor: css("--sea") });
  };
  matchMedia("(prefers-color-scheme:dark)").addEventListener("change", recolor);
  const themeMO = new MutationObserver(recolor);
  themeMO.observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  const sizeRO = new ResizeObserver(() => map.invalidateSize());
  sizeRO.observe($("map"));
  map.on("click", (e) => {
    if (!picking) return;
    setPos2(e.latlng, "map");
    picking = false;
    render2();
  });
  const inCity = (p) => p.lat > 34.14 ? "kenitra" : "rabat";
  const gps = () => new Promise((y, n) => navigator.geolocation ? navigator.geolocation.getCurrentPosition((g) => y({ lat: g.coords.latitude, lng: g.coords.longitude }), n, { enableHighAccuracy: true, timeout: 8e3, maximumAge: 15e3 }) : n());
  $("gps").onclick = async () => {
    $("gpst").textContent = "جارٍ تحديد موقعك...";
    try {
      const p = await gps();
      setPos2(p, "gps");
      $("gpst").textContent = "تم تحديد موقعك.";
      show2(p);
    } catch {
      if (N) N.loc();
      $("gpst").textContent = N ? "تعذّر تحديد موقعك. شغّل GPS واسمح للتطبيق، أو حدّد الموقع على الخريطة." : "لا يعمل GPS هنا. حدّد الموقع على الخريطة.";
      picking = true;
    }
    render2();
  };
  $("setpos").onclick = () => {
    picking = !picking;
    render2();
  };
  const NAV = [["home", "خطر", '<path d="M12 3 2 20h20zM12 10v5M12 17.500v.1"/>'], ["feed", "التنبيهات", '<path d="M6 9a6 6 0 0 1 12 0c0 6 2 7 2 7H4s2-1 2-7M10 20h4"/>'], ["circle", "الشبكة", '<circle cx="9" cy="8" r="4"/><path d="M2 21c0-5 3-8 7-8s7 3 7 8M16 4a4 4 0 0 1 0 8M19 14c2 1 3 4 3 7"/>']];
  $("nav").innerHTML = NAV.map((n) => `<button data-v="${n[0]}">${svg(n[2])}<span>${n[1]}</span>${n[0] == "feed" ? '<span id="cnt" hidden></span>' : ""}</button>`).join("");
  $("cats").innerHTML = Object.entries(C).filter(([k]) => k != "danger" && k != "test").map(([k, c]) => `<button data-c="${k}"><span class="ic k${c[1]}">${svg(c[2])}</span>${c[0]}</button>`).join("");
  $("rep").innerHTML = Object.entries(R).map(([k, t]) => `<button data-r="${k}">${t}</button>`).join("");
  const put = (e, h) => {
    if (e._h !== h) {
      e._h = h;
      e.innerHTML = h;
    }
  };
  const stat = (r) => r.kind == "test" ? waiting(r.id) ? "تجربة، بانتظار الاتصال" : "تجربة" : N && !NS.code && !r.ex && r.open ? "لا توجد شبكة، لم يصل إلى أحد" : waiting(r.id) ? "بانتظار الاتصال، لم يصل بعد" : r.open ? "لا يزال في خطر" : "انتهى الخطر، وهو بخير";
  const msg = (r) => {
    var _a2;
    return `${r.by == me && ((_a2 = S.members[me]) == null ? void 0 : _a2.name) ? S.members[me].name + ": " : ""}${cat(r.kind)[3]}!${r.note ? " " + r.note : ""}${ok(r) ? ` الموقع: https://www.google.com/maps?q=${r.lat},${r.lng}` : ""}`;
  };
  let last = null;
  async function send(k) {
    const id = nid(), doc = { by: me, kind: k, note: $("de").value.trim(), at: Date.now(), open: true, ...ok(pos) && k != "test" ? { lat: pos.lat, lng: pos.lng, pat: pos.at } : {} };
    last = { id, doc };
    $("de").value = "";
    kind = null;
    snap();
    const s = save("alerts", id, doc);
    if (N) openA2(id);
    const sent = await s;
    if (!N) openA2(id);
    toast(sent ? k == "test" ? "أُرسلت التجربة." : "أُرسل التنبيه إلى الشبكة. أرسله عبر واتساب أيضاً للتأكد." : "لم يصل التنبيه إلى أحد بعد. أرسله الآن عبر SMS أو واتساب.");
  }
  let pn = 0, pi = null;
  const calm = () => {
    clearInterval(pi);
    pi = null;
    $("panic").className = "";
    $("pt").textContent = "أنا في خطر";
    $("ps").textContent = "اضغط، ولديك 3 ثوانٍ للإلغاء";
  };
  const tick = () => {
    if (!pn) {
      calm();
      return guard(() => send("danger"));
    }
    $("pt").textContent = "سيُرسل خلال " + pn;
    $("ps").textContent = "اضغط للإلغاء";
    pn--;
  };
  $("panic").onclick = () => {
    if (pi) {
      calm();
      toast("أُلغي التنبيه.");
      return;
    }
    $("panic").className = "arm";
    pn = 3;
    pi = setInterval(tick, 1e3);
    tick();
    const t = Date.now();
    gps().then(async (p) => {
      var _a2;
      setPos2(p, "gps");
      render2();
      if (last && last.doc.at >= t && ((_a2 = S.alerts[last.id]) == null ? void 0 : _a2.open)) {
        last.doc = { ...last.doc, lat: pos.lat, lng: pos.lng, pat: pos.at };
        await save("alerts", last.id, last.doc);
      }
    }).catch(() => {
    });
  };
  document.addEventListener("click", (e) => {
    const b = e.target.closest("button");
    if (!b) return;
    const d = b.dataset;
    if (d.city) loadCity(d.city, true);
    else if (d.v) go2(d.v);
    else if (d.o) openA2(d.o);
    else if (d.c) {
      kind = kind == d.c ? null : d.c;
      $("err").textContent = "";
      render2();
      snap();
    } else if (d.x) {
      contacts.splice(+d.x, 1);
      ls.set("contacts", contacts);
      render2();
    } else if (d.r) guard(async () => {
      const r = all().find((x) => x.id == cur);
      if (r.ex) return toast("هذا مجرد مثال.");
      await save("replies", cur + "_" + me, { aid: cur, by: me, r: d.r, at: Date.now() });
    });
    else if (b.id == "fine") guard(async () => {
      const { id, ...x } = all().find((x2) => x2.id == cur);
      await save("alerts", id, { ...x, open: false });
      await save("replies", nid(), { aid: id, by: me, text: "أنا بخير", at: Date.now() });
    });
    else if (b.id == "cpm") navigator.clipboard.writeText(msg(all().find((x) => x.id == cur))).then(() => b.textContent = "تم النسخ").catch(() => b.textContent = "تعذّر النسخ");
  });
  $("send").onclick = () => guard(async () => {
    if (!kind) {
      $("err").textContent = "اختر ما حدث.";
      return;
    }
    await send(kind);
  });
  $("safe").onclick = () => guard(async () => {
    const o = S.members[me] || {};
    if (!o.name) {
      go2("circle");
      $("nm").focus();
      return toast("اكتب اسمك أولاً.");
    }
    const s = await save("members", me, { name: o.name, at: Date.now(), ...ok(pos) ? { lat: pos.lat, lng: pos.lng } : {} });
    toast(s ? "سترى الشبكة أنك وصلت بسلام." : "حُفظ هنا، ولم يصل إلى الشبكة بعد.");
  });
  $("nm").oninput = () => {
    dirty = true;
  };
  $("nmgo").onclick = () => guard(async () => {
    const n = $("nm").value.trim();
    if (!n) return;
    const { id, ...o } = S.members[me] || {};
    await save("members", me, { ...o, name: n });
    dirty = false;
    toast("تم حفظ الاسم.");
  });
  $("cgo").onclick = () => {
    let p = $("cp").value.replace(/[^\d+]/g, "").replace(/^(\+|00)/, "");
    if (/^0[5-8]\d{8}$/.test(p)) p = "212" + p.slice(1);
    const n = $("cn").value.trim();
    if (!n || !/^[1-9]\d{8,14}$/.test(p)) {
      $("cerr").textContent = "اكتب الاسم ورقماً صحيحاً، مثل 06 00 00 00 00.";
      return;
    }
    $("cerr").textContent = "";
    contacts.push({ n, p });
    ls.set("contacts", contacts);
    $("cn").value = $("cp").value = "";
    render2();
  };
  $("upgo").onclick = () => guard(async () => {
    const t = $("up").value.trim();
    if (!t) return;
    if (cur.startsWith("ex")) return toast("هذا مجرد مثال.");
    await save("replies", nid(), { aid: cur, by: me, text: t, at: Date.now() });
    $("up").value = "";
  });
  $("ex").onclick = () => {
    showEx = !showEx;
    ls.set("ex", showEx);
    render2();
  };
  $("sos").onclick = () => {
    $("sosloc").textContent = $("where").textContent;
    $("cploc").hidden = !ok(pos);
    $("dlg").showModal();
  };
  $("dx").onclick = () => $("dlg").close();
  $("cploc").onclick = () => navigator.clipboard.writeText(`${area(pos)} ${pos.lat}, ${pos.lng}`).then(() => $("cploc").textContent = "تم النسخ").catch(() => $("cploc").textContent = "تعذّر النسخ");
  addEventListener("online", () => {
    render2();
    flush();
  });
  addEventListener("offline", render2);
  const webBox = () => (/Android/.test(navigator.userAgent) ? '<div class="box"><b>تطبيق Android</b><p class="mut">حمّل ملف التطبيق، ثم افتحه للتثبيت.</p><p class="row"><a href="DayraSOS.apk" download>تحميل التطبيق</a></p></div>' : "") + (dyInstalled() ? "" : `<div class="box"><b>ثبّت التطبيق</b><p class="mut">${dyInstall() ? "سيظهر على شاشتك مثل أي تطبيق." : "في Chrome: اضغط ⋮ ثم «إضافة إلى الشاشة الرئيسية». على iPhone: افتحه في Safari، ثم المشاركة، ثم «إضافة إلى الشاشة الرئيسية»."}</p>${dyInstall() ? '<button class="go" id="ins">ثبّت الآن</button>' : ""}</div>`) + (NS.ring ? `<div class="box"><b>ليرنّ الهاتف والتطبيق مغلق</b><p class="mut">1. ثبّت تطبيق ntfy المجاني. 2. اضغط «ربط ntfy» واقبل الاشتراك. يصلك فقط أن شخصاً يحتاج إلى مساعدة، دون اسم أو موقع.</p><p class="row"><a href="https://play.google.com/store/apps/details?id=io.heckel.ntfy" target="_blank" rel="noopener">ntfy في Play Store</a><a href="ntfy://ntfy.sh/${NS.ring}">ربط ntfy</a></p><p class="mut">لم يعمل الربط؟ أضف هذا الاسم يدوياً في ntfy:</p><p dir="ltr" style="overflow-wrap:anywhere;user-select:all">${NS.ring}</p><button id="cpr">انسخ الاسم</button></div>` : "");
  let auto = null, first = true;
  if (N) {
    me = NS.uid;
    window.onNative = pull2;
    window.onNativeBack = () => {
      if ($("dlg").open) {
        $("dlg").close();
        return true;
      }
      if (view == "home") return false;
      go2(view == "detail" ? "feed" : "home");
      return true;
    };
    window.onNativePerm = () => {
      pull2();
      if (auto != null) navigator.geolocation.clearWatch(auto);
      auto = navigator.geolocation.watchPosition((g) => {
        setPos2({ lat: g.coords.latitude, lng: g.coords.longitude }, "gps");
        if (first && view != "detail") show2(pos);
        first = false;
        render2();
      }, () => {
      }, { enableHighAccuracy: true, maximumAge: 2e4, timeout: 3e4 });
    };
    const named = () => {
      var _a2;
      return ((_a2 = S.members[me]) == null ? void 0 : _a2.name) || ($("nm").focus(), $("nerr").textContent = "اكتب اسمك واحفظه أولاً.", false);
    };
    $("mk").onclick = () => {
      if (!named()) return;
      $("nerr").textContent = "";
      N.create();
      pull2();
    };
    $("jgo").onclick = () => {
      if (!named()) return;
      const k = N.join($("jc").value);
      $("nerr").textContent = k ? "" : "هذا الرمز غير صحيح. يتكون من 16 حرفاً.";
      if (k) {
        $("jc").value = "";
        pull2();
        toast("انضممت إلى الشبكة.");
      }
    };
    $("shc").onclick = () => N.share("انضم إليّ في Dayra SOS. افتح «الشبكة» وأدخل هذا الرمز: " + $("code").textContent);
    $("test").onclick = () => guard(() => send("test"));
    let sure = 0;
    $("lv").onclick = () => {
      if (Date.now() - sure > 5e3) {
        sure = Date.now();
        $("lv").textContent = "هل أنت متأكد؟ اضغط مرة أخرى";
        setTimeout(() => $("lv").textContent = "غادر الشبكة", 5e3);
        return;
      }
      sure = 0;
      N.leave();
      toast("غادرت الشبكة.");
    };
    document.addEventListener("click", (e) => {
      var _a2, _b;
      const i = (_a2 = e.target.closest("button")) == null ? void 0 : _a2.id;
      if (i == "fn") N.notif();
      if (i == "fb") N.battery();
      if (i == "ins") (_b = dyInstall()) == null ? void 0 : _b.prompt();
      if (i == "cpr") navigator.clipboard.writeText(NS.ring).then(() => toast("تم النسخ.")).catch(() => {
      });
    });
    window.dyToast = toast;
  }
  const hot = (_a = window.claude) == null ? void 0 : _a.hot, F = ["de", "up", "nm", "cn", "cp"], snap = () => hot == null ? void 0 : hot.snapshot(() => ({ view, cur, kind, f: Object.fromEntries(F.map((i) => [i, $(i).value])) }));
  document.addEventListener("input", snap);
  const start = (d) => {
    if (d == null ? void 0 : d.f) {
      kind = d.kind;
      cur = d.cur;
      view = d.view;
      for (const i of F) $(i).value = d.f[i] || "";
    }
    render2();
    loadCity(city);
  };
  (hot == null ? void 0 : hot.ready) ? hot.ready(start) : start(hot == null ? void 0 : hot.data);
  const local = () => {
    var _a2, _b;
    if (loaded) return;
    loaded = true;
    Object.assign(S, ls.get("data", {}));
    (_b = $("nm")).value || (_b.value = ((_a2 = S.members[me]) == null ? void 0 : _a2.name) || "");
    render2();
  };
  (async () => {
    var _a2;
    if (N) {
      loaded = true;
      shared = true;
      pull2();
      $("nm").value = ((_a2 = S.members[me]) == null ? void 0 : _a2.name) || "";
      const inv = NS.web && /^#j=([\w-]+)$/.exec(location.hash);
      if (inv) {
        history.replaceState(null, "", location.pathname);
        if (inv[1] != NS.code) {
          $("jc").value = inv[1];
          go2("circle");
          toast(NS.code ? "للانضمام عبر الدعوة الجديدة، غادر شبكتك الحالية أولاً." : "اكتب اسمك واحفظه، ثم اضغط «انضم».");
        }
      } else if (!NS.code) go2("circle");
      return onNativePerm();
    }
    const c = window.claude;
    if (!(c == null ? void 0 : c.use)) return local();
    const slow = setTimeout(() => {
      loaded = true;
      render2();
    }, 1e4);
    const [d, u] = await Promise.all(["db", "user"].map((n) => c.use(n).catch(() => null)));
    const id = d && u && await u.id();
    if (!id) {
      clearTimeout(slow);
      loaded = false;
      return local();
    }
    for (const q of queue) if (q.doc.by == "local") q.doc.by = id;
    const early = S.alerts;
    for (const k in early) if (early[k].by == "local") {
      const { id: _, ...x } = early[k];
      queue.push({ col: "alerts", id: k, doc: { ...x, by: id } });
    }
    me = id;
    db = d;
    shared = true;
    loaded = true;
    ls.set("queue", queue);
    for (const col of ["alerts", "replies", "members"]) d.collection(col).onSnapshot((s) => {
      var _a3;
      clearTimeout(slow);
      const n = {};
      s.docs.forEach((x) => n[x.id] = { ...x.data(), id: x.id });
      S[col] = n;
      if (col == "members" && !dirty && !$("nm").value) $("nm").value = ((_a3 = n[me]) == null ? void 0 : _a3.name) || "";
      render2();
    }, () => {
      shared = false;
      render2();
      toast("انقطع الاتصال بالشبكة. أعد فتح الصفحة.");
    });
    flush();
  })().catch(() => {
    loaded = false;
    local();
  });
  setInterval(() => {
    if (!document.hidden) {
      render2();
      flush();
    }
  }, 3e4);
}
