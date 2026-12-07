# Agent brief - shared by every fan-out page of learn-azure-with-phoebe

You are writing static HTML session pages. No servers, no npm. **If your target file already
exists on disk, do not write it; report that and move to your next file.** Write each file, return
its path and one line of coverage. No HTML in your reply.

R = `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-azure-with-phoebe`

## Read first, in this order

1. The template page for YOUR track. Copy its structure, classes, SVG grammar and quiz markup
   EXACTLY, including how many options each question has (4):
   - Leader track (a1-a6, no account): `R/courses/a1-what-azure-is-to-a-data-team.html`
   - Builder track (b1-b8, free account + Fabric trial + laptop): `R/courses/b1-adls-gen2-layout-and-parquet.html`
   - If that Azure page does not exist yet (you are writing a1 or b1), use the STRUCTURE ONLY of the
     donor `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-gcp-with-phoebe/courses/a1-what-gcp-is-to-a-data-team.html`
     or `.../learn-gcp-with-phoebe/courses/b1-cloud-storage-layout-and-parquet.html`. Never copy its
     prose, its numbers, its GCP names or its hex colours.
2. The source map: every verified number, its evidence tier, per-session coverage, the seams. Use
   ONLY its numbers; never invent a statistic; if a fact is missing, teach the uncertainty.
   `R/materials/official-course-map.md`. Deeper quotes with URLs: `R/materials/sources-azure-docs.md`.
3. Builder pages only: your build-along script and its REAL output, which you paste verbatim:
   `R/materials/buildalong/<script>` and `R/materials/buildalong/outputs/<script>.txt`.
   Show the code in 2-4 step boxes (split the script; keep it runnable when concatenated), then the
   output box labelled "(real output)". Never edit an output line; you may omit a log line if you say
   "log lines omitted". Anything that needs Azure or Fabric goes in a prompt-box labelled "shown, needs
   an Azure subscription" or "shown, needs the Fabric trial", its output marked "expected, your numbers
   will differ", and with NO invented output values (describe the shape only).
4. The stylesheet `:root` block for the palette tokens: `R/assets/style.css`.

## Page skeleton (keep every component)

toolbar (crumb EXACTLY `<a href="../index.html">learn-azure-with-phoebe</a> / Leader session N of 6`
or `/ Builder session N of 8`, #toggle-all, #zoom-toggle) · masthead (eyebrow "Learn Azure with Phoebe
· Leader track · Session N of 6" or "... · Builder track · Session N of 8", h1 with one
`<span class="accent">`, .sub, .chip-row with the level chip 🟢 Foundations (sessions 1-2) / 🟡 Core
(3-4) / 🟠 Applied (5-7) / 🔴 Capstone (leader 6, builder 8), two audience chips as in the template,
time chip "45 min", .agenda a1-a4) · main.wrap · section#intro (Part 0: kicker, .lede, .legend pills,
.callout.win "★ What you walk out with tonight.") · 3 Parts, each `section.section#part-N` with
section-kicker (klabel "Part N · covers ...", h2, `.tag.concept "N min live"`), a `.lede`, ONE
figure, `details.card` accordions (summary: `.mode.live` or `.mode.self`, title, `.mini`, `.caret ▶`),
at least one `.callout.example` with `span.ex-pill` "Real world" on the page · section#demo-1
Build-along (kicker `.tag.demo "★ 22 min · everyone builds"`, .lede, ONE figure, `.steps > .step`,
each with a `.prompt-box.good` carrying a `span.label`; leader pages: a paper exercise on Brackenmoor
with worked example boxes; builder pages: a setup box pointing back to builder session 1's
environment (`python -m venv`, `pip install` with the pinned versions in your outline), the split
script, the real output, and the Azure-side steps as "shown" boxes) · section#exercise Homework
(ol, 4 items) · section#quiz (3 x `.quiz-q data-answer="0-based"`, `p.qtext`, 4 x `button.qopt`
"A · ...", `p.qwhy`; one `p.quiz-score` after the last; vary the correct letter) · section#official,
h2 EXACTLY "What this session teaches, and where it came from", `.covered > .covered-row` (pill solid
✓ / light ◐ + name + note), then the `.mono` line EXACTLY "Every fact on this page, and its
verification tier, is recorded in the course's source map." · section.cheat#cheatsheet (h3 "Leader
session N cheat sheet <span>· pin this</span>" or "Builder session N cheat sheet ...", .grid-2 of
six .cheat-item) · `.callout.next` with `.nx-pill` "Next session" · footer.pagefoot ·
`<script src="../assets/app.js?v=3"></script>`.

