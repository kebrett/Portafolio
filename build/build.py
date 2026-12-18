# -*- coding: utf-8 -*-
"""Genera el portafolio estático (ES e EN) a partir de content.py.

Uso:  python build.py
Salida: ../index.html, ../proyectos/*.html, ../en/index.html, ../en/projects/*.html
"""
import io
import os
import sys
from html import escape as e

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import ES, EN, LINKS, CASES  # noqa: E402
from diagrams import DIAGRAMS  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Crect width='64' height='64' rx='14' fill='%231f3a5f'/%3E"
           "%3Ctext x='32' y='44' font-family='Arial' font-weight='700' font-size='34' fill='white' text-anchor='middle'%3EKB%3C/text%3E%3C/svg%3E")

MASTER_CHIPS = {"es": ["inventario", "servicios", "nómina", "conciliación"],
                "en": ["inventory", "services", "payroll", "reconciliation"]}
PRINTITY_LINE = {"es": "USB · RED · COLA", "en": "USB · NETWORK · QUEUE"}


def path_for(lang, page):
    """Ruta relativa a ROOT de cada página."""
    if lang == "es":
        return "index.html" if page == "home" else f"proyectos/{page}.html"
    return "en/index.html" if page == "home" else f"en/projects/{page}.html"


def prefix_for(rel):
    depth = rel.count("/")
    return "../" * depth


def rel_link(src, dst):
    return prefix_for(src) + dst


def visual(slug, lang, word=None, pre=""):
    if word is None:
        word = {"fudflow": "Fudflow", "printity": "Printity", "master": "Master", "tsa": "TSA"}[slug]
    w = f'<span class="visual-word">{e(word)}</span>' if word else ""
    if slug == "fudflow":
        inner = w + f'<img class="apolo" src="{pre}assets/img/apolo.png" alt="" width="280" height="261">'
    elif slug == "printity":
        inner = (f'<div class="ticket"><b>PRINTITY</b><hr>ESC/POS<br>{PRINTITY_LINE[lang]}<hr>'
                 f'Fudflow → Rust → ticket</div>')
    elif slug == "master":
        chips = "".join(f"<span>{e(c)}</span>" for c in MASTER_CHIPS[lang])
        inner = f'<div class="chips">{chips}</div>{w}'
    else:
        inner = f'<div class="court"></div>{w}'
    return f'<div class="visual v-{slug}" aria-hidden="true">{inner}</div>'


def head(L, rel, title, description, theme=""):
    pre = prefix_for(rel)
    page = "home" if rel.endswith("index.html") else os.path.splitext(os.path.basename(rel))[0]
    es_rel, en_rel = path_for("es", page), path_for("en", page)
    return f"""<!doctype html>
<html lang="{L['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{pre}assets/img/kevin.jpg">
<link rel="alternate" hreflang="es" href="{rel_link(rel, es_rel)}">
<link rel="alternate" hreflang="en" href="{rel_link(rel, en_rel)}">
<link rel="icon" href="{FAVICON}">
<link rel="stylesheet" href="{pre}assets/css/site.css">
</head>
<body class="{theme}">
<a class="skip" href="#main">{e(L['skip'])}</a>
"""


def header(L, rel):
    page = "home" if rel.endswith("index.html") else os.path.splitext(os.path.basename(rel))[0]
    home = rel_link(rel, path_for(L["lang"], "home"))
    other = rel_link(rel, path_for(L["other"], page))
    nav = "".join(f'<a href="{home}{h}">{e(t)}</a>' for h, t in L["nav"])
    return f"""<header class="site-header"><div class="wrap">
<a class="brand" href="{home}">Kevin Begambre</a>
<nav class="nav" aria-label="{'Principal' if L['lang']=='es' else 'Main'}">{nav}</nav>
<a class="lang" href="{other}" hreflang="{L['other']}" lang="{L['other']}" title="{e(L['other_title'])}">{L['other_label']}</a>
</div></header>
"""


def footer(L):
    return f"""<footer class="site-footer"><div class="wrap">{e(L['footer'])}</div></footer>
</body>
</html>
"""


