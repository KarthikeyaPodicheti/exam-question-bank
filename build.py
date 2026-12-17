#!/usr/bin/env python3
"""Build a static GitHub Pages site from the markdown question banks in ./sources.

No dependencies. Run: python build.py
Output: ./docs (index.html, one page per source, styles.css, raw copies under docs/source/)
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "sources"
OUT = ROOT / "docs"

# slug, source file, title, subtitle, paper code, accent
PAGES = [
    ("data-science-qb", "data-science-qb.md", "Data Science - Question Bank",
     "Units 1-5, SAQ + LAQ", "1PC509AD", "#4c8dff"),
    ("m2-previous-paper-jan2025", "m2-previous-paper-jan2025.md", "Maths-II - Jan 2025 Paper",
     "Previous paper, Part A + Part B", "BS202HS", "#ff9f43"),
    ("qb-m2-mapped", "qb-m2-mapped.md", "Maths-II - QB mapped to M21",
     "M24 question bank mapped to your syllabus", "BS202HS", "#ff9f43"),
    ("qb-m2-friend", "qb-m2-friend.md", "Maths-II - Friend's QB",
     "Peer question bank, unit by unit", "BS202HS", "#ff9f43"),
    ("m2-crash-all-units", "m2-crash-all-units.md", "Maths-II - Crash Notes",
     "All units, condensed", "BS202HS", "#ff9f43"),
    ("m2-unit5-laplace", "m2-unit5-laplace.md", "Laplace Transforms - Unit V",
     "Notes + worked problems", "BS202HS", "#ff9f43"),
    ("m2-unit5-laplace-cheatsheet", "m2-unit5-laplace-eagle-cheatsheet.md", "Laplace - Cheat Sheet",
     "Formula sheet and drills", "BS202HS", "#ff9f43"),
    ("ds-crash-all-units", "1PC509AD-ds-crash-all-units.md", "Data Science - Crash Notes",
     "All units, condensed", "1PC509AD", "#4c8dff"),
]

# Standalone HTML pages: copied as-is, wrapped with a back bar and the shared
# colour variables the source file expects from its host.
HTML_PAGES = [
    ("ds-unit1-qa", "1PC509AD-ds-unit1-qa.html", "Data Science - Unit I Q&amp;A",
     "Data science process + linear algebra, worked answers", "1PC509AD", "#4c8dff"),
    ("ds-unit2-qa", "1PC509AD-ds-unit2-qa.html", "Data Science - Unit II Q&amp;A",
     "Descriptive statistics, EDA, inference, worked answers", "1PC509AD", "#4c8dff"),
    ("ds-unit3-laq", "1PC509AD-ds-unit3-laq.html", "Data Science - Unit III LAQ",
     "R programming - six Tier 1 long answers, worked", "1PC509AD", "#4c8dff"),
    ("ds-part-a-all-units", "1PC509AD-ds-partA-all-units.html", "Data Science - Part A, all 50",
     "Two-mark answers, unit by unit, 10 per unit", "1PC509AD", "#4c8dff"),
    # Deep Learning pages live under /dl/
    ("dl/dl-unit1-partA", "1PC713AD-unit1-partA-full.html", "Deep Learning - Unit I Part A",
     "Neurons, perceptron vs MLP, activation functions - 15 two-mark answers with diagrams",
     "1PC713AD", "#84cc16"),
    ("dl/dl-unit2-partA", "1PC713AD-unit2-partA-full.html", "Deep Learning - Unit II Part A",
     "Backprop, optimizers, bias-variance, regularization - 17 two-mark answers with diagrams",
     "1PC713AD", "#84cc16"),
    ("dl/dl-unit3-partA", "1PC713AD-unit3-partA-full.html", "Deep Learning - Unit III Part A",
     "CNNs, LeNet to ResNet, object detection - 17 two-mark answers with diagrams",
     "1PC713AD", "#84cc16"),
    ("dl/dl-gaps-partA", "1PC713AD-gaps-partA-full.html", "Deep Learning - Gap fillers Part A",
     "Unit II + Unit III gap-filler questions - 8 two-mark answers with diagrams",
     "1PC713AD", "#84cc16"),
    ("dl/dl-partB-highyield", "1PC713AD-partB-highyield.html", "Deep Learning - Part B high-yield",
     "16 likely LAQs, units I-V - 8-mark plan, diagram and write-this bullets on each",
     "1PC713AD", "#84cc16"),
]

WRAP_CSS = """<style>
:root{
  --foreground:#e6eaf2; --muted-foreground:#96a0b5; --primary:#e6eaf2;
  --border:#28303f; --surface-recessed:#1c2230; --surface-attention:#2a2418;
  --surface-selected:#1f2735; --warning-text:#f0b357;
  --chart-1:#7c6cff; --chart-2:#4c8dff; --chart-3:#3fbf8f; --radius:8px;
  --font-sans:"Inter",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;
  --font-mono:ui-monospace,"Cascadia Code","SF Mono",Consolas,monospace;
}
@media (prefers-color-scheme:light){
  :root{
    --foreground:#141a24; --muted-foreground:#5b6678; --primary:#141a24;
    --border:#dfe4ee; --surface-recessed:#f2f4f9; --surface-attention:#fff8e6;
    --surface-selected:#eef1f8; --warning-text:#8a5a00;
    --chart-1:#5b48d6; --chart-2:#2a5bd7; --chart-3:#12805c;
  }
}
html{scroll-behavior:smooth}
html body{background:#0e1117;padding:0}
@media (prefers-color-scheme:light){ html body{background:#f7f8fb} }
.wrapbar{position:sticky;top:0;z-index:50;display:flex;justify-content:space-between;
  align-items:center;padding:12px 22px;border-bottom:1px solid var(--border);
  background:#151a23;font:600 13.5px/1.4 var(--font-sans)}
@media (prefers-color-scheme:light){ .wrapbar{background:#fff} }
.wrapbar a{color:var(--foreground);text-decoration:none}
.wrapbar a:hover{color:#8fb4ff}
.wrapbar .code{font:600 11px var(--font-mono);letter-spacing:.08em;
  color:var(--muted-foreground);border:1px solid var(--border);border-radius:999px;
  padding:3px 9px;background:var(--surface-recessed)}
.wrapbody{max-width:780px;margin:0 auto;padding:30px 22px 90px}
</style>
"""

BAR = ('<div class="wrapbar"><a href="index.html">&larr; All papers</a>'
       '<span class="code">%s</span></div>\n<div class="wrapbody">')

# The DL pages use --card / --primary / status colours that the shared wrap
# should supply so the cards read correctly on the site background.
NL_VARS = """<style>
:root{--card:#151a23;--surface-raised:#1c2230;--primary:#84cc16;
  --subtle-foreground:#96a0b5;--success:#3fbf8f;--warning:#f0b357;--destructive:#f87171}
@media (prefers-color-scheme:light){
  :root{--card:#fff;--surface-raised:#f2f4f9;--primary:#4d7c0f;
    --subtle-foreground:#6b7280;--success:#12805c;--warning:#8a5a00;--destructive:#b91c1c}
}
</style>
"""


def wrap_html(raw, code, nested=False):
    extra = NL_VARS if nested else ""
    raw = raw.replace("</head>", WRAP_CSS + extra + "</head>", 1)
    bar = BAR % code
    if nested:
        bar = bar.replace('href="index.html"', 'href="../index.html"')
    raw = raw.replace("<body>", "<body>\n" + bar, 1)
    return raw.replace("</body>", "</div>\n</body>", 1)


def slug(text):
    text = re.sub(r"<[^>]+>", "", text)
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-") or "s"


def inline(text):
    codes = []

    def stash(m):
        codes.append(m.group(1))
        return "\x00%d\x00" % (len(codes) - 1)

    text = re.sub(r"`([^`]+)`", stash, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", r'<img alt="\1" src="\2">', text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)",
                  r'<a href="\2" target="_blank" rel="noopener">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", text)

    def unstash(m):
        return "<code>" + html.escape(codes[int(m.group(1))]) + "</code>"

    return re.sub(r"\x00(\d+)\x00", unstash, text)


LIST_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")


def render_list(lines, i):
    items = []
    n = len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if j < n and LIST_RE.match(lines[j]):
                i += 1
                continue
            break
        m = LIST_RE.match(line)
        if m:
            indent = len(m.group(1).expandtabs(4))
            items.append([indent, m.group(2)[0].isdigit(), [m.group(3)]])
            i += 1
            continue
        if items and line.startswith((" ", "\t")):
            items[-1][2].append(line.strip())
            i += 1
            continue
        break

    out, stack = [], []
    for indent, ordered, texts in items:
        tag = "ol" if ordered else "ul"
        while stack and indent < stack[-1][0]:
            out.append("</li></%s>" % stack[-1][1])
            stack.pop()
        if stack and indent == stack[-1][0]:
            if stack[-1][1] != tag:
                out.append("</li></%s><%s>" % (stack[-1][1], tag))
                stack[-1] = (indent, tag)
            else:
                out.append("</li>")
        else:
            out.append("<%s>" % tag)
            stack.append((indent, tag))
        out.append("<li>" + inline(" ".join(texts)))
    while stack:
        out.append("</li></%s>" % stack[-1][1])
        stack.pop()
    return "\n".join(out), i


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


ALIGN_RE = re.compile(r"^\s*\|?[\s:|-]*-[\s:|-]*$")


def render(md, headings):
    md = md.replace("\r\n", "\n")
    lines = md.split("\n")
    out, i, n = [], 0, len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue

        m = re.match(r"^(```|~~~)(.*)$", line)
        if m:
            fence, lang = m.group(1), m.group(2).strip()
            i += 1
            buf = []
            while i < n and not lines[i].startswith(fence):
                buf.append(lines[i])
                i += 1
            i += 1
            cls = ' class="language-%s"' % html.escape(lang) if lang else ""
            out.append("<pre><code%s>%s</code></pre>"
                       % (cls, html.escape("\n".join(buf), quote=False)))
            continue

        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            lvl, txt = len(m.group(1)), m.group(2).strip()
            hid = slug(txt) + ("-%d" % i if any(h[1] == slug(txt) for h in headings) else "")
            if lvl in (2, 3):
                headings.append((lvl, hid, re.sub(r"[*`]", "", txt)))
            out.append('<h%d id="%s">%s</h%d>' % (lvl, hid, inline(txt), lvl))
            i += 1
            continue

        if re.match(r"^(-{3,}|\*{3,}|_{3,})\s*$", line):
            out.append("<hr>")
            i += 1
            continue

        if line.lstrip().startswith("|") and i + 1 < n and ALIGN_RE.match(lines[i + 1]) \
                and "-" in lines[i + 1]:
            head = split_row(line)
            aligns = []
            for c in split_row(lines[i + 1]):
                left, right = c.startswith(":"), c.endswith(":")
                aligns.append("center" if left and right else "right" if right
                              else "left" if left else "")
            i += 2
            body = []
            while i < n and lines[i].lstrip().startswith("|"):
                body.append(split_row(lines[i]))
                i += 1
            th = "".join('<th%s>%s</th>' % (
                ' style="text-align:%s"' % aligns[k] if k < len(aligns) and aligns[k] else "",
                inline(c)) for k, c in enumerate(head))
            rows = []
            for r in body:
                rows.append("<tr>" + "".join(
                    "<td%s>%s</td>" % (
                        ' style="text-align:%s"' % aligns[k]
                        if k < len(aligns) and aligns[k] else "", inline(c))
                    for k, c in enumerate(r)) + "</tr>")
            out.append('<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
                       % (th, "".join(rows)))
            continue

        if line.lstrip().startswith(">"):
            buf = []
            while i < n and lines[i].lstrip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append("<blockquote>%s</blockquote>" % render("\n".join(buf), []))
            continue

        if LIST_RE.match(line):
            block, i = render_list(lines, i)
            out.append(block)
            continue

        buf = []
        while i < n and lines[i].strip() and not re.match(r"^(#{1,6}\s|```|~~~)", lines[i]) \
                and not LIST_RE.match(lines[i]) and not lines[i].lstrip().startswith(("|", ">")) \
                and not re.match(r"^(-{3,}|\*{3,}|_{3,})\s*$", lines[i]):
            buf.append(lines[i].strip())
            i += 1
        if buf:
            out.append("<p>%s</p>" % inline(" ".join(buf)))
    return "\n".join(out)


SHELL = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} - Sem VII Q&amp;A</title>
<meta name="description" content="{sub} - {code} exam preparation question bank with answers.">
<link rel="stylesheet" href="styles.css">
</head>
<body style="--accent:{accent}">
<header class="top">
  <a class="back" href="index.html">&larr; All papers</a>
  <span class="code">{code}</span>
</header>
<div class="wrap">
  <aside class="toc">
    <p class="toc-h">On this page</p>
    <nav>{toc}</nav>
    <a class="raw" href="source/{src}">Raw markdown</a>
  </aside>
  <main>
    <h1 class="page-title">{title}</h1>
    <p class="page-sub">{sub}</p>
    <article class="md">
{body}
    </article>
  </main>
</div>
<footer>MCET &middot; AI &amp; DS &middot; M21 &middot; Osmania University</footer>
</body>
</html>
"""

INDEX = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sem VII - Question Banks &amp; Answers</title>
<meta name="description" content="Question banks, previous papers and crash notes for B.E. Sem VII exams, MCET AI and DS, Osmania University.">
<link rel="stylesheet" href="styles.css">
</head>
<body style="--accent:#7c6cff">
<header class="top">
  <span class="brand">Sem VII &middot; Question Bank</span>
</header>
<div class="hero">
  <h1>Question banks &amp; answers</h1>
  <p>MCET &middot; AI &amp; DS &middot; M21 &middot; Osmania University. Every paper's questions with model answers, in one place.</p>
</div>
<main class="cards">
{cards}
</main>
<footer>Built from the sem-exams study folder.</footer>
</body>
</html>
"""

CARD = """  <a class="card" href="{slug}.html" style="--accent:{accent}">
    <span class="badge">{code}</span>
    <h2>{title}</h2>
    <p>{sub}</p>
    <span class="go">Open &rarr;</span>
  </a>"""

CSS = """
*,*::before,*::after{box-sizing:border-box}
:root{
  --accent:#7c6cff;
  --bg:#0e1117; --panel:#151a23; --panel2:#1c2230;
  --tx:#e6eaf2; --muted:#96a0b5; --line:#28303f;
  --mono:ui-monospace,"Cascadia Code","SF Mono",Consolas,monospace;
  --sans:"Inter",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;
}
@media (prefers-color-scheme:light){
  :root{--bg:#f7f8fb;--panel:#fff;--panel2:#f0f2f8;--tx:#141a24;--muted:#5b6678;--line:#dfe4ee}
}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--tx);font:16px/1.65 var(--sans);
  -webkit-font-smoothing:antialiased}
a{color:var(--accent)}
.top{display:flex;align-items:center;justify-content:space-between;gap:16px;
  padding:14px 22px;border-bottom:1px solid var(--line);background:var(--panel);
  position:sticky;top:0;z-index:20;backdrop-filter:blur(8px)}
.top a{text-decoration:none;font-weight:600;color:var(--tx)}
.top .back:hover{color:var(--accent)}
.brand{font-weight:700;letter-spacing:.02em}
.code{font:600 12px var(--mono);letter-spacing:.08em;color:var(--accent);
  border:1px solid var(--line);border-radius:999px;padding:4px 10px;background:var(--panel2)}
.wrap{display:grid;grid-template-columns:250px minmax(0,1fr);gap:40px;
  max-width:1180px;margin:0 auto;padding:34px 22px 80px}
@media(max-width:900px){.wrap{grid-template-columns:1fr;gap:18px}}
.toc{position:sticky;top:74px;align-self:start;max-height:calc(100vh - 110px);
  overflow:auto;border-left:2px solid var(--line);padding-left:14px}
@media(max-width:900px){.toc{position:static;max-height:none;border:1px solid var(--line);
  border-radius:12px;padding:14px}}
.toc-h{margin:0 0 10px;font:600 11px var(--sans);text-transform:uppercase;
  letter-spacing:.1em;color:var(--muted)}
.toc nav{display:flex;flex-direction:column;gap:2px}
.toc nav a{font-size:13.5px;line-height:1.4;text-decoration:none;color:var(--muted);
  padding:4px 0;display:block}
.toc nav a:hover{color:var(--accent)}
.toc nav a.l3{padding-left:14px;font-size:12.5px}
.raw{display:inline-block;margin-top:16px;font-size:12px;color:var(--muted);
  border-top:1px solid var(--line);padding-top:10px;text-decoration:none}
.raw:hover{color:var(--accent)}
.page-title{margin:0 0 4px;font-size:2rem;line-height:1.15;letter-spacing:-.02em}
.page-sub{margin:0 0 26px;color:var(--muted);font-size:14px}
.md h1,.md h2,.md h3,.md h4{line-height:1.25;letter-spacing:-.01em;scroll-margin-top:80px}
.md h1{font-size:1.6rem;margin:2.2em 0 .5em;padding-bottom:.3em;
  border-bottom:1px solid var(--line)}
.md h2{font-size:1.28rem;margin:2em 0 .5em;color:var(--accent)}
.md h3{font-size:1.05rem;margin:1.6em 0 .4em}
.md h4{font-size:.95rem;margin:1.3em 0 .3em;color:var(--muted);
  text-transform:uppercase;letter-spacing:.06em}
.md p{margin:.65em 0}
.md ul,.md ol{margin:.6em 0;padding-left:1.4em}
.md li{margin:.28em 0}
.md li>ul,.md li>ol{margin:.25em 0}
.md strong{color:var(--tx);font-weight:650}
.md code{font:13.5px var(--mono);background:var(--panel2);border:1px solid var(--line);
  border-radius:5px;padding:1px 5px;color:var(--accent)}
.md pre{background:var(--panel);border:1px solid var(--line);border-radius:10px;
  padding:14px 16px;overflow:auto;margin:1em 0}
.md pre code{background:none;border:0;padding:0;color:var(--tx);font-size:13px;
  white-space:pre}
.md blockquote{margin:1em 0;padding:.6em 16px;border-left:3px solid var(--accent);
  background:var(--panel);border-radius:0 8px 8px 0;color:var(--muted)}
.md blockquote p{margin:.3em 0}
.md hr{border:0;border-top:1px solid var(--line);margin:2em 0}
.tw{overflow-x:auto;margin:1em 0}
.md table{border-collapse:collapse;width:100%;font-size:14px}
.md th,.md td{border:1px solid var(--line);padding:8px 10px;text-align:left;
  vertical-align:top}
.md th{background:var(--panel2);font-weight:650;white-space:nowrap}
.md tbody tr:nth-child(even){background:var(--panel)}
.md img{max-width:100%;height:auto;border-radius:8px}
.md a{text-decoration:none;border-bottom:1px solid color-mix(in srgb,var(--accent) 45%,transparent)}
.md a:hover{border-bottom-color:var(--accent)}
footer{border-top:1px solid var(--line);padding:22px;text-align:center;
  color:var(--muted);font-size:12.5px}
/* index */
.hero{max-width:1180px;margin:0 auto;padding:56px 22px 10px}
.hero h1{margin:0 0 10px;font-size:2.4rem;letter-spacing:-.03em;line-height:1.1}
.hero p{margin:0;color:var(--muted);max-width:56ch}
.cards{max-width:1180px;margin:0 auto;padding:28px 22px 80px;display:grid;
  grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:16px}
.card{display:block;text-decoration:none;color:var(--tx);background:var(--panel);
  border:1px solid var(--line);border-radius:14px;padding:20px;position:relative;
  transition:transform .15s,border-color .15s,background .15s}
.card:hover{transform:translateY(-3px);border-color:var(--accent);background:var(--panel2)}
.card h2{margin:10px 0 6px;font-size:1.06rem;letter-spacing:-.01em}
.card p{margin:0;color:var(--muted);font-size:13.5px;line-height:1.5}
.badge{font:600 11px var(--mono);letter-spacing:.08em;color:var(--accent);
  border:1px solid var(--line);border-radius:999px;padding:3px 9px;
  background:var(--panel2)}
.go{display:block;margin-top:14px;font-size:13px;font-weight:600;color:var(--accent)}
"""


def main():
    if OUT.exists():
        import shutil
        shutil.rmtree(OUT)
    (OUT / "source").mkdir(parents=True)

    cards = []
    for slug_, src, title, sub, code, accent in PAGES:
        raw = (SRC / src).read_text(encoding="utf-8").replace("\ufffd", "-")
        (OUT / "source" / src).write_text(raw, encoding="utf-8")

        # The page shell already prints a curated <h1>; drop the markdown's own
        # leading H1 so the title is not printed twice.
        body_src = re.sub(r"\A(?:\s*\n)*#\s+[^\n]*\n", "", raw, count=1)

        headings = []
        body = render(body_src, headings)
        toc = "\n".join(
            '<a class="l%d" href="#%s">%s</a>' % (lvl, hid, html.escape(txt))
            for lvl, hid, txt in headings)
        (OUT / (slug_ + ".html")).write_text(SHELL.format(
            title=html.escape(title), sub=html.escape(sub), code=code,
            accent=accent, toc=toc or "<span></span>", src=src, body=body),
            encoding="utf-8")
        cards.append(CARD.format(slug=slug_, code=code, title=html.escape(title),
                                 sub=html.escape(sub), accent=accent))

    for slug_, src, title, sub, code, accent in HTML_PAGES:
        raw = (SRC / src).read_text(encoding="utf-8").replace("\ufffd", "-")
        (OUT / "source" / src).write_text(raw, encoding="utf-8")
        out = OUT / (slug_ + ".html")
        out.parent.mkdir(parents=True, exist_ok=True)
        nested = "/" in slug_
        out.write_text(wrap_html(raw, code, nested), encoding="utf-8")
        cards.append(CARD.format(slug=slug_, code=code, title=title,
                                 sub=html.escape(sub), accent=accent))

    (OUT / "index.html").write_text(INDEX.format(cards="\n".join(cards)), encoding="utf-8")
    (OUT / "styles.css").write_text(CSS, encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    print("built %d pages into %s" % (len(PAGES), OUT))


if __name__ == "__main__":
    main()