Head: the template's social meta block with this page's own title/description/url
(`https://phoebefu6.github.io/learn-azure-with-phoebe/courses/<file>`, og:image
`https://phoebefu6.github.io/learn-azure-with-phoebe/assets/og-cover.png`);
`<title>Leader session N · Title - learn azure with phoebe</title>` (or Builder);
`<link rel="stylesheet" href="../assets/style.css?v=6">`. Nothing else external.

First `details.card` in the FIRST Part is `open`; no other. Sentence case headings. Warm
practitioner voice, concrete, never dry. Inside prompt-boxes escape `&` `<` `>`. 450 to 650 lines
is guidance about depth, never a target: never collapse whitespace, dissolve a list into a
paragraph, or drop a component to fit.

## Hard rules (a violation is rework)

- NEVER an em dash or en dash, anywhere (prose, code, aria-labels, comments). Hyphen only. Microsoft's
  own quotes that contain one get a hyphen.
- No meta text: never "this course", "in this course", "the course teaches", "banned here". Say
  "these pages" or name the session. The two exact estate phrases above are the only self-references.
- Attribution "by Phoebe Fu". Never "built with" a tool.
- Every number comes from the map (sections 0-6) or is labelled constructed or modelled. Never
  invent outputs as if run.
- Prices: only the map's Fabric price (0.18 USD per CU hour, East US pay-as-you-go, Azure Retail
  Prices API, retrieved 7 December 2026), always with "re-verify before delivery". No other prices.
- Things the map marks `R` must NOT be stated as Microsoft's words. Teach them as reported or derived.
  Example: say "typically three" availability zones, never "at least three"; never quote storage copy
  counts; the Entra ID rename date is reported.
- Renames, first use on a page: "Microsoft Foundry (formerly Azure AI Foundry)", "Microsoft Entra ID
  (formerly Azure Active Directory)", "Foundry Tools (formerly Azure AI Services)". Never "Azure AI
  Foundry" alone. AI-900 is retired (30 June 2026); its successor is AI-901.
- Contested or missing evidence: teach the disagreement; never resolve what the sources have not
  (Fabric vs Synapse vs Azure Databricks: map a5).
- Citations in the map appendix form: "Page title, Microsoft Learn, read 7 December 2026".
- NEVER "draw" or "draws". NEVER the bullet "✗" in prose lists (only the existing
  `prompt-box bad` label pattern from the template is allowed).
- Default to the English word. No Chinese terms.
- Patient data: Brackenmoor holds sensitive patient data. One honest line where it matters; no
  medical or clinical claims, no compliance promises (never "HIPAA compliant" or similar).
- Seams: link, never teach (map section 1 has the URLs). RBAC/ABAC concepts in general belong to
  learn-data-access-control; warehouse modelling to learn-data-warehouse; lakehouse and Delta in depth
  and Azure Databricks to learn-databricks; pipeline design to learn-data-engineering /
  learn-data-pipelines / learn-data-orchestration; streaming to learn-streaming-data; infrastructure as
  code to learn-terraform (Bicep one line max); Claude to learn-claude; AWS and GCP services to
  learn-aws / learn-gcp. The cross-cloud name map lives ONLY in leader session 1.
- Titles, widget ids and class names must not collide with siblings: do not reuse "Who can touch
  what", "The bill you did not plan", "A data platform on one page", "The IAM and cost bench", "The
  policy bench", "Who can see what", "Cost and performance", "Who gets in, at which level"; no new CSS
  classes (use only classes that exist in the template pages and style.css); no element ids beyond
  the section ids.
