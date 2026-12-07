// Runs assets/azure-rbac.js on the same fixture in node and prints the result as JSON (compare with rbac_eval.py --json).
const path = require("path");
const R = require(path.join(__dirname, "..", "assets", "azure-rbac.js"));
const D = { fixture: require(path.join(__dirname, "rbac-fixture.json")), roles: require(path.join(__dirname, "roles-2026-12-07.json")) };
console.log(JSON.stringify(R.make(D).run(), null, 1));
