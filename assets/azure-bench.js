/* learn-azure-with-phoebe - the RBAC and capacity bench (builder session 8)
   Needs: azure-rbac.js (AzureRbac), azure-rbac-data.js (AZURE_RBAC_DATA),
          azure-fabric-cu.js (AzureFabricCu), azure-fabric-data.js (AZURE_FABRIC_DATA).
   Every verdict and every capacity number is computed in this page by the same engines the Python
   references (materials/rbac_eval.py, materials/cu_ref.py) were checked against. Page API:
   AZURE_BENCH.setCase(n) (1-based case number, c01 = 1), AZURE_BENCH.setRung(id)
   (normal | monthend | shrink | split), AZURE_BENCH.state for read-back. */
(function () {
  "use strict";
  var AR = window.AzureRbac, RD = window.AZURE_RBAC_DATA, CU = window.AzureFabricCu, FD = window.AZURE_FABRIC_DATA;
  var API = window.AZURE_BENCH = { state: {} };
  var RAIL = "Evaluation follows Microsoft's documented Azure RBAC rules for these roles; real tenants also have Entra roles, " +
             "Azure Policy, PIM and ABAC conditions. Capacity numbers follow the documented Fabric smoothing and throttling rules " +
             "on a constructed workload.";

  function $(id) { return document.getElementById(id); }
  function el(tag, attrs, html) {
    var e = document.createElement(tag);
    for (var k in (attrs || {})) e.setAttribute(k, attrs[k]);
    if (html !== undefined) e.innerHTML = html;
    return e;
  }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function usd(cents) { return (cents / 100).toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
  function num(n) { return Number(n).toLocaleString("en-US"); }

  /* ---------------- RBAC panel ---------------- */
  var rRoot = $("azure-rbac-bench");
  if (rRoot && AR && RD) {
    var E = AR.make(RD), F = RD.fixture, AL = F.antilever;
    var st = { anti: false, mode: "correct" };
    API.state.rbac = st;
    var WORD = { "allow": "Allowed", "deny": "Denied by a deny assignment", "not-granted": "Not granted (no role assignment grants it)" };
    var SHORT = { "allow": "Allowed", "deny": "Denied", "not-granted": "Not granted" };
    var MODES = { "notactions-deny": "Break: treat NotActions as a deny", "no-inherit": "Break: ignore inheritance", "ignore-deny": "Break: ignore deny assignments" };
    var ops = [];
    F.universe.concat(F.cases).forEach(function (u) {
      var k = u.op + "|" + u.plane;
      if (ops.indexOf(k) < 0) ops.push(k);
    });
    ops.sort();
    function shortOp(op) { return op.replace(/^Microsoft\./, "").replace("storageAccounts/blobServices/containers", "containers"); }

    rRoot.innerHTML =
      '<div class="az-panel">' +
      '<div class="az-scope"><b>Scope, stated:</b> the constructed Brackenmoor Clinics tenant (Tenant root group, three management groups, ' +
      'three subscriptions, four resource groups, a lake with three containers, Azure SQL, Key Vault, Azure OpenAI), ' + F.assignments.length +
      ' role assignments, one of them with an ABAC condition, and ' + F.deny.length + ' deny assignments of the kind deployment stacks create. ' +
      'Role definitions are Microsoft\'s, copied verbatim for ' + Object.keys(RD.roles.roles).length + ' built-in roles (retrieved ' +
      esc(RD.roles._retrieved || "2026-12-07") + '). Entra roles, Azure Policy, PIM and any condition beyond the one blob case are not modelled.</div>' +
      '<h4 class="az-h">1 · Ask as someone at Brackenmoor</h4>' +
      '<div class="az-row"><label class="az-wide">Case <select id="az-case"></select></label></div>' +
      '<div class="az-row"><label>Who <select id="az-who"></select></label>' +
      '<label>On <select id="az-on"></select></label></div>' +
      '<div class="az-row"><label class="az-wide">Operation <select id="az-op"></select></label></div>' +
      '<div class="az-row"><label>Blob path <input id="az-path" size="30" placeholder="letters/2026/11/clinic-04.txt"></label></div>' +
      '<div class="az-verdict" id="az-verdict"></div><ul class="az-trace" id="az-trace"></ul>' +
      '<div class="az-row"><button class="btn az-anti" id="az-anti" type="button">Anti-lever: grant Owner on bm-data-prod to lena</button>' +
      '<span class="az-count" id="az-count"></span></div>' +
      '<details class="az-pol"><summary>The assignments and deny assignments the resolver reads (constructed)</summary><pre id="az-pol"></pre></details>' +
      '<h4 class="az-h">2 · The test table: ' + F.cases.length + ' cases built from Microsoft\'s documented rules</h4>' +
      '<div class="az-row">' +
      '<button class="btn az-break" type="button" data-mode="notactions-deny">' + MODES["notactions-deny"] + '</button>' +
      '<button class="btn az-break" type="button" data-mode="no-inherit">' + MODES["no-inherit"] + '</button>' +
      '<button class="btn az-break" type="button" data-mode="ignore-deny">' + MODES["ignore-deny"] + '</button>' +
      '<span class="az-score" id="az-score"></span></div>' +
      '<div class="az-tablewrap"><table class="clean az-cases" id="az-cases"></table></div>' +
      '<p class="az-note">' + RAIL + '</p>' +
      '</div>';

    var sCase = $("az-case"), sWho = $("az-who"), sOn = $("az-on"), sOp = $("az-op"), iPath = $("az-path");
    F.cases.forEach(function (c) {
      sCase.appendChild(el("option", { value: c.id }, esc(c.id + " · " + c.principal + " · " + shortOp(c.op) + " · " + E.nodes[c.scope].label)));
    });
    F.principals.forEach(function (p) { sWho.appendChild(el("option", { value: p }, esc(p))); });
    F.nodes.forEach(function (n) { sOn.appendChild(el("option", { value: n.id }, esc(n.label))); });
    ops.forEach(function (k) {
      var p = k.split("|");
      sOp.appendChild(el("option", { value: k }, esc(shortOp(p[0]) + " (" + (p[1] === "data" ? "data plane" : "control plane") + ")")));
    });
    $("az-pol").textContent = JSON.stringify({ groups: F.groups, assignments: F.assignments, deny: F.deny }, null, 1);

    function extra() { return st.anti ? E.antiExtra() : null; }
    function request() {
      var p = sOp.value.split("|");
      return { principal: sWho.value, op: p[0], plane: p[1], scope: sOn.value, path: iPath.value.trim() || null };
    }
    function chainText(id) {
      var out = [];
      while (id) { out.push(E.nodes[id].label); id = E.nodes[id].parent; }
      return out.reverse().join(" > ");
    }
    function explain(r, q) {
      var who = Object.keys(E.whoOf(q.principal));
      var out = ["Token: " + q.principal + (who.length > 1 ? " with groups " + who.filter(function (g) { return g !== q.principal; }).join(", ") : ", no groups") + "."];
      if (st.mode !== "correct") out.push("BROKEN ENGINE: " + MODES[st.mode].replace("Break: ", "") + ".");
      if (r.verdict === "deny" && r.step === "deny") {
        out.push("Deny assignments: " + r.rule + " at " + r.where + " applies. Access is blocked; role assignments are not read.");
      } else {
        out.push("Deny assignments: none applies" + (st.mode === "ignore-deny" ? " (BROKEN: not checked)" : "") + ".");
        if (r.step === "broken") out.push("A NotActions entry matched: " + (r.rule || "") + ". The correct engine would only subtract it.");
        else if (r.verdict === "allow") out.push("Role assignments, unioned along " + (st.mode === "no-inherit" ? "the resource only" : chainText(q.scope)) + ": " +
          r.role + " at " + r.where + " (assigned to " + r.via + ") has " + (q.plane === "data" ? "DataActions minus NotDataActions" : "Actions minus NotActions") + " covering the operation.");
        else out.push("Role assignments: none on " + (st.mode === "no-inherit" ? "the resource itself" : "the resource or any ancestor") + " has " +
          (q.plane === "data" ? "a DataAction" : "an Action") + " covering it, so it is not granted.");
      }
      r.trace.forEach(function (t) { out.push("note: " + t); });
      return out;
    }
    function renderRequest() {
      var q = request(), r;
      try { r = E.evaluate(q, extra(), st.mode); }
      catch (err) { r = { verdict: "error", trace: [String(err.message)] }; }
      var v = $("az-verdict");
      v.className = "az-verdict is-" + r.verdict;
      v.innerHTML = r.verdict === "error" ? "<b>Refused</b> <span>" + esc(r.trace[0]) + "</span>" :
        "<b>" + WORD[r.verdict] + "</b> <span>" + esc(q.principal + " · " + shortOp(q.op) + " · " + E.nodes[q.scope].label) + "</span>";
      $("az-trace").innerHTML = r.verdict === "error" ? "" : explain(r, q).map(function (t) { return "<li>" + esc(t) + "</li>"; }).join("");
      API.state.verdict = r.verdict;
      renderCount();
    }
    function byId(id) { return F.cases.filter(function (c) { return c.id === id; })[0]; }
    function renderCount() {
      var ex = E.antiExtra(), h0 = E.held(AL.principal), h1 = E.held(AL.principal, ex), n = F.universe.length;
      var t = byId(AL.case), h = byId(AL.holds);
      var v0 = E.evaluate(t).verdict, v1 = E.evaluate(t, ex).verdict, s1 = E.evaluate(h, ex).verdict, d1 = E.evaluate(AL.deny_probe, ex).verdict;
      $("az-count").innerHTML = st.anti
        ? AL.principal + " holds <b>" + h0 + " → " + h1 + "</b> of " + n + " modelled operations · " + AL.case + " (read bmlakeprod): <b>" +
          SHORT[v0] + " → " + SHORT[v1] + "</b> · " + AL.holds + " (read blobs in raw): still <b>" + SHORT[s1] + "</b> · delete bmlakeprod: still <b>" + SHORT[d1] + "</b>"
        : AL.principal + " holds <b>" + h0 + "</b> of " + n + " modelled operations";
      API.state.held = st.anti ? h1 : h0;
      API.state.anti = { before: v0, after: v1, held_before: h0, held_after: h1, still_not: s1, deny_probe_after: d1 };
    }
    function renderCases() {
      var res = E.score(st.mode), tb = $("az-cases");
      var rows = "<tr><th>Case</th><th>Expected (from the docs)</th><th>Resolver</th><th></th></tr>";
      F.cases.forEach(function (c) {
        var got = E.evaluate(c, null, st.mode).verdict, ok = got === c.expect;
        rows += '<tr class="' + (ok ? "" : "az-fail") + '"><td><b>' + c.id + "</b> " + esc(c.principal + " · " + shortOp(c.op) + " · " + E.nodes[c.scope].label + (c.path ? " · " + c.path : "")) +
          '<span class="az-doc">' + esc(c.doc) + "</span></td><td>" + SHORT[c.expect] + "</td><td>" + SHORT[got] + "</td><td>" + (ok ? "pass" : "<b>FAIL</b>") + "</td></tr>";
      });
      tb.innerHTML = rows;
      var sc = $("az-score");
      sc.className = "az-score " + (res.fails.length ? "is-bad" : "is-good");
      sc.innerHTML = "<b>" + res.ok + " of " + F.cases.length + "</b> pass" + (res.fails.length ? " · <b>" + res.fails.length + " fail</b> (" + res.fails.join(", ") + "): the tests caught the broken logic" : "");
      API.state.score = res.ok;
      API.state.fails = res.fails.slice();
    }
    function loadCase(c) {
      sCase.value = c.id; sWho.value = c.principal; sOn.value = c.scope; sOp.value = c.op + "|" + c.plane; iPath.value = c.path || "";
      renderRequest();
    }
    function setCase(n) {
      var id = "c" + (n < 10 ? "0" : "") + n, c = byId(id);
      if (c) loadCase(c);
      return API.state.verdict;
    }
    API.setCase = setCase;
    API.setMode = function (m) {
      st.mode = MODES[m] ? m : "correct";
      Array.prototype.forEach.call(rRoot.querySelectorAll(".az-break"), function (b) { b.classList.toggle("is-on", b.getAttribute("data-mode") === st.mode); });
      renderCases(); renderRequest();
      return API.state.score;
    };
    API.setAnti = function (on) {
      st.anti = !!on;
      $("az-anti").classList.toggle("is-on", st.anti);
      renderRequest();
      return API.state.anti;
    };
    sCase.addEventListener("change", function () { loadCase(byId(sCase.value)); });
    [sWho, sOn, sOp].forEach(function (s) { s.addEventListener("change", renderRequest); });
    iPath.addEventListener("input", renderRequest);
    $("az-anti").addEventListener("click", function () { API.setAnti(!st.anti); });
    Array.prototype.forEach.call(rRoot.querySelectorAll(".az-break"), function (b) {
      b.addEventListener("click", function () { var m = b.getAttribute("data-mode"); API.setMode(st.mode === m ? "correct" : m); });
    });
    renderCases();
    loadCase(byId(AL.case));
  }

  /* ---------------- capacity panel ---------------- */
  var cRoot = $("azure-cu-bench");
  if (cRoot && CU && FD) {
    var cs = { rung: "normal", smooth: true };
    API.state.cu = cs;
    var LAD = { smooth: CU.ladder(FD, true, true), raw: null };
    var STAGE = CU.STAGES;
    var SFILL = ["#71AFE5", "#FFB900", "#FCA5A5", "#991B1B"];
    cRoot.innerHTML =
      '<div class="az-panel">' +
      '<div class="az-stamp"><b>Price:</b> Fabric capacity pay-as-you-go ' + FD.price.usd_per_cu_hour.toFixed(2) + ' USD per CU hour, ' + esc(FD.price.region) +
      ', Azure Retail Prices API, retrieved ' + esc(FD.price.retrieved) + '. Re-verify before delivery. A month is ' + FD.hours_per_month +
      ' hours (a convention); the close-day F32 runs 24 hours and is paused the rest of the month.</div>' +
      '<div class="az-scope"><b>Workload, constructed:</b> three Brackenmoor workspaces (' + FD.workspaces.join(", ") + '), ' + FD.background.length +
      ' overnight and daytime background jobs a day, ' + num(FD.interactive.length) + ' interactive report queries a day, seeded; ' + FD.days +
      ' days simulated, day ' + FD.report_day + ' reported, the month-end close on day ' + FD.report_day + '. Interactive work is smoothed over the ' +
      '<span class="az-tag m">modelled</span> 5-minute minimum; the stretch up to 64 minutes for large operations is not modelled.</div>' +
      '<h4 class="az-h">3 · The capacity ladder: click a rung</h4>' +
      '<div class="az-tablewrap"><table class="clean az-costs" id="az-ladder"></table></div>' +
      '<div class="az-verdict" id="az-cu-verdict"></div>' +
      '<div id="az-strip"></div>' +
      '<p class="az-dim" id="az-legend"></p>' +
      '<div class="az-row"><button class="btn az-anti" id="az-smooth" type="button">Anti-lever: turn off smoothing</button>' +
      '<span class="az-count" id="az-smooth-note"></span></div>' +
      '<p class="az-note">' + RAIL + '</p>' +
      '</div>';

    function ladder() {
      if (cs.smooth) return LAD.smooth;
      if (!LAD.raw) LAD.raw = CU.ladder(FD, false, true);
      return LAD.raw;
    }
    function mins(m) { return m.map(function (x) { return String(x); }).join(" / "); }
    function renderLadder() {
      var L = ladder(), rows = "<tr><th>Rung</th><th>Max stage</th><th>Minutes: none / delay / int. reject / bg reject</th><th>Delayed / rejected int. / rejected bg</th><th>Peak timepoint</th><th>USD an hour, a month</th></tr>";
      L.forEach(function (r) {
        var caps = r.caps;
        rows += '<tr data-rung="' + r.id + '" class="' + (r.id === cs.rung ? "az-on" : "") + '"><td><b>' + esc(r.id) + "</b> " + esc(r.label) +
          '<span class="az-doc">' + caps.map(function (c) { return esc(c.name) + " F" + c.sku; }).join(" + ") + "</span></td><td>" + STAGE[r.max_stage] + "</td><td>" +
          caps.map(function (c) { return (caps.length > 1 ? "F" + c.sku + ": " : "") + mins(c.minutes); }).join("<br>") + "</td><td>" +
          caps.map(function (c) { return c.delayed + " / " + c.rejected_interactive + " / " + c.rejected_background; }).join("<br>") + "</td><td>" +
          caps.map(function (c) { return (c.peak_pct10 / 10).toFixed(1) + "%"; }).join("<br>") + "</td><td>" + usd(r.usd_hour_cents) + ", " + usd(r.usd_month_cents) + "</td></tr>";
      });
      $("az-ladder").innerHTML = rows;
      Array.prototype.forEach.call($("az-ladder").querySelectorAll("tr[data-rung]"), function (tr) {
        tr.addEventListener("click", function () { setRung(tr.getAttribute("data-rung")); });
      });
    }
    function strip(c) {
      /* the reported day in 144 ten-minute buckets: bar = average load as a share of capacity (capped at 300%),
         colour = the highest throttling stage in the bucket */
      var s = c.series, C = c.sku * 30, W = 860, H = 172, top = 14, base = 120, bw = W / 144, out = [];
      var y100 = base - (base - top) / 3;
      out.push('<svg viewBox="0 0 ' + (W + 20) + ' ' + H + '" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' +
        esc(c.name + " F" + c.sku + ": load per ten minutes on the reported day, coloured by throttling stage") + '" style="width:100%;height:auto;display:block">');
      out.push('<rect x="10" y="' + top + '" width="' + W + '" height="' + (base - top) + '" fill="#FFFFFF" stroke="#EDEBE9"/>');
      for (var b = 0; b < 144; b++) {
        var sum = 0, mx = 0;
        for (var k = b * 20; k < b * 20 + 20; k++) { sum += s.load[k]; if (s.stage[k] > mx) mx = s.stage[k]; }
        var pct = Math.min(3, sum / 20 / C), h = pct * (base - top) / 3;
        out.push('<rect x="' + (10 + b * bw).toFixed(1) + '" y="' + (base - h).toFixed(1) + '" width="' + (bw - 0.6).toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + SFILL[mx] + '"/>');
      }
      out.push('<line x1="10" x2="' + (W + 10) + '" y1="' + y100.toFixed(1) + '" y2="' + y100.toFixed(1) + '" stroke="#201F1E" stroke-width="1.2" stroke-dasharray="5 4"/>');
      out.push('<text x="14" y="' + (y100 - 4).toFixed(1) + '" style="font:600 11px Inter, sans-serif;fill:#201F1E">100% of F' + c.sku + '</text>');
      ["00:00", "06:00", "12:00", "18:00", "24:00"].forEach(function (t, i) {
        out.push('<text x="' + (10 + i * W / 4) + '" y="' + (base + 18) + '" text-anchor="' + (i === 0 ? "start" : i === 4 ? "end" : "middle") + '" style="font:400 11px Inter, sans-serif;fill:#605E5C">' + t + '</text>');
      });
      out.push('<text x="10" y="' + (H - 6) + '" style="font:400 11px Inter, sans-serif;fill:#605E5C">' + esc(c.name) + ' F' + c.sku + ', reported day, average load per 10 minutes (capped at 300%)</text>');
      out.push("</svg>");
      return out.join("");
    }
    function setRung(id) {
      var L = ladder(), r = L.filter(function (x) { return x.id === id; })[0];
      if (!r) return null;
      cs.rung = id;
      renderLadder();
      var v = $("az-cu-verdict");
      v.className = "az-verdict is-" + (r.max_stage >= 2 ? "deny" : r.max_stage === 1 ? "not-granted" : "allow");
      v.innerHTML = "<b>Max stage: " + STAGE[r.max_stage] + "</b> <span>" + esc(r.label) + " · " +
        r.caps.map(function (c) { return "F" + c.sku + " minutes " + mins(c.minutes); }).join(" · ") + " · " + usd(r.usd_month_cents) + " USD a month</span>";
      $("az-strip").innerHTML = r.caps.map(strip).join("");
      $("az-legend").textContent = "Bar colour = highest stage in that 10 minutes: light blue none (overage protection included), amber interactive delay, " +
        "pink interactive rejection, dark red background rejection. Dashed line = the capacity.";
      cs.max_stage = r.max_stage;
      cs.minutes = r.caps.map(function (c) { return c.minutes.slice(); });
      cs.row = { cu: r.cu, usd_hour_cents: r.usd_hour_cents, usd_month_cents: r.usd_month_cents,
                 caps: r.caps.map(function (c) { return { sku: c.sku, delayed: c.delayed, rejected_interactive: c.rejected_interactive, rejected_background: c.rejected_background, peak_pct10: c.peak_pct10, protection_tp: c.protection_tp }; }) };
      return cs.row;
    }
    API.setRung = setRung;
    API.setSmoothing = function (on) {
      cs.smooth = !!on;
      var b = $("az-smooth");
      b.classList.toggle("is-on", !cs.smooth);
      b.textContent = cs.smooth ? "Anti-lever: turn off smoothing" : "Anti-lever on: smoothing is off (click to restore)";
      var n = LAD.smooth[0].caps[0], u = (LAD.raw || (LAD.raw = CU.ladder(FD, false, true)))[0].caps[0];
      $("az-smooth-note").innerHTML = cs.smooth ? "Smoothing on: the documented rules." :
        "Normal day, peak timepoint <b>" + (n.peak_pct10 / 10).toFixed(1) + "% → " + (u.peak_pct10 / 10).toFixed(1) + "%</b>, max stage <b>" + STAGE[n.max_stage] + " → " + STAGE[u.max_stage] +
        "</b>. Misleading: Fabric spreads background work over 24 hours and interactive work over at least 5 minutes, so billing each operation in its own 30-second timepoint invents throttling the real capacity never applies.";
      setRung(cs.rung);
      return cs.row;
    };
    $("az-smooth").addEventListener("click", function () { API.setSmoothing(!cs.smooth); });
    API.ladder = function (smooth) { return smooth === false ? (LAD.raw || (LAD.raw = CU.ladder(FD, false, true))) : LAD.smooth; };
    API.setSmoothing(true);
  }
})();