- Brackenmoor Clinics is constructed: say "constructed" on every page that uses it. Its hierarchy and
  people are fixed (map section 0): tenant brackenmoor.example (Entra ID) > Tenant root group >
  management groups platform, data, sandbox > subscriptions bm-data-prod and bm-bi-prod (under data),
  bm-data-dev (under sandbox) > resource groups rg-lake, rg-sql, rg-ai (prod), rg-lake (dev) >
  storage account bmlakeprod (containers raw, curated, phi), bmlakedev, Azure SQL bm-appts, Key Vault
  bm-kv, Azure OpenAI bm-aoai (deployment letters-gpt). Fabric capacity bm-fabric-f64, workspaces
  clinic-ops, finance-bi, finance-close. People: amara (platform-admins), jonah (data-eng), lena
  (bi-analysts, lake-readers), kofi (ai-team, itself a member of lake-readers), ravi (contractors);
  managed identities mi-ingest (user-assigned) and mi-letters (system-assigned).
- Bench numbers (RBAC scores, CU ladder) come ONLY from map section 5, and the page links
  `b8-the-rbac-and-capacity-bench.html#bench` for them.

## Figure grammar (hand-drawn, every figure)

Palette, ONLY these hexes (no invented greys): ink #201F1E · muted #605E5C · accent #0078D4 ·
deep #003E73 · mid #2B88D8 · soft #71AFE5 · tint #EFF6FC · faint #C8C6C4 · hairline #EDEBE9 ·
cyan #50E6FF (fill only) · cyan tint #E5FAFF · warm #FFB900 (fill only) · warm ink #7A4F00 · warm
tint #FFF4CE · `#FFFFFF` · universal reds `#991B1B` `#FEF2F2` `#FCA5A5` only for a wrong-way panel.
Text on a cyan or warm fill is #201F1E, never white; text on #003E73 or #0078D4 fills is #FFFFFF;
NEVER #0078D4 or #2B88D8 text anywhere (blue text is #003E73); never white text on #2B88D8.

- `<figure class="zoomable">` > `<svg viewBox="0 0 880 H" xmlns="http://www.w3.org/2000/svg" role="img"
  aria-label="the data, not the shape">` > `<defs>` + `<style>` + content, then
  `<figcaption>🔍 Click to zoom - takeaway</figcaption>`. Grow H, never W.
- Prefix unique per figure, used for every class and id: `<page><letter>` e.g. `a2a`, `a2b`, `b5c`
  (a, b, c for Parts 1-3, d for the build-along).