def contact_block(L, rel):
    c = L["contact"]
    pre = prefix_for(rel)
    cv_label, cv_path = c["cv"]
    cv_href = pre + "cv/" + os.path.basename(cv_path)
    items = [
        (c["email"], LINKS["email"], "mailto:" + LINKS["email"]),
        (c["phone"], LINKS["phone_display"], LINKS["phone_tel"]),
        (c["whatsapp"], LINKS["phone_display"], LINKS["whatsapp"]),
        (c["linkedin"], "kevin-leonardo-begambre-blanco", LINKS["linkedin"]),
        (c["github"], "github.com/kebrett", LINKS["github"]),
    ]
    lis = "".join(
        f'<li><a href="{e(h)}"{" target=\"_blank\" rel=\"noopener\"" if h.startswith("http") else ""}><small>{e(k)}</small>{e(v)}</a></li>'
        for k, v, h in items)
    sid = "contacto" if L["lang"] == "es" else "contact"
    return f"""<section class="section" id="{sid}"><div class="wrap"><div class="contact">
<h2>{e(c['title'])}</h2>
<p>{e(c['text'])}</p>
<ul class="contact-list">{lis}</ul>
<a class="btn" href="{cv_href}" download>{e(cv_label)}</a>
</div></div></section>
"""


def build_home(L):
    rel = path_for(L["lang"], "home")
    pre = prefix_for(rel)
    h = L["hero"]
    out = [head(L, rel, L["title"], L["description"]), header(L, rel), '<main id="main">']
    facts = "".join(f'<div class="fact"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in L["facts"])
    out.append(f"""<section class="hero"><div class="wrap">
<div class="hero-grid"><div>
<p class="eyebrow">{e(h['eyebrow'])}</p>
<h1>{e(h['h1'])}</h1>
<p class="lead">{e(h['lead'])}</p>
<div class="hero-cta"><a class="btn btn-primary" href="{h['cta_primary'][0]}">{e(h['cta_primary'][1])}</a>
<a class="btn btn-ghost" href="{h['cta_secondary'][0]}">{e(h['cta_secondary'][1])}</a></div>
<p class="availability">{e(h['availability'])}</p>
</div>
<img class="portrait" src="{pre}assets/img/kevin.jpg" alt="{e(h['photo_alt'])}" width="480" height="480">
</div>
<div class="facts">{facts}</div>
</div></section>
""")
    # proyectos
    P = L["projects"]
    pid = "proyectos" if L["lang"] == "es" else "projects"
    cards = []
    for slug in CASES:
        c = P["cards"][slug]
        href = rel_link(rel, path_for(L["lang"], slug))
        tags = "".join(f"<li>{e(t)}</li>" for t in c["tags"])
        clients = f'<p class="clients">{e(c["clients"])}</p>' if c.get("clients") else ""
        feat = " card--feature" if slug == "fudflow" else ""
        cards.append(f"""<a class="card theme-{slug}{feat}" href="{href}">
{visual(slug, L['lang'], c['title'] if slug == 'fudflow' or slug == 'printity' else None, pre)}
<div class="card-body"><span class="kicker">{e(c['kicker'])}</span><h3>{e(c['title'])}</h3>
<p>{e(c['text'])}</p>{clients}<ul class="tags">{tags}</ul><span class="more">{e(P['read'])} →</span></div></a>""")
    out.append(f"""<section class="section" id="{pid}"><div class="wrap">
<div class="section-head"><h2>{e(P['title'])}</h2><p>{e(P['intro'])}</p></div>
<div class="cards">{''.join(cards)}</div></div></section>
""")
    # reels
    R = L["reels"]
    reels = []
    for i, (fn, title, dur, text) in enumerate(R["items"]):
        top = " reel--top" if i == 0 else ""
        reels.append(f"""<figure class="reel{top}">
<video controls preload="none" playsinline poster="{pre}media/{fn}.jpg" width="720" height="1280">
<source src="{pre}media/{fn}.mp4" type="video/mp4">{e(R['no_video'])}</video>
<figcaption><h3>{e(title)} <span class="dur">· {dur}</span></h3><p>{e(text)}</p></figcaption></figure>""")
    out.append(f"""<section class="section" id="videos"><div class="wrap">
<div class="section-head"><h2>{e(R['title'])}</h2><p>{e(R['intro'])}</p></div>
<div class="reels">{''.join(reels)}</div>
<p style="margin-top:22px"><a href="{R['follow'][1]}" target="_blank" rel="noopener">{e(R['follow'][0])} →</a></p>
</div></section>
""")
    # cómo trabajo
    Hw = L["how"]
    hid = "como-trabajo" if L["lang"] == "es" else "how-i-work"
    steps = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in Hw["steps"])
    out.append(f"""<section class="section" id="{hid}"><div class="wrap">
<div class="section-head"><h2>{e(Hw['title'])}</h2></div>
<ol class="steps">{steps}</ol>
<div class="note"><h3>{e(Hw['ai_title'])}</h3><p>{e(Hw['ai'])}</p></div>
</div></section>
""")
    # herramientas
    S = L["stack"]
    groups = "".join(f"<div><h3>{e(g)}</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in items)}</ul></div>" for g, items in S["groups"])
    out.append(f"""<section class="section"><div class="wrap">
<div class="section-head"><h2>{e(S['title'])}</h2></div>
<div class="stack">{groups}</div></div></section>
""")
    # formación
    Ed = L["edu"]
    out.append(f"""<section class="section"><div class="wrap">
<div class="section-head"><h2>{e(Ed['title'])}</h2></div>
<div class="edu"><div><b>{e(Ed['degree'])}</b><span class="muted">{e(Ed['years'])}</span></div>
<div><p>{e(Ed['text'])}</p><p class="muted">{e(Ed['langs'])}</p></div></div>
</div></section>
""")
    out.append(contact_block(L, rel))
    out.append("</main>")
    out.append(footer(L))
    return rel, "".join(out)


