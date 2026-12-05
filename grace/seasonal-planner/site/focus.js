/* Ahead of the Game: 7-Product Focus System (Grace's idea, 2026-12-01; 10 -> 7 on 2026-12-05, msg 1055).
   3 proven, 2 seasonal, 1 trending, 1 new product test. GMV per video added (msg 1056). Lineup never resets by itself;
   products are replaced one at a time. Check-ins on the 1st and 15th. Data lives in the same
   saved state as the countdown (state.products), so backup/restore carries it. */
(function () {
  "use strict";
  var A = window.AHEAD; if (!A) return;
  var CATS = [
    { k: "proven", label: "Proven", n: 3, desc: "Already made sales or did really well" },
    { k: "seasonal", label: "Seasonal", n: 2, desc: "For an upcoming holiday, season or event" },
    { k: "trending", label: "Trending", n: 1, desc: "A trending or viral product to try every 2 weeks", biweekly: true },
    { k: "testing", label: "New Product Test", n: 1, desc: "A new product to test every 2 weeks", biweekly: true }
  ];
  var CAT = {}; CATS.forEach(function (c) { CAT[c.k] = c; });
  var TOTAL = CATS.reduce(function (a, c) { return a + c.n; }, 0);
  var IDEA_TYPES = ["Hook", "Angle", "Content idea", "Script idea"];
  var REASONS = ["No sales", "Season is over", "2-week test is done", "Found a better product", "Other"];
  var ui = { addFor: null, replaceId: null, tab: "overview", ideaFilter: "All", confirmDel: null, planOpen: false };

  function S() {
    if (!Array.isArray(A.state.products)) A.state.products = [];
    A.state.products.forEach(function (p) { if (!CAT[p.cat]) { p.oldCat = p.cat; p.cat = "proven"; if (p.status === "active") p.status = "planned"; } });
    return A.state.products;
  }
  function uid() { return Date.now().toString(36) + Math.random().toString(36).slice(2, 7); }
  function iso(dt) { return dt.getFullYear() + "-" + String(dt.getMonth() + 1).padStart(2, "0") + "-" + String(dt.getDate()).padStart(2, "0"); }
  function parse(s) { var p = String(s || "").split("-"); return p.length === 3 ? new Date(+p[0], +p[1] - 1, +p[2]) : null; }
  function save() { A.save(); }
  function byId(id) { return S().filter(function (p) { return p.id === id; })[0]; }
  function active(cat) { return S().filter(function (p) { return p.status === "active" && (!cat || p.cat === cat); }); }
  function safeUrl(u) { u = String(u || "").trim(); if (!u) return ""; if (!/^https?:\/\//i.test(u)) u = "https://" + u; return /^https:\/\/|^http:\/\//i.test(u) ? u : ""; }

  // ---- tiny DOM helper (text only, never HTML) ----
  function h(tag, attrs, kids) {
    var e = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      var v = attrs[k]; if (v == null || v === false) return;
      if (k === "class") e.className = v; else if (k === "text") e.textContent = v;
      else if (k.slice(0, 2) === "on") e.addEventListener(k.slice(2), v);
      else if (k === "value") e.value = v; else if (k === "checked") e.checked = !!v;
      else e.setAttribute(k, v === true ? "" : v);
    });
    (kids || []).forEach(function (c) { if (c == null || c === false) return; e.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
    return e;
  }
  function btn(text, fn, cls) { return h("button", { class: cls || "", type: "button", onclick: fn, text: text }); }
  function linkOut(text, url) { var u = safeUrl(url); return u ? h("a", { href: u, target: "_blank", rel: "noopener", text: text }) : null; }
  function copy(text, el) {
    function done() { if (el) { var t = el.textContent; el.textContent = "Copied"; setTimeout(function () { el.textContent = t; }, 1200); } }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, function () { fallback(); });
    else fallback();
    function fallback() { var ta = h("textarea", { value: text, style: "position:fixed;opacity:0" }); document.body.appendChild(ta); ta.select(); try { document.execCommand("copy"); done(); } catch (e) {} ta.remove(); }
  }

  // ---- dates, moments, stats ----
  function moments() { return A.upcoming(); }
  function momentOf(p) { if (!p.moment) return null; return moments().filter(function (m) { return m.key === p.moment; })[0] || null; }
  function momentLabel(p) { var m = momentOf(p); if (m) return m.name + " · " + A.fmt(m.date); return p.moment ? "Season is over" : ""; }
  function nextCheckin() { var t = A.today(); if (t.getDate() === 1 || t.getDate() === 15) return t; return t.getDate() < 15 ? new Date(t.getFullYear(), t.getMonth(), 15) : new Date(t.getFullYear(), t.getMonth() + 1, 1); }
  function stats(p) {
    var t = A.today(), since14 = A.addDays(t, -14), since30 = A.addDays(t, -30), s = { videos: 0, views: 0, sales: 0, earn: 0, gmv: 0, sales14: 0, sales30: 0 };
    (p.perf || []).forEach(function (r) {
      var d = parse(r.date); s.videos++; s.views += +r.views || 0; s.sales += +r.sales || 0; s.earn += +r.earn || 0; s.gmv += +r.gmv || 0;
      if (d && d >= since14) s.sales14 += +r.sales || 0; if (d && d >= since30) s.sales30 += +r.sales || 0;
    });
    return s;
  }
  function rotateBy(p) { var a = parse(p.added); return a ? A.addDays(a, 14) : null; }
  function money(n) { return "$" + (Math.round(n * 100) / 100).toLocaleString(undefined, { minimumFractionDigits: n % 1 ? 2 : 0, maximumFractionDigits: 2 }); }
  function num(n) { return (+n || 0).toLocaleString(); }

  // ---- alerts: what needs attention ----
  function alerts() {
    var t = A.today(), out = [];
    CATS.forEach(function (c) { var extra = active(c.k).length - c.n; if (extra > 0) out.push({ lvl: "now", text: c.label + " now has " + c.n + " spot" + (c.n > 1 ? "s" : "") + " but " + active(c.k).length + " products. Tap Replace on " + extra + " to move " + (extra > 1 ? "them" : "it") + " to your bench.", go: "add:" + c.k }); });
    var moved = S().filter(function (p) { return p.oldCat && p.status === "planned"; }).length; if (moved) out.push({ lvl: "soon", text: moved + " evergreen product" + (moved > 1 ? "s are" : " is") + " in Up next. Add them as Proven or bench them.", go: null });
    CATS.forEach(function (c) { var free = c.n - active(c.k).length; if (free > 0) out.push({ lvl: "soon", text: free + " empty " + c.label.toLowerCase() + " spot" + (free > 1 ? "s" : "") + ". Add a product to fill it.", go: "add:" + c.k }); });
    active().forEach(function (p) {
      var s = stats(p);
      if (CAT[p.cat].biweekly) { var r = rotateBy(p); if (r && t >= r) out.push({ lvl: "now", text: p.name + ": your 2 weeks are up. " + (s.sales ? "It sold " + s.sales + ", so move it to Proven or keep testing." : "No sales logged, so swap in a new " + CAT[p.cat].label.toLowerCase() + " product."), go: p.id }); }
      if (p.cat === "seasonal") { var m = momentOf(p); if (!m && p.moment) out.push({ lvl: "now", text: p.name + ": the season is over. Swap in a product for the next holiday.", go: p.id }); else if (m && m.cur >= 0) out.push({ lvl: "now", text: p.name + " (" + m.name + "): " + ["pick it and ask for samples", "film now", "start posting", "post every day"][m.cur] + ".", go: p.id }); }
      if (p.cat === "proven") { var a = parse(p.added); if (a && A.diff(t, a) >= 14 && s.sales30 === 0) out.push({ lvl: "soon", text: p.name + ": no sales logged in 30 days. Log your results or think about swapping it.", go: p.id }); }
    });
    S().filter(function (p) { return p.status === "planned"; }).forEach(function (p) {
      var m = momentOf(p); if (m && A.diff(m.steps[0], t) <= 14) out.push({ lvl: m.cur >= 0 ? "now" : "soon", text: p.name + " is planned for " + m.name + ". Step 1 " + (m.cur >= 0 ? "started " : "starts ") + A.fmt(m.steps[0]) + ". Add it to your lineup.", go: p.id });
    });
    var ci = nextCheckin(); if (A.diff(ci, t) === 0) out.unshift({ lvl: "now", text: "Check-in day. Look at each product's results and swap out what isn't working.", go: null });
    return out;
  }

  // ---- add / plan form ----
  function productForm(opts) {
    var cat = opts.cat, planned = !!opts.planned;
    var name = h("input", { type: "text", id: "nf-name", placeholder: "Product name", maxlength: "120" });
    var link = h("input", { type: "url", id: "nf-link", placeholder: "TikTok Shop link (optional)", inputmode: "url" });
    var catSel = h("select", { id: "nf-cat" }, CATS.map(function (c) { return h("option", { value: c.k, text: c.label }); })); catSel.value = cat || "seasonal";
    var momSel = h("select", { id: "nf-mom" }, [h("option", { value: "", text: "Which holiday or season?" })].concat(moments().map(function (m) { return h("option", { value: m.key, text: m.name + " · " + A.fmt(m.date, true) }); })));
    var momRow = h("label", { class: "f" }, ["Holiday or season", momSel]);
    function sync() { momRow.hidden = catSel.value !== "seasonal"; } catSel.addEventListener("change", sync); sync();
    var err = h("div", { class: "ferr", role: "alert" });
    var bench = S().filter(function (p) { return (p.status === "planned" || p.status === "retired") && (planned || p.cat === cat || p.status === "retired"); });
    var form = h("form", { class: "pform" }, [
      h("div", { class: "ftitle", text: planned ? "Plan a product for later" : "Add a " + CAT[cat].label.toLowerCase() + " product" }),
      h("label", { class: "f" }, ["Name", name]),
      planned ? h("label", { class: "f" }, ["Group", catSel]) : null,
      momRow,
      h("label", { class: "f" }, ["TikTok Shop link", link]),
      err,
      h("div", { class: "row" }, [h("button", { type: "submit", class: "primary", text: planned ? "Save to Up next" : "Add to lineup" }), btn("Cancel", function () { ui.addFor = null; ui.planOpen = false; draw(); })])
    ]);
    if (!planned && bench.length) {
      var pick = h("select", { id: "nf-pick" }, [h("option", { value: "", text: "Or bring back a saved product…" })].concat(bench.map(function (p) { return h("option", { value: p.id, text: p.name + " (" + (p.status === "planned" ? "up next" : "benched") + ")" }); })));
      pick.addEventListener("change", function () { var p = byId(pick.value); if (!p) return; p.status = "active"; p.cat = cat; p.added = iso(A.today()); delete p.retired; delete p.reason; ui.addFor = null; save(); draw(); });
      form.insertBefore(h("label", { class: "f" }, [pick]), err);
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var n = name.value.trim(); if (!n) { err.textContent = "Type the product name first."; name.focus(); return; }
      var c = planned ? catSel.value : cat;
      if (!planned && active(c).length >= CAT[c].n) { err.textContent = CAT[c].label + " is full. Replace one first."; return; }
      if (c === "seasonal" && !momSel.value && planned) { err.textContent = "Pick the holiday or season it's for."; return; }
      S().push({ id: uid(), name: n, cat: c, status: planned ? "planned" : "active", link: link.value.trim(), winVideo: "", moment: c === "seasonal" ? momSel.value : "", notes: "", added: iso(A.today()), scripts: [], ideas: [], perf: [] });
      ui.addFor = null; ui.planOpen = false; save(); draw();
    });
    setTimeout(function () { name.focus(); }, 0);
    return form;
  }

  // ---- dashboard ----
  function slotCard(p) {
    var s = stats(p), c = CAT[p.cat], chip = null, t = A.today();
    if (c.biweekly) { var r = rotateBy(p); chip = h("span", { class: "chip " + (r && t >= r ? "now" : "later"), text: r && t >= r ? "Rotate now" : "Rotate by " + A.fmt(r) }); }
    else if (p.cat === "seasonal") { var m = momentOf(p); chip = h("span", { class: "chip " + (!m ? "now" : m.cur >= 0 ? "now" : "later"), text: !m ? (p.moment ? "Season is over" : "Pick a holiday") : m.cur >= 0 ? m.name + ": " + ["pick + samples", "film", "start posting", "post daily"][m.cur] : m.name + " · " + A.fmt(m.date) }); }
    else if (s.sales14) chip = h("span", { class: "chip past", text: s.sales14 + " sold in 2 weeks" });
    var card = h("article", { class: "slot" }, [
      h("div", { class: "slot-top" }, [
        h("button", { class: "slot-name", type: "button", onclick: function () { go("p-" + p.id); }, text: p.name }),
        chip
      ]),
      h("div", { class: "slot-stats", text: num(s.sales) + " sales · " + s.videos + " videos · " + (p.scripts || []).length + " scripts · " + (p.ideas || []).length + " ideas" }),
      h("div", { class: "row" }, [
        btn("Open", function () { go("p-" + p.id); }, "small"),
        p.cat === "testing" || p.cat === "trending" ? (s.sales ? btn("Move to Proven", function () { promote(p); }, "small") : null) : null,
        btn(ui.replaceId === p.id ? "Keep it" : "Replace", function () { ui.replaceId = ui.replaceId === p.id ? null : p.id; draw(); }, "small ghost")
      ])
    ]);
    if (ui.replaceId === p.id) card.appendChild(replacePanel(p));
    return card;
  }
  function replacePanel(p) {
    var sel = h("select", { id: "rp-" + p.id }, REASONS.map(function (r) { return h("option", { value: r, text: r }); }));
    if (p.cat === "seasonal" && !momentOf(p)) sel.value = "Season is over"; else if (CAT[p.cat].biweekly) sel.value = "2-week test is done";
    return h("div", { class: "replace" }, [
      h("label", { class: "f" }, ["Why are you swapping it?", sel]),
      h("p", { class: "note", text: "It moves to your bench with its scripts, ideas and results, so you can bring it back any time." }),
      btn("Bench it and add a new one", function () { p.status = "retired"; p.retired = iso(A.today()); p.reason = sel.value; ui.replaceId = null; ui.addFor = p.cat; save(); draw(); }, "primary small")
    ]);
  }
  function promote(p) {
    if (active("proven").length >= CAT.proven.n) { A.say("Proven is full. Replace one of your proven products first, then move this one up."); return; }
    p.cat = "proven"; p.added = iso(A.today()); save(); A.say(p.name + " is now a Proven product. Your " + "testing spot is open."); draw();
  }

  function drawDashboard(root) {
    var t = A.today(), filled = active().length, ci = nextCheckin();
    var rotations = S().filter(function (p) { var d = parse(p.retired); return d && d.getMonth() === t.getMonth() && d.getFullYear() === t.getFullYear(); }).length;
    root.appendChild(h("section", { class: "fhead" }, [
      h("div", { class: "eyebrow", text: "Your lineup · " + t.toLocaleDateString(undefined, { month: "long", year: "numeric" }) }),
      h("h2", { text: TOTAL + "-Product Focus" }),
      h("div", { class: "kpis" }, [
        h("div", null, [h("b", { text: filled + "/" + TOTAL }), h("small", { text: "spots filled" })]),
        h("div", null, [h("b", { text: A.diff(ci, t) === 0 ? "Today" : A.fmt(ci) }), h("small", { text: "next check-in" })]),
        h("div", null, [h("b", { text: String(rotations) }), h("small", { text: "swaps this month" })])
      ]),
      h("p", { class: "sub", text: "Focus on " + TOTAL + " products at a time. Your lineup stays put month to month; on the 1st and 15th, swap out only what isn't working." })
    ]));
    var al = alerts();
    if (al.length) root.appendChild(h("section", { class: "today" }, [
      h("h2", { text: "Needs your attention" }),
      h("ul", { class: "todo" }, al.slice(0, 8).map(function (a) {
        return h("li", null, [h("span", { class: "tag " + a.lvl, text: a.lvl === "now" ? "Now" : "Soon" }), h("div", { class: "what" }, [a.go ? h("button", { class: "linkish", type: "button", text: a.text, onclick: function () { if (a.go.slice(0, 4) === "add:") { ui.addFor = a.go.slice(4); draw(); var g = document.getElementById("grp-" + ui.addFor); if (g) g.scrollIntoView({ block: "start" }); } else go("p-" + a.go); } }) : h("span", { class: "plain", text: a.text })])]);
      }))
    ]));
    CATS.forEach(function (c) {
      var list = active(c.k), grp = h("section", { class: "grp", id: "grp-" + c.k }, [
        h("div", { class: "grp-head" }, [h("h3", { text: c.label + " " }, [h("span", { class: "cnt", text: list.length + "/" + c.n })]), h("span", { class: "note", text: c.desc })])
      ]);
      var grid = h("div", { class: "slots" });
      list.forEach(function (p) { grid.appendChild(slotCard(p)); });
      for (var i = list.length; i < c.n; i++) grid.appendChild(ui.addFor === c.k && i === list.length ? h("div", { class: "slot empty" }, [productForm({ cat: c.k })]) : h("button", { class: "slot empty addbtn", type: "button", onclick: function () { ui.addFor = c.k; draw(); }, text: "+ Add a " + c.label.toLowerCase() + " product" }));
      grp.appendChild(grid); root.appendChild(grp);
    });
    // up next
    var planned = S().filter(function (p) { return p.status === "planned"; }).sort(function (a, b) { var ma = momentOf(a), mb = momentOf(b); return (ma ? ma.date : 0) - (mb ? mb.date : 0); });
    var up = h("section", { class: "grp" }, [h("div", { class: "grp-head" }, [h("h3", { text: "Up next " }, [h("span", { class: "cnt", text: String(planned.length) })]), h("span", { class: "note", text: "Plan seasonal products early, then add them when their step 1 date comes." })])]);
    planned.forEach(function (p) {
      var free = active(p.cat).length < CAT[p.cat].n;
      up.appendChild(h("div", { class: "line" }, [
        h("button", { class: "slot-name", type: "button", text: p.name, onclick: function () { go("p-" + p.id); } }),
        h("span", { class: "note", text: CAT[p.cat].label + (p.moment ? " · " + momentLabel(p) : "") }),
        free ? btn("Add to lineup", function () { p.status = "active"; p.added = iso(A.today()); save(); draw(); }, "small") : h("span", { class: "note", text: CAT[p.cat].label + " is full" })
      ]));
    });
    up.appendChild(ui.planOpen ? productForm({ planned: true, cat: "seasonal" }) : btn("+ Plan a product", function () { ui.planOpen = true; draw(); }, "small"));
    root.appendChild(up);
    // bench
    var benched = S().filter(function (p) { return p.status === "retired"; }).sort(function (a, b) { return String(b.retired).localeCompare(String(a.retired)); });
    if (benched.length) {
      var det = h("details", { class: "grp" }, [h("summary", { text: "Bench and swap history (" + benched.length + ")" })]);
      benched.forEach(function (p) {
        var s = stats(p);
        det.appendChild(h("div", { class: "line" }, [
          h("button", { class: "slot-name", type: "button", text: p.name, onclick: function () { go("p-" + p.id); } }),
          h("span", { class: "note", text: CAT[p.cat].label + " · benched " + (parse(p.retired) ? A.fmt(parse(p.retired)) : "") + " · " + (p.reason || "") + " · " + num(s.sales) + " sales" }),
          btn("Bring back", function () { p.status = "planned"; delete p.retired; save(); A.say(p.name + " is back in Up next."); draw(); }, "small ghost")
        ]));
      });
      root.appendChild(det);
    }
  }

  // ---- product workspace ----
  function field(label, input) { return h("label", { class: "f" }, [label, input]); }
  function bindText(p, key, el) { el.value = p[key] || ""; el.addEventListener("input", function () { p[key] = el.value; save(); }); return el; }
  function drawProduct(root, p) {
    var s = stats(p);
    root.appendChild(h("div", { class: "row" }, [btn("← Back to lineup", function () { go("focus"); }, "small ghost")]));
    var title = bindText(p, "name", h("input", { type: "text", class: "ptitle", id: "pt-name", "aria-label": "Product name", maxlength: "120" }));
    title.addEventListener("change", function () { if (!p.name.trim()) { p.name = "Untitled product"; title.value = p.name; save(); } });
    var stLabel = p.status === "active" ? "In your lineup" : p.status === "planned" ? "Up next" : "On the bench";
    root.appendChild(h("section", { class: "phead" }, [
      h("div", { class: "eyebrow", text: CAT[p.cat].label + " · " + stLabel }),
      title,
      h("div", { class: "kpis" }, [
        h("div", null, [h("b", { text: num(s.sales) }), h("small", { text: "sales" })]),
        h("div", null, [h("b", { text: money(s.gmv) }), h("small", { text: "GMV" })]),
        h("div", null, [h("b", { text: money(s.earn) }), h("small", { text: "earned" })]),
        h("div", null, [h("b", { text: num(s.views) }), h("small", { text: "views" })]),
        h("div", null, [h("b", { text: String(s.videos) }), h("small", { text: "videos logged" })])
      ])
    ]));
    var tabs = [["overview", "Overview"], ["scripts", "Scripts (" + (p.scripts || []).length + ")"], ["ideas", "Ideas (" + (p.ideas || []).length + ")"], ["results", "Results"]];
    root.appendChild(h("div", { class: "filters ptabs", role: "tablist" }, tabs.map(function (t) { return h("button", { type: "button", role: "tab", "aria-selected": String(ui.tab === t[0]), "aria-pressed": String(ui.tab === t[0]), onclick: function () { ui.tab = t[0]; draw(); }, text: t[1] }); })));
    var body = h("section", { class: "pbody" }); root.appendChild(body);
    if (ui.tab === "overview") overview(body, p);
    if (ui.tab === "scripts") scriptsTab(body, p);
    if (ui.tab === "ideas") ideasTab(body, p);
    if (ui.tab === "results") resultsTab(body, p);
  }
  function overview(body, p) {
    var catSel = h("select", { id: "po-cat" }, CATS.map(function (c) { return h("option", { value: c.k, text: c.label }); })); catSel.value = p.cat;
    var err = h("div", { class: "ferr", role: "alert" });
    catSel.addEventListener("change", function () {
      if (p.status === "active" && active(catSel.value).length >= CAT[catSel.value].n) { err.textContent = CAT[catSel.value].label + " is full. Replace one there first."; catSel.value = p.cat; return; }
      p.cat = catSel.value; p.added = iso(A.today()); save(); draw();
    });
    var link = bindText(p, "link", h("input", { type: "url", id: "po-link", placeholder: "Paste the TikTok Shop product link", inputmode: "url" }));
    var win = bindText(p, "winVideo", h("input", { type: "url", id: "po-win", placeholder: "Paste the link to the video that made a sale", inputmode: "url" }));
    var notes = bindText(p, "notes", h("textarea", { id: "po-notes", placeholder: "Price, commission, sample status, what buyers love…" }));
    body.appendChild(field("Group", catSel)); body.appendChild(err);
    if (p.cat === "seasonal") {
      var mom = h("select", { id: "po-mom" }, [h("option", { value: "", text: "Which holiday or season?" })].concat(moments().map(function (m) { return h("option", { value: m.key, text: m.name + " · " + A.fmt(m.date, true) }); })));
      mom.value = momentOf(p) ? p.moment : ""; mom.addEventListener("change", function () { p.moment = mom.value; save(); draw(); });
      body.appendChild(field("Holiday or season", mom));
      var m = momentOf(p);
      if (m) body.appendChild(h("div", { class: "rail" }, m.steps.map(function (d, i) { return h("div", { class: "step" + (i < m.cur ? " passed" : i === m.cur ? " current" : "") }, [h("span", { class: "lbl", text: ["Pick + samples", "Film", "Start posting", "Post daily"][i] }), h("span", { class: "when", text: A.fmt(d) })]); })));
    }
    body.appendChild(h("div", { class: "f" }, [h("span", { text: "TikTok Shop link" }), link, linkOut("Open the product ↗", p.link)]));
    body.appendChild(h("div", { class: "f" }, [h("span", { text: "Winning video (made a sale)" }), win, linkOut("Watch it ↗", p.winVideo)]));
    body.appendChild(field("Notes", notes));
    if (CAT[p.cat].biweekly && p.status === "active") body.appendChild(h("p", { class: "note", text: "Added " + A.fmt(parse(p.added), true) + ". Rotate by " + A.fmt(rotateBy(p), true) + "." }));
    var danger = h("div", { class: "row danger" });
    if (p.status === "active") danger.appendChild(btn("Move to bench", function () { p.status = "retired"; p.retired = iso(A.today()); p.reason = "Benched by hand"; save(); go("focus"); }, "small ghost"));
    if (p.status === "planned" && active(p.cat).length < CAT[p.cat].n) danger.appendChild(btn("Add to lineup", function () { p.status = "active"; p.added = iso(A.today()); save(); draw(); }, "small"));
    if (p.status === "retired") danger.appendChild(btn("Bring back to Up next", function () { p.status = "planned"; delete p.retired; save(); draw(); }, "small"));
    danger.appendChild(btn(ui.confirmDel === p.id ? "Tap again to delete everything for this product" : "Delete product", function () {
      if (ui.confirmDel !== p.id) { ui.confirmDel = p.id; draw(); return; }
      A.state.products = S().filter(function (x) { return x.id !== p.id; }); ui.confirmDel = null; save(); go("focus");
    }, "small ghost warn"));
    body.appendChild(danger);
  }
  function scriptsTab(body, p) {
    p.scripts = p.scripts || [];
    var ti = h("input", { type: "text", id: "sc-title", placeholder: "Name it (e.g. Gift for mom, 30 s)", maxlength: "120" });
    var tx = h("textarea", { id: "sc-text", placeholder: "Paste or type the script", rows: "6" });
    var f = h("form", { class: "pform" }, [h("div", { class: "ftitle", text: "Save a script" }), field("Name", ti), field("Script", tx), h("button", { type: "submit", class: "primary small", text: "Save script" })]);
    f.addEventListener("submit", function (e) { e.preventDefault(); if (!tx.value.trim()) { tx.focus(); return; } p.scripts.unshift({ id: uid(), title: ti.value.trim() || "Script " + (p.scripts.length + 1), text: tx.value.trim(), date: iso(A.today()) }); save(); draw(); });
    body.appendChild(f);
    if (!p.scripts.length) body.appendChild(h("p", { class: "note", text: "No scripts yet. Save the ones you film so you can reuse what works." }));
    p.scripts.forEach(function (sc) {
      var c = h("button", { type: "button", class: "small", text: "Copy" }); c.addEventListener("click", function () { copy(sc.text, c); });
      body.appendChild(h("details", { class: "item" }, [
        h("summary", null, [h("b", { text: sc.title }), h("span", { class: "note", text: " · " + (parse(sc.date) ? A.fmt(parse(sc.date)) : "") })]),
        h("pre", { class: "script", text: sc.text }),
        h("div", { class: "row" }, [c, btn(ui.confirmDel === sc.id ? "Tap again to delete" : "Delete", function () { if (ui.confirmDel !== sc.id) { ui.confirmDel = sc.id; draw(); return; } p.scripts = p.scripts.filter(function (x) { return x.id !== sc.id; }); ui.confirmDel = null; save(); draw(); }, "small ghost warn")])
      ]));
    });
  }
  function aiPrompt(p) {
    var m = momentOf(p);
    return "I sell \"" + p.name + "\" on TikTok Shop" + (m ? ", for " + m.name + " (" + A.fmt(m.date, true) + ")" : "") + ". " + (p.notes ? "About it: " + p.notes.slice(0, 300) + ". " : "") +
      "Give me 10 short hooks that stop the scroll, 5 different angles to sell it, and 5 video ideas I can film with my phone. Use plain everyday words, keep each one under 15 words, and put each one on its own line with no numbers.";
  }
  function ideasTab(body, p) {
    p.ideas = p.ideas || [];
    var type = h("select", { id: "id-type" }, IDEA_TYPES.map(function (t) { return h("option", { value: t, text: t }); }));
    var tx = h("textarea", { id: "id-text", placeholder: "One idea per line. Paste a list and each line is saved on its own.", rows: "4" });
    var f = h("form", { class: "pform" }, [h("div", { class: "ftitle", text: "Add ideas" }), field("Type", type), field("Ideas", tx), h("button", { type: "submit", class: "primary small", text: "Save ideas" })]);
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var lines = tx.value.split(/\n+/).map(function (l) { return l.replace(/^\s*([-*•]|\d+[.)])\s*/, "").trim(); }).filter(Boolean);
      if (!lines.length) { tx.focus(); return; }
      lines.reverse().forEach(function (l) { p.ideas.unshift({ id: uid(), type: type.value, text: l, used: false, date: iso(A.today()) }); });
      save(); draw();
    });
    var pr = aiPrompt(p), cp = h("button", { type: "button", class: "small", text: "Copy the prompt" });
    cp.addEventListener("click", function () { copy(pr, cp); });
    body.appendChild(h("div", { class: "aibox" }, [
      h("div", { class: "ftitle", text: "Get new ideas with any AI app" }),
      h("p", { class: "note", text: "Copy this, paste it into ChatGPT, Claude or Gemini, then paste the answers below. Each line is saved as its own idea." }),
      h("pre", { class: "script", text: pr }), cp
    ]));
    body.appendChild(f);
    var chips = ["All"].concat(IDEA_TYPES, ["Used"]);
    body.appendChild(h("div", { class: "filters" }, chips.map(function (c) { return h("button", { type: "button", "aria-pressed": String(ui.ideaFilter === c), onclick: function () { ui.ideaFilter = c; draw(); }, text: c }); })));
    var list = p.ideas.filter(function (i) { return ui.ideaFilter === "All" ? true : ui.ideaFilter === "Used" ? i.used : i.type === ui.ideaFilter; });
    if (!list.length) body.appendChild(h("p", { class: "note", text: p.ideas.length ? "Nothing in this filter." : "No ideas yet. Write hooks, angles and video ideas here as they come to you." }));
    list.forEach(function (i) {
      var c = h("button", { type: "button", class: "small", text: "Copy" }); c.addEventListener("click", function () { copy(i.text, c); });
      var cb = h("input", { type: "checkbox", id: "used-" + i.id, checked: i.used }); cb.addEventListener("change", function () { i.used = cb.checked; save(); draw(); });
      body.appendChild(h("div", { class: "idea" + (i.used ? " used" : "") }, [
        h("span", { class: "chip later", text: i.type }), h("p", { text: i.text }),
        h("div", { class: "row" }, [h("label", { class: "ck" }, [cb, "Used"]), c, btn(ui.confirmDel === i.id ? "Tap again" : "Delete", function () { if (ui.confirmDel !== i.id) { ui.confirmDel = i.id; draw(); return; } p.ideas = p.ideas.filter(function (x) { return x.id !== i.id; }); ui.confirmDel = null; save(); draw(); }, "small ghost warn")])
      ]));
    });
  }
  function resultsTab(body, p) {
    p.perf = p.perf || [];
    var d = h("input", { type: "date", id: "rs-date", value: iso(A.today()) });
    var v = h("input", { type: "url", id: "rs-video", placeholder: "Video link", inputmode: "url" });
    var views = h("input", { type: "number", id: "rs-views", min: "0", placeholder: "0", inputmode: "numeric" });
    var sales = h("input", { type: "number", id: "rs-sales", min: "0", placeholder: "0", inputmode: "numeric" });
    var gmv = h("input", { type: "number", id: "rs-gmv", min: "0", step: "0.01", placeholder: "0.00", inputmode: "decimal" });
    var earn = h("input", { type: "number", id: "rs-earn", min: "0", step: "0.01", placeholder: "0.00", inputmode: "decimal" });
    var note = h("input", { type: "text", id: "rs-note", placeholder: "Hook used, what worked…", maxlength: "200" });
    var f = h("form", { class: "pform" }, [h("div", { class: "ftitle", text: "Log a video's results" }),
      h("div", { class: "grid2" }, [field("Date posted", d), field("Video link", v), field("Views", views), field("Sales", sales), field("GMV ($)", gmv), field("Earned ($)", earn), field("Note", note)]),
      h("button", { type: "submit", class: "primary small", text: "Save results" })]);
    f.addEventListener("submit", function (e) { e.preventDefault(); p.perf.unshift({ id: uid(), date: d.value || iso(A.today()), video: v.value.trim(), views: +views.value || 0, sales: +sales.value || 0, gmv: +gmv.value || 0, earn: +earn.value || 0, note: note.value.trim() }); save(); draw(); });
    body.appendChild(f);
    var s = stats(p);
    body.appendChild(h("p", { class: "note", text: "Last 14 days: " + num(s.sales14) + " sales. Last 30 days: " + num(s.sales30) + " sales. Update a video's numbers by logging it again with the new totals and deleting the old line." }));
    if (!p.perf.length) { body.appendChild(h("p", { class: "note", text: "No results yet. Log each video you post so you can see what sells." })); return; }
    var best = p.perf.slice().sort(function (a, b) { return (b.sales - a.sales) || (b.views - a.views); })[0];
    var wrap = h("div", { class: "tablewrap" }), tb = h("table", { class: "perf" }, [h("thead", null, [h("tr", null, ["Date", "Video", "Views", "Sales", "GMV", "Earned", ""].map(function (x) { return h("th", { text: x }); }))])]);
    var tbody = h("tbody");
    p.perf.slice().sort(function (a, b) { return String(b.date).localeCompare(String(a.date)); }).forEach(function (r) {
      var acts = h("td", { class: "acts" }, [
        r.video && r.video !== p.winVideo && r.sales > 0 ? btn("Set as winner", function () { p.winVideo = r.video; save(); A.say("Saved as the winning video."); draw(); }, "small") : (r.video && r.video === p.winVideo ? h("span", { class: "chip past", text: "Winner" }) : null),
        btn(ui.confirmDel === r.id ? "Tap again" : "Delete", function () { if (ui.confirmDel !== r.id) { ui.confirmDel = r.id; draw(); return; } p.perf = p.perf.filter(function (x) { return x.id !== r.id; }); ui.confirmDel = null; save(); draw(); }, "small ghost warn")
      ]);
      tbody.appendChild(h("tr", { class: r === best && r.sales > 0 ? "best" : "" }, [
        h("td", { text: parse(r.date) ? A.fmt(parse(r.date)) : "" }),
        h("td", null, [linkOut(r.note ? r.note.slice(0, 40) : "Watch ↗", r.video) || h("span", { text: r.note || "" })]),
        h("td", { class: "n", text: num(r.views) }), h("td", { class: "n", text: num(r.sales) }), h("td", { class: "n", text: money(r.gmv || 0) }), h("td", { class: "n", text: money(r.earn) }), acts
      ]));
    });
    tb.appendChild(tbody); wrap.appendChild(tb); body.appendChild(wrap);
  }

  // ---- routing ----
  var views = { countdown: document.getElementById("viewCountdown"), focus: document.getElementById("viewFocus") };
  function go(name) { if (location.hash !== "#" + name) location.hash = name; else draw(); window.scrollTo(0, 0); }
  function route() { var hsh = (location.hash || "").slice(1); if (hsh === "focus" || hsh.slice(0, 2) === "p-") return hsh; return "countdown"; }
  function draw() {
    var r = route(), isFocus = r !== "countdown";
    views.countdown.hidden = isFocus; views.focus.hidden = !isFocus;
    document.querySelectorAll("#nav button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.v === (isFocus ? "focus" : "countdown"))); });
    if (!isFocus) return;
    var y = window.scrollY, root = views.focus; root.textContent = "";
    if (r.slice(0, 2) === "p-") { var p = byId(r.slice(2)); if (p) drawProduct(root, p); else { root.appendChild(h("p", { class: "note", text: "That product isn't saved on this device." })); root.appendChild(btn("Back to lineup", function () { go("focus"); })); } }
    else drawDashboard(root);
    window.scrollTo(0, y);
  }
  var lastRoute = route();
  window.addEventListener("hashchange", function () { var r = route(); if (r !== lastRoute) { ui.tab = "overview"; ui.addFor = null; ui.replaceId = null; ui.confirmDel = null; lastRoute = r; window.scrollTo(0, 0); } draw(); });
  document.getElementById("nav").addEventListener("click", function (e) { var b = e.target.closest("button"); if (b) go(b.dataset.v); });
  A.onRender = function () { if (route() !== "countdown") draw(); };
  draw();
})();
