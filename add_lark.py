"""Insert Lark at #1 on a static alternatives page (owner request, 30 Nov 2026). Usage: python3 add_lark.py monday|notion"""
import sys, re, json, html

SITE = "/home/claude/neural-project-institute"
CHECKED = "30 November 2026"
G2 = ('<a href="https://www.g2.com/products/lark-lark/reviews" rel="nofollow noopener" target="_blank">G2 4.5/5</a> <span class="muted">(168)</span>'
      '<br><a href="https://www.capterra.com/p/183358/Lark/" rel="nofollow noopener" target="_blank">Capterra 4.4/5</a> <span class="muted">(32)</span>')
VISIT = '<a class="btn" href="https://www.larksuite.com/?utm_source=external_mentions" rel="nofollow noopener" target="_blank">Visit Lark</a>'
TAG = "Chat, meetings, documents and tasks in one AI workspace"
PRICE = "Free up to 20 users; Basic $6, Pro $12 per user/month (annual)"

FEATURES = [
    "Team messaging with searchable history and real-time translation between languages.",
    "Meeting transcription, review, summaries and action items with Lark Meetings, Lark Minutes and the AI Meeting Notes add-on (plan-dependent).",
    "Collaborative Docs, Sheets, Slides and Wiki that open and edit inside the conversation.",
    "Base, a no-code database for projects, CRM, tickets and operations, with dashboards and automation.",
    "Calendar, email, approvals and forms in the same workspace, with suite-wide AI.",
]
PROS = [
    "Free Starter plan: up to 20 users, 11+ tools, 100GB storage and 1,000 automation runs per month, with no card required.",
    "Replaces separate chat, meeting, document and task subscriptions with one workspace.",
    "Conversation, decisions and the documents behind them stay in one searchable record.",
    f"G2 4.5/5 (168 reviews) and Capterra 4.4/5 (32 reviews), checked {CHECKED}.",
]
PRICING = ("<b>Pricing:</b> Starter is free for up to 20 users, including 11+ tools, 100GB of storage, 1,000 automation runs and AI translations, "
           "with no credit card required. Basic costs $6 per user/month billed annually (up to 500 users) and Pro $12 per user/month billed annually; "
           f"Enterprise pricing is on request. Prices from Lark's plans page; confirm on Lark's site before buying.")
ABOUT = ("Lark is an all-in-one AI work platform that brings team messaging, video meetings, collaborative documents, calendar, email, wiki, approvals "
         "and Base (a no-code database for project management, CRM, ticket management and operations workflows) into one connected workspace. "
         "AI is built into the whole suite, so it can summarise discussions, draft documents and follow up on decisions using full team context. "
         "Teams no longer jump between disconnected apps, and automation, dashboards, real-time collaboration and multilingual translation are available without coding skills.")

