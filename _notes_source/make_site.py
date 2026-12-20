#!/usr/bin/env python3
"""Makes the website (GitHub Pages) from the notes PDFs, so anyone can read the
notes in a browser: no GitHub account, no app.

It writes, in the repository root:
  index.html                  home page: one card per PDF
  notes/style.css             the look of all pages
  notes/<slug>.html           reading page: the PDF's pages one under the other;
                              the contents list inside the PDF stays clickable
  notes/img/<slug>/pNN.webp   one picture per page (white margins cut off)

Usage:
  python3 make_site.py                    redraw the pictures of every PDF
  python3 make_site.py 05_curve_fitting   redraw only these (names as in build.sh);
                                          the others are redrawn only if their page
                                          count changed
All HTML is rewritten every time. build.sh runs this after building the PDFs.
Needs PyMuPDF (import pymupdf) and Pillow with WebP support.
"""
import html
import sys
from pathlib import Path

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "notes"
WIDTH = 1400   # picture width in pixels: sharp on phones, small enough to load fast
QUALITY = 75   # WebP quality
# The part of every A4 page (595 x 842 pt) that is kept. The notes have 2 cm margins
# (math373notes.sty); this keeps about 0.3 cm of white around the printed area.
CLIP = pymupdf.Rect(40, 48, 555.28, 794)

# (name in build.sh, slug, PDF, topic number or None, title, description, final focus)
DOCS = [
    ("01_nonlinear_equations", "01-nonlinear-equations",
     "01_Nonlinear_Equations/01_Nonlinear_Equations_Lecture_Notes.pdf", 1,
     "Nonlinear equations f(x) = 0",
     "Locating roots, bisection, false position, fixed point, Newton, secant.", False),
    ("02_nonlinear_systems", "02-nonlinear-systems",
     "02_Nonlinear_Systems/02_Nonlinear_Systems_Lecture_Notes.pdf", 2,
     "Nonlinear systems",
     "Fixed point (α, β, γ, δ) and Newton’s method for two equations.", False),
    ("03_linear_systems", "03-linear-systems",
     "03_Linear_Systems/03_Linear_Systems_Lecture_Notes.pdf", 3,
     "Linear systems Ax = b",
     "LU (Crout, Doolittle), Cholesky, Jacobi, Gauss–Seidel.", False),
    ("04_interpolation", "04-interpolation",
     "04_Interpolation/04_Interpolation_Lecture_Notes.pdf", 4,
     "Interpolation",
     "Lagrange polynomial and its error, Newton’s divided differences.", False),
    ("05_curve_fitting", "05-curve-fitting",
     "05_Curve_Fitting/05_Curve_Fitting_Lecture_Notes.pdf", 5,
     "Curve fitting",
     "Least-squares line and parabola, power fit, data linearization, the error E₂.", True),
    ("06_numerical_differentiation", "06-numerical-differentiation",
     "06_Numerical_Differentiation/06_Numerical_Differentiation_Lecture_Notes.pdf", 6,
     "Numerical differentiation",
     "Difference formulas from Taylor series, truncation and rounding error, the best step size h.", True),
    ("07_numerical_integration", "07-numerical-integration",
     "07_Numerical_Integration/07_Numerical_Integration_Lecture_Notes.pdf", 7,
     "Numerical integration",
     "Trapezoidal rule, Simpson ⅓ and ⅜, composite rules, choosing M and h for a given error.", True),
    ("08_initial_value_problems", "08-initial-value-problems",
     "08_Initial_Value_Problems/08_Initial_Value_Problems_Lecture_Notes.pdf", 8,
     "Initial value problems",
     "Euler, Heun, Runge–Kutta 4. RK2 is excluded this year.", True),
    ("simple_formulas", "simple-formulas",
     "00_Course_Info/Simple_Formulas.pdf", None,
     "Simple formulas",
     "Every method of all eight topics as one formula. A wavy line names each important part, "
     "and Err: marks the error formula. Each formula has one example with its answer.", False),
    ("calculator_steps", "calculator-steps",
     "00_Course_Info/Calculator_Steps.pdf", None,
     "Calculator steps",
     "Every method as short lines for a calculator with the memories A–F, x, y, z "
     "(Casio fx-991CW / fx-570CW): what to type, where to store it, and what the screen should show.", False),
]

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Crect width='64' height='64' rx='14' fill='%2314365d'/%3E"
           "%3Ctext x='32' y='47' font-size='40' text-anchor='middle' fill='white' "
           "font-family='Georgia,serif' font-style='italic'%3E%E2%88%AB%3C/text%3E%3C/svg%3E")

