"""Builds the Philosophical Thought site into ./docs (served by GitHub Pages) from content.py.

    python3 build.py

Edit content.py (text, links, videos, posters), never the generated HTML.
Look and layout rules are in STYLE.md; colours and fonts are in assets/style.css.
"""
import html, pathlib, shutil
from content import *

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "docs"   # GitHub Pages serves this folder
e = html.escape

VIDEO_PAGES = [
    ("videos-1-15.html", "Videos 1–15", 1, 15),
    ("videos-16-30.html", "Videos 16–30", 16, 30),
    ("videos-31.html", "Videos 31+", 31, 999),
]
NAV = [("index.html", "Home")] + [(f, l) for f, l, _, _ in VIDEO_PAGES] + [
    ("posters.html", "Posters & Documents")]

IMG_EXT = (".png", ".jpg", ".jpeg", ".webp")


def find_image(folder, stem):
    for ext in IMG_EXT:
        p = ROOT / "images" / folder / f"{stem}{ext}"
        if p.exists():
            return f"images/{folder}/{p.name}"
    return None


def yt_url(vid):
    return f"https://www.youtube.com/watch?v={vid}&list={PLAYLIST_ID}" if PLAYLIST_ID else f"https://www.youtube.com/watch?v={vid}"


def ext_link(url, label, cls="btn"):
    return f'<a class="{cls}" href="{e(url)}" target="_blank" rel="noopener">{label}</a>'


def subscribe_btn(cls="btn yt"):
    return ext_link(CHANNEL_URL, '<span class="yt-icon" aria-hidden="true"></span>The full playlist on YouTube', cls) if CHANNEL_URL else ""


def paragraphs(text):
    return "".join(f"<p>{e(p.strip())}</p>" for p in text.split("\n\n") if p.strip())


def page(fname, title, body, desc=TAG):
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{l}</a>' for h, l in NAV)
    full = SITE if fname == "index.html" else f"{title} · {SITE}"
    sub = f'<a class="nav-yt" href="{e(CHANNEL_URL)}" target="_blank" rel="noopener">YouTube playlist</a>' if CHANNEL_URL else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html"><span class="mark" aria-hidden="true">φ</span><span>{SITE}</span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav" aria-label="Menu"><span></span><span></span><span></span></button>
    <nav id="nav" class="nav">{nav}{sub}</nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap footer-inner">
    <div><span class="brand small"><span class="mark" aria-hidden="true">φ</span>{SITE}</span><p>{TAG}.</p>{subscribe_btn("btn yt small")}</div>
    <div class="muted">Website maintained by {AUTHOR}<br>{e(CONTACT)}<br>Last updated: {UPDATED}<br>{e(CREDITS)}</div>
  </div>
</footer>
<div class="modal" id="modal" hidden>
  <div class="modal-backdrop" data-close></div>
  <div class="modal-box" role="dialog" aria-modal="true" aria-label="Image viewer">
    <button class="modal-close" data-close aria-label="Close">×</button>
    <div class="modal-body"></div>
  </div>
</div>
<script src="assets/site.js"></script>
</body>
</html>
"""


def video_card(n, v):
    """Infographic first (full width); the video opens on YouTube so views count on the channel."""
    title, author, trad, desc, links = v
    info = find_image("infographics", f"{n:02d}")
    media = f"""<button class="info" data-img="{info}" data-cap="{e(title)}" aria-label="View the infographic for {e(title)} full size">
    <img loading="lazy" src="{info}" alt="Infographic: {e(title)}">
    <span class="zoom">View full size</span>
  </button>""" if info else ""
    watch = "".join(ext_link(yt_url(y), f'<span class="yt-icon" aria-hidden="true"></span>{"Watch the video summary on YouTube" if len(links) == 1 else "Watch the " + e(l.lower()) + " on YouTube"}', "btn yt")
                    for l, y in links)
    return f"""<article class="vcard{'' if info else ' no-info'}" id="v{n:02d}" data-trad="{e(trad)}" data-search="{e((title+' '+author+' '+trad+' '+desc).lower())}">
  {media}
  <div class="vbody">
    <div class="vmeta"><span class="num">{n:02d}</span><span class="tag">{e(trad)}</span></div>
    <h3>{e(title)}</h3>
    {f'<p class="by">by {e(author)}</p>' if author else ''}
    <div class="desc">{paragraphs(desc)}</div>
    <div class="actions">{watch}</div>
  </div>
