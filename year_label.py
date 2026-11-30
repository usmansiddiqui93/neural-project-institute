"""Relabel headline year 2026 -> 2027 (owner request 30 Nov 2026) in titles, H1/H2, TOC text, meta/og descriptions and JSON-LD headline/name.
Never touches factual dates (a day or month next to the year), page anchors or body text. Usage: python3 year_label.py [--dry]"""
import os, re, sys, json

SITE = "/home/claude/neural-project-institute"
LANGS = ("de", "es", "fr", "it", "ja", "ru", "zh")
EXCLUDE = ("/project-management/pmp-certification/", "/project-management/35-contact-hours-pmp/", "/project-management/agile/is-agile-the-future-of-project-management/")
INCLUDE_GUIDES = ("/project-management/", "/project-management/project-management-software/", "/project-management/project-management-software-features/")
MONTHS = ("january february march april may june july august september october november december jan feb mar apr jun jul aug sep sept oct nov dec "
          "januar februar märz mai juni juli oktober dezember enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre "
          "janvier février mars avril mai juin juillet août septembre octobre novembre décembre gennaio febbraio aprile maggio giugno luglio agosto settembre ottobre dicembre "
          "января февраля марта апреля мая июня июля августа сентября октября ноября декабря").split()
DRY = "--dry" in sys.argv


def relabel(t):
    def rep(m):
        before = t[max(0, m.start() - 14):m.start()].lower()
        after = t[m.end():m.end() + 4]
        if re.search(r"\d\.?\s*$", before) or any(before.rstrip(" .").endswith(mn) for mn in MONTHS): return m.group(0)
        if re.match(r"\s*年\s*\d", after) or re.match(r"[-/]\d", after) or "月" in before[-3:]: return m.group(0)
        return "2027"
    return re.sub(r"(?<!\d)2026(?!\d)", rep, t)


def page_url(root):
    rel = root[len(SITE):] + "/"
    parts = rel.strip("/").split("/")
    base = "/" + "/".join(parts[1:]) + "/" if parts and parts[0] in LANGS else rel
    return rel, base.replace("//", "/")


def in_scope(s, rel, base):
    if base.startswith("/project-management-tools/"): return True
    if rel.startswith(tuple("/" + l + "/" for l in LANGS)):
        m = re.search(r'hreflang="en" href="https://neuralprojectinstitute\.com([^"]+)"', s)
        en = m.group(1) if m else None
        return bool(en) and (en.startswith("/project-management-tools/") or en in INCLUDE_GUIDES) and en not in EXCLUDE
    return rel in INCLUDE_GUIDES and rel not in EXCLUDE


def process(s):
    n0 = s
    s = re.sub(r"(<title>)([^<]*)(</title>)", lambda m: m.group(1) + relabel(m.group(2)) + m.group(3), s)
    s = re.sub(r"(<h[12][^>]*>)([^<]*)(</h[12]>)", lambda m: m.group(1) + relabel(m.group(2)) + m.group(3), s)
    s = re.sub(r'(<meta (?:name="description"|property="og:title"|property="og:description"|name="twitter:title"|name="twitter:description") content=")([^"]*)(")',
               lambda m: m.group(1) + relabel(m.group(2)) + m.group(3), s)
    s = re.sub(r'(<meta content=")([^"]*)(" (?:name="description"|property="og:title"|property="og:description")>)', lambda m: m.group(1) + relabel(m.group(2)) + m.group(3), s)
    s = re.sub(r'(<nav aria-label="[^"]*"><ol>)(.*?)(</ol></nav>)', lambda m: m.group(1) + re.sub(r">([^<]*)<", lambda x: ">" + relabel(x.group(1)) + "<", m.group(2)) + m.group(3), s, flags=re.S)
    def ld(m):
        try: d = json.loads(m.group(2))
        except Exception: return m.group(0)
        def walk(x):
            if isinstance(x, dict):
                for k, v in x.items():
                    if k in ("headline", "name") and isinstance(v, str): x[k] = relabel(v)
                    else: walk(v)
            elif isinstance(x, list): [walk(v) for v in x]
        walk(d); return m.group(1) + json.dumps(d, ensure_ascii=False) + m.group(3)
    s = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', ld, s, flags=re.S)
    return s, s != n0


changed = []
for root, dirs, files in os.walk(SITE):
    if "/.git" in root or "index.html" not in files: continue
    p = os.path.join(root, "index.html"); s = open(p, encoding="utf-8").read()
    if 'http-equiv="refresh"' in s: continue
    rel, base = page_url(root)
    if not in_scope(s, rel, base): continue
    new, ch = process(s)
    if ch:
        changed.append(rel)
        if not DRY: open(p, "w", encoding="utf-8").write(new)
print(len(changed), "pages changed")
print("\n".join(sorted(changed)[:8]))