CSS = """\
:root {
  --bg: #f5f7fa; --card: #ffffff; --ink: #1b2430; --muted: #556270; --line: #dbe2ea;
  --navy: #14365d; --link: #1f5fa8; --btn: #14365d; --soft: #eef3f9;
  --magenta: #a8186f; --teal: #00798c; --gold: #8c6a00;
  --paper: 0 1px 3px rgba(20,40,70,.14), 0 6px 16px rgba(20,40,70,.08);
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #0e151d; --card: #16202b; --ink: #e6edf3; --muted: #a3b3c2; --line: #2a3747;
    --navy: #0b2440; --link: #8cc4ff; --btn: #2f6db3; --soft: #1b2733;
    --magenta: #f28cc6; --teal: #63cddb; --gold: #e4c35b;
    --paper: 0 0 0 1px #2a3747;
  }
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink);
       font: 16px/1.55 system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; }
a { color: var(--link); }
:focus-visible { outline: 3px solid var(--teal); outline-offset: 2px; }
.wrap { max-width: 1080px; margin: 0 auto; padding: 0 20px; }

/* home page */
.top { background: var(--navy); color: #fff; padding: 34px 0 28px; }
.top .course { margin: 0; font-size: .95rem; opacity: .85; letter-spacing: .02em; }
.top h1 { margin: 6px 0 8px; font-size: clamp(1.8rem, 5vw, 2.6rem); line-height: 1.15; }
.top p { margin: 0; max-width: 44em; opacity: .92; }
.tag { display: inline-block; margin-top: 14px; padding: 3px 10px; border: 1px solid rgba(255,255,255,.5);
       border-radius: 999px; font-size: .82rem; }
main.wrap { padding-top: 26px; padding-bottom: 8px; }
section { margin: 0 0 34px; }
h2 { font-size: 1.35rem; margin: 0 0 14px; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(290px, 1fr)); gap: 14px; }
.card { display: flex; flex-direction: column; gap: 6px; background: var(--card); color: inherit;
        text-decoration: none; border: 1px solid var(--line); border-radius: 12px; padding: 16px 18px; }
.card:hover { border-color: var(--link); }
.card .head { display: flex; align-items: center; gap: 10px; }
.num { flex: none; width: 2rem; height: 2rem; border-radius: 50%; background: var(--soft);
       display: inline-flex; align-items: center; justify-content: center; font-weight: 700; }
.card h3 { margin: 0; font-size: 1.08rem; line-height: 1.3; }
.card p { margin: 0; color: var(--muted); font-size: .95rem; }
.card .foot { margin-top: auto; padding-top: 8px; display: flex; align-items: center; gap: 10px;
              font-size: .9rem; color: var(--muted); }
.card .read { margin-left: auto; background: var(--btn); color: #fff; font-weight: 600;
              padding: 6px 14px; border-radius: 8px; }
.card.formulas { border-top: 4px solid var(--magenta); }
.card.calc { border-top: 4px solid var(--teal); }
.final { font-size: .75rem; font-weight: 700; color: var(--gold); border: 1px solid currentColor;
         border-radius: 999px; padding: 1px 8px; margin-left: auto; white-space: nowrap; }
.box { background: var(--card); border: 1px solid var(--line); border-radius: 10px; padding: 16px 22px; }
.box.tips { border-left: 5px solid var(--gold); }
.box ol, .box ul { margin: 6px 0 0; padding-left: 1.3em; }
.box li { margin: 5px 0; }
.box h2 { margin-bottom: 8px; }
.note { color: var(--muted); font-size: .92rem; }
.countdown { font-weight: 600; }
footer { border-top: 1px solid var(--line); padding: 18px 0 34px; color: var(--muted); font-size: .9rem; }
footer p { margin: 6px 0; }

/* reading pages */
.bar { position: sticky; top: 0; z-index: 10; background: var(--navy); color: #fff;
       box-shadow: 0 2px 8px rgba(0,0,0,.18); }
.bar .wrap { max-width: 980px; height: 52px; display: flex; align-items: center; gap: 8px; padding: 0 12px; }
.bar a { color: #fff; text-decoration: none; white-space: nowrap; }
.bar .back { font-weight: 600; padding: 5px 4px; }
.bar .title { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
              font-size: .95rem; opacity: .9; }
.bar .btn { padding: 5px 11px; border-radius: 8px; font-size: .9rem; font-weight: 600;
            background: rgba(255,255,255,.14); border: 1px solid rgba(255,255,255,.35); }
.bar .btn:hover { background: rgba(255,255,255,.24); }
.intro { max-width: 980px; margin: 0 auto; padding: 18px 20px 4px; }
.intro h1 { font-size: 1.45rem; margin: 0 0 4px; line-height: 1.25; }
.intro p { margin: 0; color: var(--muted); font-size: .93rem; }
.pages { max-width: 980px; margin: 0 auto; padding: 12px 12px 8px; display: flex; flex-direction: column; gap: 16px; }
.pg { position: relative; background: #fff; box-shadow: var(--paper); border-radius: 3px; overflow: hidden;
      scroll-margin-top: 60px; }
.pg img { display: block; width: 100%; height: auto; }
.pg a { position: absolute; display: block; border-radius: 3px; }
.pg a:hover { background: rgba(31,95,168,.12); }
.pg .t { position: absolute; left: 0; width: 1px; height: 1px; scroll-margin-top: 60px; }
.pn { max-width: 980px; margin: 0 auto; padding: 14px 12px 44px; display: flex; flex-wrap: wrap; gap: 10px;
      justify-content: space-between; }
.pn a { flex: 1 1 200px; background: var(--card); border: 1px solid var(--line); border-radius: 10px;
        padding: 10px 14px; text-decoration: none; font-weight: 600; }
.pn a:hover { border-color: var(--link); }
.pn .next { text-align: right; }
.pn small { display: block; font-weight: 400; color: var(--muted); }
@media (max-width: 600px) {
  .pages { padding: 8px 6px; gap: 10px; }
}
@media (max-width: 480px) {
  .bar .title { display: none; }
  .bar .back { margin-right: auto; }
}
"""