- `<defs>` holds with prefix P: a wobble filter `id="PSk"` (`feTurbulence type="fractalNoise"
  baseFrequency="0.02" numOctaves="2" seed="<int>"` + `feDisplacementMap scale="2.4"
  xChannelSelector="R" yChannelSelector="G"`, `x="-3%" y="-3%" width="106%" height="106%"`), a hachure
  pattern `id="PHc"` (7x7 userSpaceOnUse, rotate(-38), one #0078D4 line, opacity .5), an open
  arrowhead `id="PAr"` (path `M1 1 L9 5 L1 9`, fill none, ink stroke 1.6). ALL shapes sit inside ONE
  `<g filter="url(#PSk)" fill="none" stroke="#201F1E" stroke-width="2" stroke-linecap="round"
  stroke-linejoin="round">`; rects carry a tiny rotation (-4 to 4 degrees for hand-placed items,
  under 1 for panels). Fills: white, tint, cyan tint, the hachure for "the pile" or "the data", cyan
  for a secondary highlight, and warm #FFB900 ONLY for the one thing the figure is about. Text
  classes: `.PH` 800 12px ink heading · `.PL` 600 12px ink label · `.PS` 400 11px muted · `.PB` 800
  11px warm-ink #7A4F00 (on white or tint only) · `.PV` 800 16-20px deep value · `.PW` 800 12px white
  on a deep fill · `.PA` 700 11px deep axis caption · `.PN` 400 12px muted note. Do not override a
  class's fill with an inline style.
- ALL `<text>` outside the filtered group, sans stack, never below 10.5px.
- Lines and arrows must not pass through text (the gate flags "line-through-text"): route arrows
  around labels or stop them at box edges. Painted rects must not overlap each other unless one fully
  contains the other.
- Fit: max chars ≈ (box width - 20) / 7 at 12px, 6.4px/char at 11px; full-width note under 110
  chars; 40px between neighbouring point labels; bottom note 22px below the last row, H clears it by
  8px. Text must stay inside the box it labels. When in doubt, shorten.
- Floor: one figure per Part plus one in the build-along. Draw the MECHANISM (an assignment flowing
  down the scope tree, a deny assignment stopping a request, a token carrying groups, a partition key
  splitting documents, a smoothed job spreading over 24 hours), never a metaphor, never decoration.

## Voice and honesty

Every Part gets a real-world story. Composites say "constructed" in the callout or the coverage row.
Microsoft facts are quoted from the map with their page names. Short quotes only (under 30 words).

## Cross-links (absolute URLs)

- learn-aws: https://phoebefu6.github.io/learn-aws-with-phoebe/ · learn-gcp: https://phoebefu6.github.io/learn-gcp-with-phoebe/
- learn-terraform: https://phoebefu6.github.io/learn-terraform-with-phoebe/
- learn-data-warehouse: https://phoebefu6.github.io/learn-data-warehouse-with-phoebe/
- learn-databricks: https://phoebefu6.github.io/learn-databricks-with-phoebe/
- learn-data-access-control: https://phoebefu6.github.io/learn-data-access-control-with-phoebe/
- learn-data-engineering: https://phoebefu6.github.io/learn-data-engineering-with-phoebe/
- learn-data-pipelines: https://phoebefu6.github.io/learn-data-pipelines-with-phoebe/
- learn-data-orchestration: https://phoebefu6.github.io/learn-data-orchestration-with-phoebe/
- learn-streaming-data: https://phoebefu6.github.io/learn-streaming-data-with-phoebe/
- learn-ai-infra: https://phoebefu6.github.io/learn-ai-infra-with-phoebe/
- learn-claude: https://phoebefu6.github.io/learn-claude-with-phoebe/
- Hub: https://phoebefu6.github.io/learn-with-phoebe/

## Footer chain(s) and session titles

Footer left: "Leader session N of 6 · learn-azure-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a>" (Builder: "Builder session N of 8 · ...").
Footer right: "<a href="prev.html">← Prev: Title</a> &nbsp;·&nbsp; <a href="next.html">Next: Title →</a>"; session 1 starts "<a href="../index.html">← Course home</a>"; leader 6 and builder 8 end "<a href="../index.html">Course home</a>".

Leader chain: a1-what-azure-is-to-a-data-team.html "What Azure is to a data team" →
a2-entra-id-is-the-front-door.html "Entra ID is the front door" →
a3-who-can-do-what-and-where.html "Who can do what, and where" →
a4-where-the-data-lives.html "Where the data lives" → a5-fabric-in-one-picture.html "Fabric in one
picture" → a6-the-bill-behind-every-choice.html "The bill behind every choice".
Builder chain: b1-adls-gen2-layout-and-parquet.html "ADLS Gen2 layout and Parquet" →
b2-rbac-as-azure-evaluates-it.html "RBAC as Azure evaluates it" →
b3-managed-identities-and-key-vault.html "Managed identities and Key Vault" →
b4-azure-sql-and-cosmos-db-by-hand.html "Azure SQL and Cosmos DB by hand" →
b5-a-fabric-lakehouse-in-the-trial.html "A Fabric lakehouse in the trial" →
b6-data-factory-or-a-function.html "Data Factory or a Function" →
b7-microsoft-foundry-for-data-teams.html "Microsoft Foundry for data teams" →
b8-the-rbac-and-capacity-bench.html "The RBAC and capacity bench".

## Before you report

For each page: grep it for "—", "–", "this course", "draw", "Azure AI Foundry" not followed by
")"; count `<details` vs `</details>`, `<section` vs `</section>`, `<figure` vs `</figure>`, `<svg` vs
`</svg>`, `<text` vs `</text>`; check no `#0078D4` or `#2B88D8` appears as a text `fill` in your figure
`<style>`. Fix before reporting.
