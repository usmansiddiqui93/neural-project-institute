# Brief: detailed alternative cards (site owner request, 30 Nov 2026)

The site owner wants every tool card on the 10 alternatives pages (`/home/claude/neural-project-institute/project-management-tools/<tool>/<tool>-alternatives/index.html`) to carry the same detail as the Lark card already on the monday.com, Notion and ClickUp pages: a lead paragraph explaining how the tool answers that page's reasons for switching, a short "about", "Best for", 5 key features, 4 pros and a pricing paragraph. Look at the Lark card on `/home/claude/neural-project-institute/project-management-tools/monday/monday-alternatives/index.html` for the format and length. Lark itself is NOT part of this task.

Follow the editorial rules in `/home/claude/npi/FRAMEWORK.md` (accuracy, no invented facts, British spelling, no formulaic phrases, positive and fair to every tool). Never contradict the site's tool review pages, which are the source of truth for scores, prices, plans, features and ratings: `/home/claude/neural-project-institute/project-management-tools/<slug>/index.html` (slugs: wrike, monday, asana, clickup, smartsheet, trello, jira, microsoft-planner, notion, basecamp). Do not change scores or ranking. Do not edit any HTML; write only the JSON files named below.

## Task A: tool profiles (one file for all 10 tools)
Write `/home/claude/npi/alt/tools.json`:
```json
{"Wrike": {"slug": "wrike",
  "about": "2–3 sentences: what the product is and its core strengths, neutral and specific.",
  "features": ["5 items, one sentence each, specific features with plan notes where the review gives them"],
  "pros": ["4 items, one sentence each; one may cite the G2 and Capterra ratings exactly as the review page shows them"],
  "pricing": "One paragraph: free plan (limits) and each paid tier with its price and billing basis exactly as the review page states, then 'Prices from our <Tool> review (checked <date shown on the review page>); confirm on the vendor's site before buying.'",
  "source_notes": "which review-page sections each fact came from; anything you could not confirm"}, ...}
```
Keys must be the display names used on the cards: Wrike, monday.com, Asana, ClickUp, Smartsheet, Trello, Jira, Microsoft Planner, Notion, Basecamp.

## Task B: page-specific leads
For each assigned alternatives page, read the page (especially its "why look for alternatives" reasons, its verdict and its existing card text) and, for every non-Lark tool on it, write:
- `lead`: 2–4 sentences on how this tool answers THIS page's switching reasons (name the reasons), including one honest trade-off or limit, using facts from the review pages. Start with the tool's name. Do not repeat the card's existing "Choose X if..." sentence, which stays as the card's first line.
- `best_for`: one sentence, starting with a capital letter, describing the team this tool suits as an alternative to the page's product.
Write `/home/claude/npi/alt/<page>.json` (page = asana, basecamp, clickup, jira, microsoft-planner, monday, notion, smartsheet, trello, wrike):
```json
{"Wrike": {"lead": "...", "best_for": "..."}, "monday.com": {...}}
```
Use exactly the tool names shown on that page's cards (skip Lark). Every claim must be supported by the review pages or the alternatives page itself.

## Reply
List the files written and any facts you could not confirm or that conflict between pages.