e = html.escape


def head(title, description, css_href):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:type" content="website">
<link rel="icon" href="{FAVICON}">
<link rel="stylesheet" href="{css_href}">
</head>
"""


def short_name(doc):
    num, title = doc[3], doc[4]
    return f"{num} · {title}" if num else title


def long_name(doc):
    num, title = doc[3], doc[4]
    return f"Topic {num} · {title}" if num else f"{title} (all topics)"


def outside_clip(page):
    """True if something is printed outside CLIP (it would be cut off)."""
    z = 0.5
    pix = page.get_pixmap(matrix=pymupdf.Matrix(z, z), colorspace=pymupdf.csGRAY, alpha=False)
    img = Image.frombytes("L", (pix.width, pix.height), pix.samples)
    box = img.point(lambda v: 255 if v < 245 else 0).getbbox()
    if not box:
        return False
    x0, y0, x1, y1 = (v / z for v in box)
    return x0 < CLIP.x0 or y0 < CLIP.y0 or x1 > CLIP.x1 or y1 > CLIP.y1


def render(pdf, slug):
    folder = OUT / "img" / slug
    folder.mkdir(parents=True, exist_ok=True)
    for old in folder.glob("p*.webp"):
        old.unlink()
    zoom = WIDTH / CLIP.width
    for i, page in enumerate(pdf):
        if outside_clip(page):
            print(f"  warning: {slug} page {i + 1} prints outside the kept area; widen CLIP in make_site.py")
        pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=CLIP, alpha=False)
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        img.save(folder / f"p{i + 1:02d}.webp", "WEBP", quality=QUALITY, method=6)


def pct(v):
    return f"{max(0.0, min(100.0, v)):.2f}%"


def page_links(pdf):
    """Clickable areas and jump targets for every page, from the PDF's own links."""
    links = [[] for _ in pdf]
    targets = [dict() for _ in pdf]
    for i, page in enumerate(pdf):
        for link in page.get_links():
            r = link["from"]
            if link["kind"] == pymupdf.LINK_URI and link.get("uri"):
                href, ext = link["uri"], True
            elif link["kind"] in (pymupdf.LINK_GOTO, pymupdf.LINK_NAMED) and 0 <= link.get("page", -1) < len(pdf):
                tp = link["page"]
                href, ext = f"#p{tp + 1}", False
                to = link.get("to")
                height = pdf[tp].rect.height
                if to is not None and 0 < height - to.y < height:   # 'to' counts from the page bottom
                    y = (height - to.y - CLIP.y0) / CLIP.height * 100 - 0.6
                    y = max(0.0, min(100.0, y))
                    tid = f"p{tp + 1}-{round(y * 10)}"
                    targets[tp][tid] = y
                    href = "#" + tid
            else:
                continue
            label = " ".join(page.get_textbox(r).split()) or "link"
            pad = 2  # pt, a slightly bigger area is easier to tap
            style = (f"left:{pct((r.x0 - pad - CLIP.x0) / CLIP.width * 100)};"
                     f"top:{pct((r.y0 - pad - CLIP.y0) / CLIP.height * 100)};"
                     f"width:{pct((r.width + 2 * pad) / CLIP.width * 100)};"
                     f"height:{pct((r.height + 2 * pad) / CLIP.height * 100)}")
            links[i].append((href, ext, style, label))
    return links, targets


