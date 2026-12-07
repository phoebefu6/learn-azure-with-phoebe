// Runs assets/azure-fabric-cu.js on materials/fabric-workload.json in node and prints both ladders as JSON.
const path = require("path");
const F = require(path.join(__dirname, "..", "assets", "azure-fabric-cu.js"));
const D = require(path.join(__dirname, "fabric-workload.json"));
const strip = (L) => L.map((r) => ({ ...r, caps: r.caps.map(({ series, ...c }) => c) }));
console.log(JSON.stringify({ smoothed: strip(F.ladder(D)), unsmoothed: strip(F.ladder(D, false)) }, null, 1));
