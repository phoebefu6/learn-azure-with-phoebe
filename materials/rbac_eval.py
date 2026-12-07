"""Python twin of assets/azure-rbac.js. Same documented evaluation order (deny assignments first,
then the union of role assignments down the scope chain, Actions - NotActions or DataActions -
NotDataActions, then conditions). Verdicts must be identical to the node run (compare-canon.py).
Usage: python3 rbac_eval.py [--json]"""
import json, os, re, sys

H = os.path.dirname(os.path.abspath(__file__))


def glob_re(p):
    return re.compile("^" + "".join(".*" if c == "*" else re.escape(c) for c in p) + "$", re.I)


_RE = {}


def matches(op, pats):
    for p in pats or []:
        if p not in _RE:
            _RE[p] = glob_re(p)
        if _RE[p].match(op):
            return True
    return False


def like_re(v):
    return re.compile("^" + "".join(".*" if c == "*" else "." if c == "?" else re.escape(c) for c in v) + "$")


TOK = re.compile(r"^\s*(\|\||&&|\(|\)|!|OR\b|AND\b|NOT\b|ActionMatches\{'[^']*'\}|@Resource\[[^\]]+\]|StringEquals\b|StringStartsWith\b|StringLike\b|'[^']*')")
ATTR = {
    "@Resource[Microsoft.Storage/storageAccounts/blobServices/containers:name]": "container",
    "@Resource[Microsoft.Storage/storageAccounts/blobServices/containers/blobs:path]": "path",
}


def tokenize(s):
    out, rest = [], s.strip()
    while rest:
        m = TOK.match(rest)
        if not m:
            raise ValueError("unsupported condition near: " + rest[:24])
        out.append(m.group(1))
        rest = rest[m.end():].lstrip()
    return out


def condition(expr, ctx):
    t = tokenize(expr)
    pos = [0]

    def peek():
        return t[pos[0]] if pos[0] < len(t) else None

    def take(x=None):
        v = peek()
        if x is not None and v != x:
            raise ValueError("unsupported condition: expected %s got %s" % (x, v))
        pos[0] += 1
        return v

    def primary():
        x = peek()
        if x in ("!", "NOT"):
            take()
            return not primary()
        if x == "(":
            take()
            v = orr()
            take(")")
            return v
        if x and x.startswith("ActionMatches{"):
            take()
            return matches(ctx["op"], [x[15:-2]])
        if x in ATTR:
            take()
            opr, lit = take(), take()
            if not lit or lit[0] != "'":
                raise ValueError("unsupported condition: expected a string value")
            val, have = lit[1:-1], ctx[ATTR[x]]
            if have is None:
                return False
            if opr == "StringEquals":
                return have == val
            if opr == "StringStartsWith":
                return have.startswith(val)
            if opr == "StringLike":
                return bool(like_re(val).match(have))
            raise ValueError("unsupported operator " + opr)
        raise ValueError("unsupported condition token %s" % x)

    def andd():
        v = primary()
        while peek() in ("AND", "&&"):
            take()
            w = primary()
            v = v and w
        return v

    def orr():
        v = andd()
        while peek() in ("OR", "||"):
            take()
            w = andd()
            v = v or w
        return v

    v = orr()
    if peek() is not None:
        raise ValueError("unsupported trailing token " + str(peek()))
    return v