</article>"""


def filters(items):
    trads = sorted({v[2] for v in items})
    chips = '<button class="filter on" data-f="all">All</button>' + "".join(
        f'<button class="filter" data-f="{e(t)}">{e(t)}</button>' for t in trads)
    return f"""<div class="toolbar">
  <div class="filters" role="group" aria-label="Filter by tradition">{chips}</div>
  <label class="search"><span class="sr">Search</span><input type="search" placeholder="Search titles, authors…" data-search-input></label>
</div>"""


def page_head(eyebrow, h1, lede, extra=""):
    return f"""<section class="page-head"><div class="wrap">
  <p class="eyebrow light">{eyebrow}</p>
  <h1>{h1}</h1>
  <p class="lede">{lede}</p>{extra}
</div></section>"""


def build_videos():
    for i, (fname, label, a, b) in enumerate(VIDEO_PAGES):
        items = [(n, v) for n, v in enumerate(VIDEOS, 1) if a <= n <= b]
        prev = VIDEO_PAGES[i - 1] if i else None
        nxt = VIDEO_PAGES[i + 1] if i + 1 < len(VIDEO_PAGES) else None
        pager = ('<nav class="pager">' + (f'<a href="{prev[0]}">← {prev[1]}</a>' if prev else '<span></span>')
                 + (f'<a href="{nxt[0]}">{nxt[1]} →</a>' if nxt else '<span></span>') + '</nav>')
        cta = f'<div class="hero-cta">{subscribe_btn()}</div>' if CHANNEL_URL else ""
        body = page_head("Video summaries", label,
                         e(VIDEOS_INTRO), cta) + f"""
<section class="wrap section">
{filters([v for _, v in items])}
<div class="vlist">
{''.join(video_card(n, v) for n, v in items)}
</div>
<p class="empty" hidden>No videos match your search.</p>
{pager}
</section>"""
        (OUT / fname).write_text(page(fname, label, body))


def build_posters():
    cards = []
    for i, (t, size, d, links, img) in enumerate(POSTERS):
        img = img or find_image("posters", slug(t))
        soon = not links
        media = (f'<button class="info" data-img="{img}" data-cap="{e(t)}"><img src="{img}" alt="Preview of {e(t)}" loading="lazy"><span class="zoom">View full size</span></button>'
                 if img else f'<div class="poster-ph"><span>{e(t)}</span></div>')
        dl = "".join(f'<li><a href="{e(u)}"{" download" if u.endswith(".pptx") else " target=\"_blank\" rel=\"noopener\""}>{e(l)}</a><span>{e(note)}</span></li>' for l, note, u in links)
        cards.append(f"""<article class="poster{' soon' if soon else ''}" id="poster-{i+1}">
  <div class="poster-media">{media}</div>
  <div class="poster-body">
    <p class="eyebrow">{e(size)}</p>
    <h2>{e(t)}</h2>
    {paragraphs(d)}
    {f'<h4 class="dl-head">Download</h4><ul class="downloads">{dl}</ul>' if dl else '<span class="badge">Coming soon</span>'}
  </div>
</article>""")
    cc = []
    for t, sub, d, links in COLLECTIONS:
        lk = "".join(ext_link(u, f"{e(l)} ↗", "btn primary" if j == 0 else "btn") for j, (l, u) in enumerate(links))
        cc.append(f'<article class="ccard"><p class="eyebrow">{e(sub)}</p><h3>{e(t)}</h3>{paragraphs(d)}<div class="actions">{lk}</div></article>')
    courses = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)} ↗</a></li>' for t, u in COURSES)
    body = page_head("Posters & documents", "Posters, documents and video links",
                     "Large-format research posters, each available as a print-size file and as printable pages, plus video collections and courses.") + f"""
<section class="wrap section">
  <aside class="note"><strong>Special note.</strong> {e(POSTERS_NOTE)}</aside>
  <div class="posters">{''.join(cards)}</div>
</section>
<section class="wrap section" id="collections">
  <div class="sec-head"><h2>YouTube collections</h2></div>
  <div class="cgrid">{''.join(cc)}</div>
