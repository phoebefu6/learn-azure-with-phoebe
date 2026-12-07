/* learn-azure-with-phoebe - Azure RBAC resolver (AzureRbac), for the constructed Brackenmoor tenant.
   Follows "How Azure RBAC determines if a user has access to a resource" (Azure RBAC overview,
   Microsoft Learn, read 2026-12-07): the token carries transitive group memberships; Azure Resource
   Manager retrieves the role assignments AND deny assignments that apply to the resource; "If a deny
   assignment applies, access is blocked"; otherwise the user's roles are unioned and the action must be
   in Actions - NotActions (control plane) or DataActions - NotDataActions (data plane); then any
   role assignment conditions are evaluated. Deny assignments use the documented properties
   (Principals with All Principals, ExcludePrincipals, DoNotApplyToChildScopes).
   Role lists: materials/roles-2026-12-07.json (built-in roles reference, verbatim).
   ABAC subset: !(ActionMatches{...}), OR, AND, parentheses, @Resource[...containers:name] and
   @Resource[...containers/blobs:path] with StringEquals, StringStartsWith, StringLike. Anything
   else throws rather than guessing. Python twin: materials/rbac_eval.py (identical verdicts). */
(function (root) {
  "use strict";

  function globRe(p) {
    var s = "";
    for (var i = 0; i < p.length; i++) {
      var c = p.charAt(i);
      s += c === "*" ? ".*" : c.replace(/[.+?^${}()|[\]\\\/]/g, "\\$&");
    }
    return new RegExp("^" + s + "$", "i");
  }
  var RE = {};
  function matches(op, pats) {
    for (var i = 0; i < (pats || []).length; i++) {
      var p = pats[i];
      if (!RE[p]) RE[p] = globRe(p);
      if (RE[p].test(op)) return true;
    }
    return false;
  }
  function likeRe(v) {
    var s = "";
    for (var i = 0; i < v.length; i++) {
      var c = v.charAt(i);
      s += c === "*" ? ".*" : c === "?" ? "." : c.replace(/[.+^${}()|[\]\\\/]/g, "\\$&");
    }
    return new RegExp("^" + s + "$");
  }

  /* ---- ABAC condition subset ---- */
  var TOK = /^\s*(\|\||&&|\(|\)|!|OR\b|AND\b|NOT\b|ActionMatches\{'[^']*'\}|@Resource\[[^\]]+\]|StringEquals\b|StringStartsWith\b|StringLike\b|'[^']*')/;
  function tokenize(s) {
    var out = [], rest = s.trim();
    while (rest.length) {
      var m = TOK.exec(rest);
      if (!m) throw new Error("unsupported condition near: " + rest.slice(0, 24));
      out.push(m[1]); rest = rest.slice(m[0].length).replace(/^\s+/, "");
    }
    return out;
  }
  var ATTR = {
    "@Resource[Microsoft.Storage/storageAccounts/blobServices/containers:name]": "container",
    "@Resource[Microsoft.Storage/storageAccounts/blobServices/containers/blobs:path]": "path"
  };
  function condition(expr, ctx) {
    var t = tokenize(expr), i = 0;
    function peek() { return i < t.length ? t[i] : null; }
    function take(x) { var v = peek(); if (x !== undefined && v !== x) throw new Error("unsupported condition: expected " + x + " got " + v); i++; return v; }
    function primary() {
      var x = peek();
      if (x === "!" || x === "NOT") { take(); return !primary(); }
      if (x === "(") { take(); var v = orr(); take(")"); return v; }
      if (x && x.indexOf("ActionMatches{") === 0) { take(); return matches(ctx.op, [x.slice(15, -2)]); }
      if (x && ATTR[x]) {
        take();
        var opr = take(), lit = take();
        if (!lit || lit.charAt(0) !== "'") throw new Error("unsupported condition: expected a string value");
        var val = lit.slice(1, -1), have = ctx[ATTR[x]];
        if (have === null || have === undefined) return false;
        if (opr === "StringEquals") return have === val;
        if (opr === "StringStartsWith") return have.indexOf(val) === 0;
        if (opr === "StringLike") return likeRe(val).test(have);
        throw new Error("unsupported operator " + opr);
      }
      throw new Error("unsupported condition token " + x);
    }
    function andd() { var v = primary(); while (peek() === "AND" || peek() === "&&") { take(); var w = primary(); v = v && w; } return v; }
    function orr() { var v = andd(); while (peek() === "OR" || peek() === "||") { take(); var w = andd(); v = v || w; } return v; }
    var v = orr();
    if (peek() !== null) throw new Error("unsupported trailing token " + peek());
    return v;
  }

  function make(D) {
    var F = D.fixture, ROLES = D.roles.roles, NODES = {};
    F.nodes.forEach(function (n) { NODES[n.id] = n; });

    function chainOf(id) { var out = []; while (id) { out.push(NODES[id]); id = NODES[id].parent; } return out; }
    function whoOf(p) {
      var s = {}; s[p] = 1;
      var grew = true;
      while (grew) {
        grew = false;
        Object.keys(F.groups).forEach(function (g) {
          if (s[g]) return;
          for (var j = 0; j < F.groups[g].length; j++) if (s[F.groups[g][j]]) { s[g] = 1; grew = true; return; }
        });
      }
      return s;
    }
    function anyIn(set, list) { for (var i = 0; i < (list || []).length; i++) if (set[list[i]]) return true; return false; }
    function grants(role, op, plane) {
      var r = ROLES[role];
      if (!r) throw new Error("unknown role " + role);
      return plane === "data" ? matches(op, r.dataActions) && !matches(op, r.notDataActions)
                              : matches(op, r.actions) && !matches(op, r.notActions);
    }
    function excludes(role, op, plane) {
      var r = ROLES[role];
      return plane === "data" ? matches(op, r.notDataActions) : matches(op, r.notActions);
    }
    function denyCovers(d, op, plane) {
      return plane === "data" ? matches(op, d.dataActions) && !matches(op, d.notDataActions)
                              : matches(op, d.actions) && !matches(op, d.notActions);
    }
    function ctxOf(q) {
      var n = NODES[q.scope];
      return { op: q.op, container: n.id.indexOf("ct-") === 0 ? n.id.slice(3) : null, path: q.path || null };
    }

    /* mode: correct | notactions-deny | no-inherit | ignore-deny */
    function evaluate(q, extra, mode) {
      mode = mode || "correct";
      var chain = chainOf(q.scope), who = whoOf(q.principal), trace = [];
      if (mode === "no-inherit") chain = chain.slice(0, 1);
      var assigns = F.assignments.concat(extra || []);
      if (mode !== "ignore-deny") {
        for (var i = 0; i < chain.length; i++) {
          for (var j = 0; j < F.deny.length; j++) {
            var d = F.deny[j];
            if (d.scope !== chain[i].id) continue;
            if (i > 0 && d.doNotApplyToChildScopes) { trace.push("deny " + d.name + " at " + chain[i].label + ": DoNotApplyToChildScopes, not inherited here"); continue; }
            if (!(d.principals.indexOf("*") >= 0 || anyIn(who, d.principals))) continue;
            if (anyIn(who, d.exclude)) { trace.push("deny " + d.name + " at " + chain[i].label + ": principal excluded"); continue; }
            if (!denyCovers(d, q.op, q.plane)) continue;
            return { verdict: "deny", step: "deny", where: chain[i].label, rule: d.name, trace: trace };
          }
        }
      }
      var mine = [];
      for (var k = 0; k < chain.length; k++) {
        for (var m = 0; m < assigns.length; m++) {
          var a = assigns[m];
          if (a.scope === chain[k].id && who[a.principal]) mine.push({ a: a, at: chain[k] });
        }
      }
      if (mode === "notactions-deny") {
        for (var x = 0; x < mine.length; x++) {
          if (excludes(mine[x].a.role, q.op, q.plane)) return { verdict: "deny", step: "broken", where: mine[x].at.label, rule: "NotActions of " + mine[x].a.role + " treated as a deny", trace: trace };
        }
      }
      var ctx = ctxOf(q);
      for (var y = 0; y < mine.length; y++) {
        var it = mine[y];
        if (!grants(it.a.role, q.op, q.plane)) continue;
        if (it.a.condition && !condition(it.a.condition, ctx)) { trace.push(it.a.role + " at " + it.at.label + ": condition false"); continue; }
        return { verdict: "allow", step: "allow", where: it.at.label, role: it.a.role, via: it.a.principal, assignment: it.a.id, trace: trace };
      }
      return { verdict: "not-granted", step: "none", trace: trace };
    }

    function antiExtra() {
      var al = F.antilever;
      return [{ id: "anti", principal: al.principal, role: al.role, scope: al.scope, condition: null }];
    }
    function held(principal, extra) {
      var n = 0;
      F.universe.forEach(function (u) {
        if (evaluate({ principal: principal, op: u.op, plane: u.plane, scope: u.scope, path: null }, extra).verdict === "allow") n++;
      });
      return n;
    }
    function score(mode) {
      var ok = 0, fails = [];
      F.cases.forEach(function (c) { if (evaluate(c, null, mode).verdict === c.expect) ok++; else fails.push(c.id); });
      return { ok: ok, fails: fails };
    }
    function byId(id) { return F.cases.filter(function (c) { return c.id === id; })[0]; }
    function run() {
      var al = F.antilever, ex = antiExtra(), t = byId(al.case), h = byId(al.holds);
      var modes = ["correct", "notactions-deny", "no-inherit", "ignore-deny"], scores = {}, fails = {};
      modes.forEach(function (m) { var s = score(m); scores[m] = s.ok; fails[m] = s.fails; });
      return {
        cases: F.cases.map(function (c) { return { id: c.id, expect: c.expect, got: evaluate(c).verdict }; }),
        scores: scores, fails: fails,
        antilever: {
          "case": al.case, before: evaluate(t).verdict, after: evaluate(t, ex).verdict,
          held_before: held(al.principal), held_after: held(al.principal, ex), universe: F.universe.length,
          still_not: evaluate(h, ex).verdict, deny_probe_after: evaluate(al.deny_probe, ex).verdict
        }
      };
    }
    return { evaluate: evaluate, antiExtra: antiExtra, held: held, score: score, run: run, nodes: NODES,
             roles: ROLES, condition: condition, whoOf: whoOf };
  }

  var api = { make: make, matches: matches };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.AzureRbac = api;
})(this);