def reader_html(doc, n_pages, size, links, targets, prev_doc, next_doc):
    name, slug, pdf_path = doc[0], doc[1], doc[2]
    w, h = size
    out = [head(f"{long_name(doc)} – MATH373 notes",
                f"MATH373 Numerical Analysis study notes: {doc[4]}. {doc[5]}", "style.css")]
    out.append(f"""<body>
<header class="bar"><div class="wrap">
  <a class="back" href="../index.html">‹ All notes</a>
  <span class="title">{e(short_name(doc))}</span>
  <a class="btn" href="#p1">Contents</a>
  <a class="btn" href="../{e(pdf_path)}" download>PDF</a>
</div></header>
<div class="intro">
  <h1>{e(long_name(doc))}</h1>
  <p>{n_pages} pages. Tap a line in the contents to jump there. On a phone, turn it sideways or pinch to zoom.
     The PDF button saves the notes.</p>
</div>
<main class="pages">
""")
    for i in range(n_pages):
        lazy = "" if i < 2 else ' loading="lazy"'
        parts = [f'<div class="pg" id="p{i + 1}">'
                 f'<img src="img/{slug}/p{i + 1:02d}.webp" width="{w}" height="{h}" '
                 f'alt="Page {i + 1} of {n_pages}"{lazy} decoding="async">']
        for href, ext, style, label in links[i]:
            extra = ' target="_blank" rel="noopener"' if ext else ""
            parts.append(f'<a href="{e(href)}"{extra} style="{style}" aria-label="{e(label)}"></a>')
        for tid, y in sorted(targets[i].items(), key=lambda t: t[1]):
            parts.append(f'<span class="t" id="{tid}" style="top:{y:.2f}%"></span>')
        parts.append("</div>")
        out.append("  " + "".join(parts) + "\n")
    out.append("</main>\n<nav class=\"pn\">\n")
    if prev_doc:
        out.append(f'  <a href="{prev_doc[1]}.html"><small>‹ Previous</small>{e(short_name(prev_doc))}</a>\n')
    out.append('  <a href="../index.html"><small>Back to</small>All notes</a>\n')
    if next_doc:
        out.append(f'  <a class="next" href="{next_doc[1]}.html"><small>Next ›</small>{e(short_name(next_doc))}</a>\n')
    out.append("</nav>\n</body>\n</html>\n")
    return "".join(out)


def card(doc, n_pages):
    slug, num, title, desc, final = doc[1], doc[3], doc[4], doc[5], doc[6]
    kind = {"simple-formulas": " formulas", "calculator-steps": " calc"}.get(slug, "")
    badge = '<span class="final">final focus</span>' if final else ""
    number = f'<span class="num">{num}</span>' if num else ""
    return (f'      <a class="card{kind}" href="notes/{slug}.html">\n'
            f'        <div class="head">{number}<h3>{e(title)}</h3>{badge}</div>\n'
            f'        <p>{e(desc)}</p>\n'
            f'        <div class="foot"><span>{n_pages} pages</span><span class="read">Read</span></div>\n'
            f'      </a>\n')


