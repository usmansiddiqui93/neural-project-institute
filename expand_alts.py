"""Expand every non-Lark tool card on the alternatives pages with lead, about, best for, key features, pros and pricing.
Inputs: alt/tools.json (shared profiles) and alt/<page>.json (page-specific lead and best_for). Idempotent: skips cards already expanded.
Usage: python3 expand_alts.py <page> [<page> ...]"""
import sys, re, json, html, os

SITE = "/home/claude/neural-project-institute"
HERE = os.path.dirname(os.path.abspath(__file__))
e = lambda t: html.escape(t, quote=False)
li = lambda xs: "<ul>" + "".join(f"<li>{e(x)}</li>" for x in xs) + "</ul>"


def body(choose, prof, pg):
    return (f'<p>{choose}{e(pg["lead"])}</p><p>{e(prof["about"])}</p>'
            f'<p><b>Best for:</b> {e(pg["best_for"])}</p>'
            f'<p><b>Key features:</b></p>{li(prof["features"])}<p><b>Pros:</b></p>{li(prof["pros"])}'
            f'<p><b>Pricing:</b> {e(prof["pricing"])}</p>')


def run(page):
    tools = json.load(open(os.path.join(HERE, "alt", "tools.json")))
    pdata = json.load(open(os.path.join(HERE, "alt", page + ".json")))
    f = f"{SITE}/project-management-tools/{page}/{page}-alternatives/index.html"
    s = open(f, encoding="utf-8").read()
    done, out, pos = 0, [], 0
    for m in re.finditer(r'<article class="tcard">.*?</article>', s, re.S):
        card = m.group(0)
        name = re.search(r"<h3>(?:<a [^>]*>)?([^<]+)", card).group(1)
        if name == "Lark" or "<b>Key features:</b>" in card:
            continue
        if name not in tools or name not in pdata:
            raise SystemExit(f"{page}: missing data for {name}")
        pm = re.search(r'</div>\s*<p>(<b>[^<]*</b> )?.*?</p>\s*(<div class="tmeta">)', card, re.S)
        if not pm: raise SystemExit(f"{page}: card layout not recognised for {name}")
        new = card[:pm.start()] + "</div> " + body(pm.group(1) or "", tools[name], pdata[name]) + pm.group(2) + card[pm.end():]
        out.append(s[pos:m.start()] + new); pos = m.end(); done += 1
    out.append(s[pos:])
    open(f, "w", encoding="utf-8").write("".join(out))
    print(f"{page}: expanded {done} cards")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        run(p)
