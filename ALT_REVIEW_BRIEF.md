# Reviewer brief: alternative cards (independent review before publishing)

You did not write this text. Read `/home/claude/npi/FRAMEWORK.md` and `/home/claude/npi/ALT_BRIEF.md` first. The review pages `/home/claude/neural-project-institute/project-management-tools/<slug>/index.html` are the source of truth for scores, prices, plans, features and ratings; do not change scores or ranking. Lark is out of scope (leave Lark cards and Lark text exactly as they are).

## 1. Check and fix the new text (JSON)
- `/home/claude/npi/alt/tools.json` (only if your assignment says so): every about/feature/pro/pricing claim must match the tool's review page; prices, plan names, limits and ratings exact; no claims the review does not support; British spelling; no formulaic phrases.
- `/home/claude/npi/alt/<page>.json` for your pages: each lead must name the page's real switching reasons, be supported by the review pages or the alternatives page, include an honest limit, start with the tool name, and not repeat the card's "Choose X if..." line. `best_for` one sentence.
Fix problems directly in the JSON. Keep the JSON valid.

## 2. Fix existing copy on your alternatives pages (HTML, minimal edits)
Edit `/home/claude/neural-project-institute/project-management-tools/<page>/<page>-alternatives/index.html` only for these problems:
- Garbled or generic card first lines such as "Choose X if you value value for money", "if you value agile &amp; software teams", or the same "if you value feature depth / ease of use" repeated for several tools where it is inaccurate. Rewrite each as a specific, accurate "Choose X if you want ..." sentence (keep the `<b>...</b>` and the trailing space).
- FAQ answers (and the matching FAQPage JSON-LD text in the page's `<script type="application/ld+json">`) that name the page's own product as an alternative to itself; reword to name other tools.
- Claims stronger than the review pages: e.g. Microsoft Planner Plan 3 "adds resource management" (the review says its views support basic resource allocation but are not a substitute for dedicated resource management); Smartsheet "lost its free plan in 2025" (the review gives no year: say it has no free plan); Notion AI described without noting it is mainly on Business; ClickUp "direct Notion importer" if not supported by the ClickUp review.
Do NOT change card structure, scores, ranks, prices in the tmeta block, the comparison tables' numbers, or anything about Lark. Keep the JSON-LD valid (parse it with Python after editing).

## 3. Record
Write `/home/claude/npi/briefs/alt-<page>-review.json` per page: {"page": ..., "status": "PUBLISH|REVISE|HOLD", "json_changes": [...], "html_changes": [...], "claims_checked": [...], "unresolved": [...], "reviewer_note": "Automated review by an AI reviewer; not a human professional review."}. Use PUBLISH only if every new claim is supported and the HTML fixes are done.

Reply with one line per page: status, number of JSON changes, number of HTML changes, unresolved items.