def home_html(pages):
    topics = "".join(card(d, pages[d[1]]) for d in DOCS if d[3])
    sheets = "".join(card(d, pages[d[1]]) for d in DOCS if not d[3])
    return head("MATH373 Numerical Analysis – study notes",
                "Study notes for MATH373 Numerical Analysis for Engineers: every topic explained from zero, "
                "simple formulas, calculator steps and solved past exam questions. Read them in your browser.",
                "notes/style.css") + f"""<body>

<header class="top">
  <div class="wrap">
    <p class="course">MATH373 · Numerical Analysis for Engineers · 2026–27 Fall</p>
    <h1>Study notes</h1>
    <p>Every topic explained from zero, with simple formulas, calculator steps and solved past exam questions.
       Tap a topic to read it here. You don’t need an account or an app.</p>
    <span class="tag">Unofficial student notes, not an official course page</span>
  </div>
</header>

<main class="wrap">

  <section aria-labelledby="topics">
    <h2 id="topics">Topics</h2>
    <div class="grid">
{topics}    </div>
    <p class="note">“Final focus”: the 2024–25 final covered only Topics 5–8. Check this year’s announcement.</p>
  </section>

  <section aria-labelledby="sheets">
    <h2 id="sheets">All topics in one file</h2>
    <div class="grid">
{sheets}    </div>
  </section>

  <section aria-labelledby="how">
    <div class="box tips">
      <h2 id="how">How to study with these notes</h2>
      <ol>
        <li>Open a topic and read <strong>Section 0, “Start here”</strong> first: the idea with a picture,
            every symbol explained, and a tiny slow example.</li>
        <li>Then read <strong>“Simple formulas”</strong>: every method as one formula, with the important parts named.</li>
        <li>Practise the <strong>past exam questions</strong> near the end of each topic. They are solved step by step.</li>
      </ol>
    </div>
  </section>

  <section aria-labelledby="final">
    <div class="box">
      <h2 id="final">The final exam</h2>
      <p>4–12 January 2027<span class="countdown" id="countdown"></span></p>
      <p>Every past final we have asks one question of each of these kinds:</p>
      <ul>
        <li><strong>Curve fitting:</strong> linearize a curve, fit it, and calculate E₂(f). <span class="note">(Topic 5)</span></li>
        <li><strong>Differentiation:</strong> derive a formula with Taylor series, give its error, and find the best h. <span class="note">(Topic 6)</span></li>
        <li><strong>Integration:</strong> find M and h for a given error, then calculate the integral. <span class="note">(Topic 7)</span></li>
        <li><strong>Initial value problem:</strong> Heun (all three finals of 2021); practise RK4 too. <span class="note">(Topic 8)</span></li>
      </ul>
      <p>These past questions are solved step by step in the notes of each topic.</p>
    </div>
  </section>

</main>

<footer>
  <div class="wrap">
    <p>Unofficial study notes, written by a student from the course slides, the class boards and past exams.
       Every number was recalculated.</p>
  </div>
</footer>

<script>
  (function () {{
    var el = document.getElementById('countdown');
    var start = new Date(2027, 0, 4);                 // 4 January 2027
    var today = new Date(); today.setHours(0, 0, 0, 0);
    var days = Math.round((start - today) / 86400000);
    if (days > 1) el.textContent = ' · starts in ' + days + ' days';
    else if (days === 1) el.textContent = ' · starts tomorrow';
  }})();
</script>
</body>
</html>
"""


def main(names):
    known = {d[0] for d in DOCS}
    for n in names:
        if n not in known:
            sys.exit(f"unknown name {n!r}; use one of: {', '.join(sorted(known))}")
    OUT.mkdir(exist_ok=True)
    (OUT / "style.css").write_text(CSS, encoding="utf-8")
    pages = {}
    for k, doc in enumerate(DOCS):
        name, slug, pdf_path = doc[0], doc[1], doc[2]
        pdf = pymupdf.open(ROOT / pdf_path)
        n = pdf.page_count
        have = sorted((OUT / "img" / slug).glob("p*.webp"))
        if not names or name in names or len(have) != n:
            print(f"pictures: {slug} ({n} pages)")
            render(pdf, slug)
        with Image.open(OUT / "img" / slug / "p01.webp") as im:
            size = im.size
        links, targets = page_links(pdf)
        prev_doc = DOCS[k - 1] if k > 0 else None
        next_doc = DOCS[k + 1] if k + 1 < len(DOCS) else None
        (OUT / f"{slug}.html").write_text(
            reader_html(doc, n, size, links, targets, prev_doc, next_doc), encoding="utf-8")
        pages[slug] = n
    (ROOT / "index.html").write_text(home_html(pages), encoding="utf-8")
    print(f"website: index.html and notes/ ({sum(pages.values())} pages)")


if __name__ == "__main__":
    main(sys.argv[1:])