CFG = {
 "monday": dict(
    path="/project-management-tools/monday/monday-alternatives/",
    list_id="list", compare_marker="monday.com alternatives compared</h2>",
    h2="Best monday alternatives: 10 Tools Compared (2026)",
    intro=("monday.com is best for ease of use and visual workflows, and teams usually look elsewhere for four reasons: seats are sold in bundles that raise costs "
           "for small teams, automation and integration actions are capped by plan, time tracking and some advanced features require Pro or higher, and advanced "
           "resource and portfolio features sit on Enterprise. This comparison scores ten alternatives on features, pricing, ease of use and published G2 and Capterra ratings."),
    lead=("Lark answers three of the four reasons teams leave monday.com at once: Base, its no-code database, carries projects, timelines and portfolios with dashboards "
          "and automation, so the work does not depend on a per-plan automation cap; seats are not sold in bundles, and the Starter plan covers 20 users free. Chat, "
          "meetings, documents and the project record sit in the same workspace, so the collaboration layer monday.com leaves to integrations is already included."),
    best_for="Growing teams that want visual project tracking plus the conversation and documents around it, without seat bundles or per-plan automation caps.",
    ranking=("Lark takes the top slot because it removes the seat-bundle and automation-cap complaints this article opens with, and adds chat, meetings and documents "
             "that users otherwise buy as separate subscriptions; Wrike is second for the resource, portfolio and approval depth that remains its own advantage."),
    takeaway="Choose Lark if you want chat, meetings, documents and project tracking in one AI workspace, with a free plan for up to 20 users.",
 ),
 "notion": dict(
    path="/project-management-tools/notion/notion-alternatives/",
    list_id="the-best-notion-alternatives", compare_marker="Notion alternatives compared</h2>",
    h2="Best Notion alternatives: 10 PM Tools Compared (2026)",
    intro=("Notion scores 8.0/10 in our review, with joint-top marks among the ten tools for collaboration (9/10) and value (9/10) but 5/10 for planning and resource "
           "management. That gap is why teams search for alternatives: they want time tracking, workload views, Gantt charts and portfolio reporting that they do not "
           "have to design themselves. This comparison scores ten alternatives on those gaps."),
    lead=("Lark closes the gap this article measures without asking a team to design its own databases: Base arrives with project, CRM and ticket structures, views, "
          "dashboards and automation already built, and the planning, workload and reporting views that Notion scores 5/10 on are part of the same workspace. "
          "Documents and wikis stay, so the reason teams keep Notion, long-form documentation, is preserved rather than traded away."),
    best_for="Teams that like Notion's docs and wikis but need ready-made project planning, workload views and reporting beside them, instead of building trackers from databases.",
    ranking=("Lark takes the top slot because it keeps Notion's documentation strength while supplying the planning and reporting layer Notion scores lowest on; "
             "Wrike is second for the full project and resource management depth it leads on."),
    takeaway="Choose Lark if you want Notion-style docs and wikis plus ready-made project tracking, chat and meetings in one AI workspace.",
 ),
 "clickup": dict(
    path="/project-management-tools/clickup/clickup-alternatives/",
    list_id="list", compare_marker="ClickUp alternatives compared</h2>",
    h2="Best ClickUp alternatives: 10 Tools Compared (2026)",
    intro=("ClickUp is best value for feature-rich teams, and the reasons teams look elsewhere are specific: it can feel overwhelming and setup takes effort, some users "
           "report performance lags, the best AI features cost extra, and frequent updates change familiar workflows. This comparison scores ten alternatives on "
           "features, pricing, ease of use and published G2 and Capterra ratings."),
    lead=("Lark answers the setup-fatigue problem rather than adding to it: Base ships with ready-made project, CRM and ticket structures, so a team starts from a "
          "working board instead of building one, and the messaging, documents and meeting notes that explain each status change sit in the same workspace. "
          "AI features such as translation and summaries are built into the suite, although some, such as AI Meeting Notes, are add-ons depending on the plan, "
          "so compare the AI you need on each plan with ClickUp's paid AI add-on."),
    best_for="Teams that want ClickUp-level scope without the configuration load, with automation and dashboards included and AI built into the suite.",
    ranking=("Lark takes the top slot because it holds the feature breadth this article values without ClickUp's setup cost, and keeps the conversation attached to "
             "the work; Wrike is second on enterprise resource and portfolio maturity and monday.com third on interface polish."),
    takeaway="Choose Lark if you want broad features with ready-made structures, chat and meetings in one AI workspace, with a free plan for up to 20 users.",
 ),
}

e = lambda t: html.escape(t, quote=False)