class Rbac:
    def __init__(self, fixture, roles):
        self.F, self.ROLES = fixture, roles["roles"]
        self.NODES = {n["id"]: n for n in fixture["nodes"]}

    def chain(self, nid):
        out = []
        while nid:
            out.append(self.NODES[nid])
            nid = self.NODES[nid]["parent"]
        return out

    def who(self, p):
        s = {p}
        grew = True
        while grew:
            grew = False
            for g, members in self.F["groups"].items():  # same insertion order as the JS Object.keys
                if g in s:
                    continue
                if any(m in s for m in members):
                    s.add(g)
                    grew = True
        return s

    def grants(self, role, op, plane):
        r = self.ROLES[role]
        if plane == "data":
            return matches(op, r["dataActions"]) and not matches(op, r["notDataActions"])
        return matches(op, r["actions"]) and not matches(op, r["notActions"])

    def excludes(self, role, op, plane):
        r = self.ROLES[role]
        return matches(op, r["notDataActions"] if plane == "data" else r["notActions"])

    @staticmethod
    def deny_covers(d, op, plane):
        if plane == "data":
            return matches(op, d["dataActions"]) and not matches(op, d["notDataActions"])
        return matches(op, d["actions"]) and not matches(op, d["notActions"])

    def evaluate(self, q, extra=None, mode="correct"):
        chain, who, trace = self.chain(q["scope"]), self.who(q["principal"]), []
        if mode == "no-inherit":
            chain = chain[:1]
        assigns = self.F["assignments"] + (extra or [])
        if mode != "ignore-deny":
            for i, node in enumerate(chain):
                for d in self.F["deny"]:
                    if d["scope"] != node["id"]:
                        continue
                    if i > 0 and d["doNotApplyToChildScopes"]:
                        trace.append("deny %s at %s: DoNotApplyToChildScopes, not inherited here" % (d["name"], node["label"]))
                        continue
                    if not ("*" in d["principals"] or any(p in who for p in d["principals"])):
                        continue
                    if any(p in who for p in d["exclude"]):
                        trace.append("deny %s at %s: principal excluded" % (d["name"], node["label"]))
                        continue
                    if not self.deny_covers(d, q["op"], q["plane"]):
                        continue
                    return {"verdict": "deny", "step": "deny", "where": node["label"], "rule": d["name"], "trace": trace}
        mine = [(a, node) for node in chain for a in assigns if a["scope"] == node["id"] and a["principal"] in who]
        if mode == "notactions-deny":
            for a, node in mine:
                if self.excludes(a["role"], q["op"], q["plane"]):
                    return {"verdict": "deny", "step": "broken", "where": node["label"], "trace": trace}
        n = self.NODES[q["scope"]]
        ctx = {"op": q["op"], "container": n["id"][3:] if n["id"].startswith("ct-") else None, "path": q.get("path")}
        for a, node in mine:
            if not self.grants(a["role"], q["op"], q["plane"]):
                continue
            if a.get("condition") and not condition(a["condition"], ctx):
                trace.append("%s at %s: condition false" % (a["role"], node["label"]))
                continue
            return {"verdict": "allow", "step": "allow", "where": node["label"], "role": a["role"], "trace": trace}
        return {"verdict": "not-granted", "step": "none", "trace": trace}

    def anti_extra(self):
        al = self.F["antilever"]
        return [{"id": "anti", "principal": al["principal"], "role": al["role"], "scope": al["scope"], "condition": None}]

    def held(self, principal, extra=None):
        return sum(1 for u in self.F["universe"]
                   if self.evaluate({"principal": principal, "op": u["op"], "plane": u["plane"], "scope": u["scope"], "path": None}, extra)["verdict"] == "allow")

    def score(self, mode):
        fails = [c["id"] for c in self.F["cases"] if self.evaluate(c, None, mode)["verdict"] != c["expect"]]
        return len(self.F["cases"]) - len(fails), fails

    def run(self):
        F, al, ex = self.F, self.F["antilever"], self.anti_extra()
        by = {c["id"]: c for c in F["cases"]}
        scores, fails = {}, {}
        for m in ("correct", "notactions-deny", "no-inherit", "ignore-deny"):
            scores[m], fails[m] = self.score(m)
        return {
            "cases": [{"id": c["id"], "expect": c["expect"], "got": self.evaluate(c)["verdict"]} for c in F["cases"]],
            "scores": scores, "fails": fails,
            "antilever": {
                "case": al["case"], "before": self.evaluate(by[al["case"]])["verdict"], "after": self.evaluate(by[al["case"]], ex)["verdict"],
                "held_before": self.held(al["principal"]), "held_after": self.held(al["principal"], ex), "universe": len(F["universe"]),
                "still_not": self.evaluate(by[al["holds"]], ex)["verdict"], "deny_probe_after": self.evaluate(al["deny_probe"], ex)["verdict"],
            },
        }


def load():
    fx = json.load(open(os.path.join(H, "rbac-fixture.json")))
    roles = json.load(open(os.path.join(H, "roles-2026-12-07.json")))
    return Rbac(fx, roles)


if __name__ == "__main__":
    out = load().run()
    if "--json" in sys.argv:
        print(json.dumps(out, indent=1))
    else:
        bad = [c for c in out["cases"] if c["got"] != c["expect"]]
        print("scores", out["scores"])
        print("fails", out["fails"])
        print("antilever", out["antilever"])
        print("cases off canon:", bad if bad else "none")