</section>
<section class="wrap section" id="courses">
  <div class="sec-head"><h2>{e(COURSES_TITLE)}</h2></div>
  <div class="ccard wide"><p>{e(COURSES_NOTE)}</p><ul class="courses">{courses}</ul></div>
</section>"""
    (OUT / "posters.html").write_text(page("posters.html", "Posters & Documents", body))


def intro_section():
    iv = INTRO_VIDEO
    if not iv:
        return ""
    yt = ext_link(yt_url(iv["youtube_id"]), '<span class="yt-icon" aria-hidden="true"></span>Watch on YouTube', "btn yt") if iv.get("youtube_id") else subscribe_btn()
    return f"""<section class="wrap section intro">
  <div class="intro-video">
    <video controls preload="metadata" playsinline poster="{e(iv['poster'])}">
      <source src="{e(iv['file'])}" type="video/mp4">
      Your browser can't play this video. <a href="{e(iv['file'])}">Download it</a>.
    </video>
  </div>
  <div class="intro-text">
    <p class="eyebrow">{e(iv['eyebrow'])}</p>
    <h2>{e(iv['title'])}</h2>
    <p>{e(iv['text'])}</p>
    <div class="actions">{yt}<a class="btn" href="videos-1-15.html">Browse the library</a></div>
  </div>
</section>"""


def build_home():
    trads = {v[2] for v in VIDEOS}
    latest = list(enumerate(VIDEOS, 1))[-3:][::-1]
    tiles = [(f, l, "") for f, l, _, _ in VIDEO_PAGES] + [
        ("posters.html", "Posters & Documents", "Posters on sacred history, scripture, burial customs, music and musical instruments, plus video collections and courses.")]
    tiles = [(f, l, d or ", ".join(v[0] for n, v in enumerate(VIDEOS, 1) if a <= n <= b)[:110] + "…")
             for (f, l, d), (a, b) in zip(tiles, [(p[2], p[3]) for p in VIDEO_PAGES] + [(0, -1)])]
    body = f"""<section class="hero"><div class="wrap hero-inner">
  <p class="eyebrow light">A library of ideas</p>
  <h1>Philosophical thought<br><em>from around the world</em></h1>
  <p class="lede">Infographics, video summaries and research posters on the great works of philosophy, religion, mysticism and political thought. {e(VIDEOS_INTRO)}</p>
  <div class="hero-cta"><a class="btn primary" href="videos-1-15.html">Browse the library</a>{subscribe_btn()}<a class="btn ghost" href="posters.html">See the posters</a></div>
  <dl class="stats"><div><dt>{len(VIDEOS)}</dt><dd>video summaries</dd></div><div><dt>{sum(1 for p in POSTERS if p[3])}</dt><dd>research posters</dd></div><div><dt>{len(trads)}</dt><dd>traditions</dd></div></dl>
</div></section>
{intro_section()}
<section class="wrap section">
  <div class="sec-head"><h2>Explore</h2></div>
  <div class="tiles">{''.join(f'<a class="tile" href="{h}"><h3>{t}</h3><p>{e(d)}</p><span class="arrow">→</span></a>' for h, t, d in tiles)}</div>
</section>
<section class="wrap section">
  <div class="sec-head"><h2>Latest additions</h2><a href="{VIDEO_PAGES[-1][0]}">All new videos →</a></div>
  <div class="vlist">{''.join(video_card(n, v) for n, v in latest)}</div>
</section>"""
    (OUT / "index.html").write_text(page("index.html", "Home", body))


def slug(s):
    return "-".join("".join(c.lower() if c.isalnum() else " " for c in s).split())


if __name__ == "__main__":
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "assets", OUT / "assets")
    shutil.copytree(ROOT / "images", OUT / "images")
    shutil.copytree(ROOT / "downloads", OUT / "downloads")   # files hosted on the site itself
    build_videos(); build_posters(); build_home()
    n_info = sum(1 for n in range(1, len(VIDEOS) + 1) if find_image("infographics", f"{n:02d}"))
    print(f"Built {OUT}: {len(VIDEOS)} videos ({n_info} with infographics), {len(POSTERS)} posters.")