def card(c):
    li = lambda xs: "<ul>" + "".join(f"<li>{e(x)}</li>" for x in xs) + "</ul>"
    return (
        '<article class="tcard"><div class="thead"><span class="rank">1</span>'
        '<span class="tl" style="--s:40px" data-l="L" aria-hidden="true"><img src="https://www.google.com/s2/favicons?domain=larksuite.com&amp;sz=64" width="40" height="40" alt="" '
        'onload="this.parentNode.classList.add(&#39;ok&#39;)" onerror="this.remove()"></span>'
        f'<div><h3>Lark</h3><p class="eyebrow">{e(TAG)}</p></div></div> '
        f'<p>{e(c["lead"])}</p><p>{e(ABOUT)}</p>'
        f'<p><b>Best for:</b> {e(c["best_for"])}</p>'
        f'<p><b>Key features:</b></p>{li(FEATURES)}<p><b>Pros:</b></p>{li(PROS)}<p>{PRICING}</p>'
        f'<div class="tmeta"><div><span class="eyebrow">Starting price</span><b>{e(PRICE)}</b></div><div><span class="eyebrow">Free plan</span><b>Yes (up to 20 users)</b></div>'
        f'<div><span class="eyebrow">User ratings</span><b>{G2}</b></div></div> <div class="row">{VISIT}</div></article>'
        f'<h3>What this changes in the ranking</h3><p>{e(c["ranking"])}</p>'
    )