def build_case(L, slug):
    rel = path_for(L["lang"], slug)
    C = L["cases"][slug]
    U = L["case_ui"]
    home = rel_link(rel, path_for(L["lang"], "home"))
    out = [head(L, rel, f"{C['title']} · {U['eyebrow']} · Kevin Begambre", C["tagline"], theme=f"theme-{slug}"),
           header(L, rel), '<main id="main">']
    meta = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in C["meta"])
    if C["links"]:
        links = "".join(f'<a class="btn btn-ghost" href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>' for t, u in C["links"])
    elif C.get("links_note"):
        links = f'<span class="muted">{e(C["links_note"])}</span>'
    else:
        links = f'<span class="muted">{e(U["no_links"])}</span>'
    out.append(f"""<section class="case-hero"><div class="wrap">
<a class="back" href="{home}">← {e(U['back'])}</a>
{visual(slug, L['lang'], '', prefix_for(rel))}
<p class="eyebrow">{e(U['eyebrow'])}</p>
<h1>{e(C['title'])}</h1>
<p class="tagline">{e(C['tagline'])}</p>
<p class="prose">{e(C['summary'])}</p>
<dl class="meta">{meta}</dl>
<div class="links">{links}</div>
</div></section>
""")
    prob = "".join(f"<p>{e(p)}</p>" for p in C["problem"])
    out.append(f'<section class="section"><div class="wrap"><h2>{e(U["problem"])}</h2><div class="prose">{prob}</div></div></section>')
    feats = "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in C["built"])
    out.append(f'<section class="section"><div class="wrap"><h2>{e(U["built"])}</h2><ul class="features">{feats}</ul></div></section>')
    if C.get("screens"):
        pre = prefix_for(rel)
        shots = "".join(
            f'<figure class="shot shot--{k}"><img src="{pre}assets/img/{slug}/{f}" alt="{e(t)}" loading="lazy">'
            f'<figcaption>{e(t)}</figcaption></figure>' for f, t, k in C["screens"])
        out.append(f"""<section class="section"><div class="wrap"><h2>{e(U['screens'])}</h2>
<p class="muted shots-note">{e(U['screens_note'])}</p>
<div class="shots">{shots}</div></div></section>""")
    svg = DIAGRAMS[slug](L["lang"])
    out.append(f"""<section class="section"><div class="wrap"><h2>{e(U['architecture'])}</h2>
<figure class="figure"><div class="figure-scroll">{svg}</div><figcaption>{e(C['diagram_caption'])}</figcaption></figure>
</div></section>""")
    decs = "".join(f'<li><div class="ch"><small>{e(U["challenge"])}</small><p>{e(a)}</p></div>'
                   f'<div class="de"><small>{e(U["decision"])}</small><p>{e(b)}</p></div></li>' for a, b in C["decisions"])
    out.append(f'<section class="section"><div class="wrap"><h2>{e(U["decisions"])}</h2><ol class="decisions">{decs}</ol></div></section>')
    res = "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in C["results"])
    honest = (f'<div class="honest"><h3>{e(U["honest"])}</h3><p>{e(C["honest"])}</p></div>' if C.get("honest") else "")
    out.append(f"""<section class="section"><div class="wrap"><h2>{e(U['results'])}</h2>
<div class="results">{res}</div><p class="prose">{e(C['results_text'])}</p>{honest}</div></section>""")
    nxt = CASES[(CASES.index(slug) + 1) % len(CASES)]
    nxt_href = rel_link(rel, path_for(L["lang"], nxt))
    out.append(f"""<section class="section"><div class="wrap next">
<a href="{home}">← {e(U['back'])}</a>
<a class="btn btn-primary" href="{nxt_href}">{e(U['next'])}: {e(L['cases'][nxt]['title'])} →</a>
</div></section>""")
    out.append(contact_block(L, rel))
    out.append("</main>")
    out.append(footer(L))
    return rel, "".join(out)


def write(rel, html):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with io.open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("ok", rel)


if __name__ == "__main__":
    for L in (ES, EN):
        write(*build_home(L))
        for slug in CASES:
            write(*build_case(L, slug))