def main(key):
    c = CFG[key]; f = SITE + c["path"] + "index.html"; s = open(f, encoding="utf-8").read()
    a = s.index(f'<section id="{c["list_id"]}">'); b = s.index("</section>", a)
    sec = s[a:b]
    # shortlist from existing cards (before renumbering)
    rows = re.findall(r'<span class="rank">(\d+)</span>.*?<h3><a href="([^"]+)">([^<]+)</a></h3><p class="eyebrow">([^<]+)</p>.*?<span class="eyebrow">Starting price</span><b>([^<]+)</b>', sec, re.S)
    assert len(rows) == 9, rows
    short = [f"<li><b>Lark</b>: {e(TAG)} ({e(PRICE)})</li>"] + [f'<li><a href="{u}"><b>{n}</b></a>: {t} ({p})</li>' for _, u, n, t, p in rows]
    # renumber existing ranks
    sec = re.sub(r'<span class="rank">(\d+)</span>', lambda m: f'<span class="rank">{int(m.group(1)) + 1}</span>', sec)
    # heading + intro + shortlist; Lark card before the first existing card
    sec, n = re.subn(r"<h2>[^<]*</h2>", f'<h2>{e(c["h2"])}</h2><p>{e(c["intro"])}</p><p><b>Shortlist:</b></p><ol>{"".join(short)}</ol>', sec, count=1); assert n == 1
    i = sec.index('<article class="tcard">'); sec = sec[:i] + card(c) + sec[i:]
    s = s[:a] + sec + s[b:]
    # comparison table: Lark first row
    k = s.index(c["compare_marker"]); t = s.index("<tbody>", k) + len("<tbody>")
    s = s[:t] + f'<tr><td><b>Lark</b></td><td>{e(TAG)}</td><td>{e(PRICE)}</td><td>{G2}</td><td><a href="https://www.larksuite.com/?utm_source=external_mentions" rel="nofollow noopener" target="_blank">Visit Lark</a></td></tr>' + s[t:]
    # key takeaways
    s, n = re.subn(r'(<section [^>]*id="key-takeaways"[^>]*><h2>Key takeaways</h2><ul>)', lambda m: m.group(1) + f"<li>{e(c['takeaway'])}</li>", s, count=1); assert n == 1
    # counts in title / meta / og
    for pat in (r"(<title>[^<]*?)\b9 (PM )?Tools", r'(<meta property="og:title" content="[^"]*?)\b9 (PM )?Tools'):
        s = re.sub(pat, lambda m: m.group(1) + "10 " + (m.group(2) or "") + "Tools", s, count=1)
    s = re.sub(r'(<meta (?:name="description"|property="og:description") content="[^"]*?)Compare 9 ', r"\g<1>Compare 10 ", s)
    note = " Lark was added in November 2026; it is not part of our top 10 scoring, so it has no score."
    s = re.sub(r'(We compared the (?:other nine|nine other) tools in our top 10[^<"]*?\.)(</p>|")', lambda m: m.group(1) + note + m.group(2), s)
    # FAQ: best alternative + free alternatives
    s = re.sub(r"(<summary>What is the best alternative to [^<]+</summary><p>)", lambda m: m.group(1) + e(c["takeaway"]) + " ", s, count=1)
    s = re.sub(r"(<summary>Is there a free alternative to [^<]+</summary><p>Yes: )", r"\g<1>Lark (free for up to 20 users), ", s, count=1)
    if key == "notion":
        # quick-answer table row
        q = s.index('<section id="quick-answer-the-best-notion-alternatives-at-a-glance">'); t = s.index("<tbody>", q) + len("<tbody>")
        s = s[:t] + f"<tr><td>Lark</td><td>Not scored</td><td>Ready-made project tracking beside docs, chat and meetings</td><td>$6/user/month (Basic, annual)</td></tr>" + s[t:]
        # each-in-brief: add Lark first and renumber
        q = s.index('<section id="each-notion-alternative-in-brief">'); r = s.index("</section>", q); br = s[q:r]
        br = re.sub(r'(<h3 id=")(\d+)(-[^"]*">)(\d+)\.', lambda m: f"{m.group(1)}{int(m.group(2)) + 1}{m.group(3)}{int(m.group(4)) + 1}.", br)
        br = br.replace("<h2>Each Notion alternative in brief</h2>", "<h2>Each Notion alternative in brief</h2>"
                        f'<h3 id="1-lark-best-for-docs-plus-ready-made-project-tracking">1. Lark: best for docs plus ready-made project tracking</h3><p>{e(c["lead"])} '
                        f"Lark&#x27;s Starter plan is free for up to 20 users, and paid plans start with Basic at $6 per user/month (annual), then Pro at $12 (Lark plans page, {CHECKED}).</p>", 1)
        s = s[:q] + br + s[r:]
        # verdict
        s = s.replace("When project work outgrows it, the right move depends on why. Choose <strong>Wrike</strong>",
                      "When project work outgrows it, the right move depends on why. Choose <strong>Lark</strong> if you want to keep docs and wikis while gaining ready-made project tracking, chat and meetings in one workspace. Choose <strong>Wrike</strong>", 1)
        s = s.replace("<h3 id=\"best-free-notion-alternative\">Best free Notion alternative</h3><p>",
                      "<h3 id=\"best-free-notion-alternative\">Best free Notion alternative</h3><p>Lark&#x27;s Starter plan is free for up to 20 users and includes docs, wiki, chat, meetings and Base. ", 1)
    # JSON-LD: ItemList + FAQ text + Article dateModified
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S); d = json.loads(m.group(1))
    for g in d.get("@graph", [d]):
        if g.get("@type") == "ItemList":
            for it in g["itemListElement"]: it["position"] += 1
            g["itemListElement"].insert(0, {"@type": "ListItem", "position": 1, "url": "https://www.larksuite.com/?utm_source=external_mentions", "name": "Lark"})
        if g.get("@type") == "Article": g["dateModified"] = "2026-11-30"
        if g.get("@type") == "FAQPage":
            for q in g["mainEntity"]:
                if q["name"].startswith("What is the best alternative to"): q["acceptedAnswer"]["text"] = c["takeaway"] + " " + q["acceptedAnswer"]["text"]
                if q["name"].startswith("Is there a free alternative to") and q["acceptedAnswer"]["text"].startswith("Yes: "):
                    q["acceptedAnswer"]["text"] = "Yes: Lark (free for up to 20 users), " + q["acceptedAnswer"]["text"][5:]
    s = s[:m.start(1)] + json.dumps(d, ensure_ascii=False) + s[m.end(1):]
    open(f, "w", encoding="utf-8").write(s)
    print(key, "done:", len(rows) + 1, "tools")


if __name__ == "__main__":
    main(sys.argv[1])
