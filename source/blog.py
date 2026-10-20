"""Blog for logosdigitalagency.com (v1.7).

Michael writes posts at /admin (Sveltia CMS). Each post is a Markdown file in content/blog/.
build.py calls build(OUT, finish) to turn them into:
    blog/index.html          all posts, newest first (newest is featured)
    blog/<slug>.html         one page per post
    blog/feed.xml            RSS
    media/gen/...            card thumbnails + social share images (needs Pillow; skipped if missing)

Posts with `published: false` are skipped. SHOW_DRAFTS=1 includes them, marked "Draft" (for previews).
If nothing is published, no blog pages are built and no Blog links appear anywhere on the site.
"""
import os, re, html, json, datetime, hashlib
from urllib.parse import quote
import partials
from partials import SITE, ICONS, PHONE, PHONE_TEL, head, header, footer, closing, ld
CALL = f'<span class="nowrap">{PHONE}</span>'

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
POSTS_DIR = os.environ.get("POSTS_DIR") or os.path.join(ROOT, "content", "blog")
SHOW_DRAFTS = os.environ.get("SHOW_DRAFTS") == "1"
FILTERS_AT = 6          # topic filter chips appear once there are this many posts
WPM = 230               # reading speed for "x min read"

AUTHOR_NAME = "Michael Lopez"
AUTHOR_ROLE = "Founder, Logos Digital Agency"
AUTHOR_PHOTO = "assets/img/michael-lopez-square-400.webp"
AUTHOR_BIO = ("Michael is the founder of Logos Digital Agency. He runs SEO, content and Meta Ads for small "
              "businesses across New Jersey, and personally reviews every free audit.")

esc = lambda s: html.escape(str(s if s is not None else ""), quote=True)


# ---------------------------------------------------------------- loading
def _date(v):
    if v is None or v == "":
        return None
    if isinstance(v, datetime.datetime):
        return v.date()
    if isinstance(v, datetime.date):
        return v
    try:
        return datetime.date.fromisoformat(str(v).strip()[:10])
    except ValueError:
        return None


def nice_date(d):
    return f"{d:%B} {d.day}, {d.year}"


def _slugify(s):
    s = html.unescape(re.sub(r"<[^>]+>", "", s)).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:60].strip("-") or "section"


_MD = None
def _md():
    global _MD
    if _MD is None:
        from markdown_it import MarkdownIt
        _MD = MarkdownIt("commonmark", {"typographer": True, "html": True}).enable(
            ["table", "strikethrough", "replacements", "smartquotes"])
    return _MD


def _body(md_text):
    """Markdown → HTML, plus: one H1 per page, heading ids, figures, lazy images, scrollable tables."""
    h = _md().render(md_text or "")
    h = re.sub(r"<(/?)h1>", r"<\1h2>", h)                       # the post title is the only H1
    toc, seen = [], set()
    def hid(m):
        lvl, inner = m.group(1), m.group(2)
        base = _slugify(inner); i, n = base, 2
        while i in seen:
            i, n = f"{base}-{n}", n + 1
        seen.add(i)
        if lvl == "2":
            toc.append((i, html.unescape(re.sub(r"<[^>]+>", "", inner))))
        return f'<h{lvl} id="{i}">{inner}</h{lvl}>'
    h = re.sub(r"<h([23])>(.*?)</h\1>", hid, h, flags=re.S)
    def fig(m):
        img = m.group(1)
        cap = re.search(r'\stitle="([^"]*)"', img)
        img = re.sub(r'\stitle="[^"]*"', "", img)
        return f'<figure class="post-fig">{img}' + (f"<figcaption>{cap.group(1)}</figcaption>" if cap and cap.group(1) else "") + "</figure>"
    h = re.sub(r"<p>\s*(<img [^>]+>)\s*</p>", fig, h)
    h = re.sub(r"<img ", '<img loading="lazy" decoding="async" ', h)
    h = h.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    words = len(re.sub(r"<[^>]+>", " ", h).split())
    return h, toc, words


def smart(s):
    """Curly quotes/apostrophes for titles and summaries typed with straight ones."""
    s = re.sub(r"(\w)'(\w)", "\\1\u2019\\2", s)
    s = re.sub(r"(^|[\s(\[\u2014-])'", "\\1\u2018", s).replace("'", "\u2019")
    s = re.sub(r'(^|[\s(\[\u2014-])"', "\\1\u201c", s).replace('"', "\u201d")
    return s.replace(" -- ", " \u2014 ").replace("--", "\u2013")


class Post(dict):
    __getattr__ = dict.get


def load():
    """All posts that should be on the site, newest first."""
    if not os.path.isdir(POSTS_DIR):
        return []
    import yaml
    posts = []
    for fn in sorted(os.listdir(POSTS_DIR)):
        if not fn.endswith(".md") or fn.startswith((".", "_")):
            continue
        raw = open(os.path.join(POSTS_DIR, fn), encoding="utf-8").read().lstrip("﻿")
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", raw, re.S)
        meta, text = (yaml.safe_load(m.group(1)) or {}, m.group(2)) if m else ({}, raw)
        published = meta.get("published", True) is not False
        if not published and not SHOW_DRAFTS:
            continue
        slug = _slugify(fn[:-3])
        body, toc, words = _body(text)
        d = _date(meta.get("date")) or datetime.date.today()
        cover = (meta.get("cover") or "").strip() or None
        if cover and not cover.startswith(("http://", "https://", "/")):
            cover = "/" + cover
        posts.append(Post(
            slug=slug,
            url=f"blog/{slug}.html",
            abs_url=f"{SITE}/blog/{slug}.html",
            title=smart(str(meta.get("title") or slug.replace("-", " ").capitalize()).strip()),
            desc=smart(" ".join(str(meta.get("description") or "").split())),
            cat=str(meta.get("category") or "").strip(),
            query=" ".join(str(meta.get("query") or "").split()),
            date=d,
            updated=_date(meta.get("updated")),
            cover=cover,
            cover_alt=str(meta.get("cover_alt") or "").strip(),
            body=body, toc=toc, words=words,
            minutes=max(1, -(-words // WPM)),
            draft=not published,
        ))
    posts.sort(key=lambda p: (p.date, p.title), reverse=True)
    return posts


# ---------------------------------------------------------------- images (Pillow optional)
try:
    from PIL import Image, ImageDraw, ImageFont, ImageOps
except Exception:          # the site still builds without it; cards fall back to the originals
    Image = None


def _local(out, url):
    return os.path.join(out, url.lstrip("/")) if url and url.startswith("/") else None


def _size(out, url):
    p = _local(out, url)
    if Image is None or not p or not os.path.exists(p):
        return None
    try:
        with Image.open(p) as im:
            return im.size
    except Exception:
        return None


def _thumb(out, url, width=800):
    """Smaller copy of an uploaded cover for cards. Returns (url, (w, h)) or the original."""
    p = _local(out, url)
    if Image is None or not p or not os.path.exists(p):
        return url, _size(out, url)
    try:
        stem = os.path.splitext(os.path.basename(p))[0]
        tag = hashlib.md5(open(p, "rb").read()).hexdigest()[:8]
        rel = f"/media/gen/{stem}-{tag}-{width}.webp"
        dst = _local(out, rel)
        with Image.open(p) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            if im.width > width:
                im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
            if not os.path.exists(dst):
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                im.save(dst, "WEBP", quality=80, method=6)
            return rel, im.size
    except Exception:
        return url, _size(out, url)


ROADS = [
    "M-20 40 C 60 20 140 80 220 50 S 340 40 360 30|M60 -20 C 80 60 40 120 90 200|M-20 130 L 340 150|M250 -20 C 240 60 290 120 280 200",
    "M-20 120 C 70 140 150 60 230 90 S 330 140 360 120|M120 -20 C 110 60 160 120 140 200|M-20 30 L 340 50|M270 -20 L 300 200",
    "M-20 80 C 50 60 110 130 200 110 S 320 60 360 70|M40 -20 L 70 200|M190 -20 C 210 70 170 130 200 200|M-20 160 L 340 140",
]


def _roads_svg(seed, cls="pc-roads"):
    paths = ROADS[int(hashlib.md5(seed.encode()).hexdigest(), 16) % len(ROADS)].split("|")
    d = "".join(f'<path class="{"r1" if i == 0 else "r2"}" d="{p}"/>' for i, p in enumerate(paths))
    return f'<svg class="{cls}" viewBox="0 0 320 180" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{d}</svg>'


def _bezier_points(d, sx, sy):
    """Tiny parser for the M/C/S/L paths above → list of polylines (for Pillow)."""
    toks = re.findall(r"[MCSL]|-?\d+(?:\.\d+)?", d)
    pts, cur, i, cmd, last_ctrl = [], (0, 0), 0, None, None
    def cubic(p0, p1, p2, p3):
        return [((1-t)**3*p0[0] + 3*(1-t)**2*t*p1[0] + 3*(1-t)*t*t*p2[0] + t**3*p3[0],
                 (1-t)**3*p0[1] + 3*(1-t)**2*t*p1[1] + 3*(1-t)*t*t*p2[1] + t**3*p3[1]) for t in [k/24 for k in range(1, 25)]]
    while i < len(toks):
        if toks[i] in "MCSL":
            cmd = toks[i]; i += 1
        nums = lambda n: [float(x) for x in toks[i:i+n]]
        if cmd == "M":
            cur = tuple(nums(2)); i += 2; pts.append(cur)
        elif cmd == "L":
            cur = tuple(nums(2)); i += 2; pts.append(cur)
        elif cmd == "C":
            a = nums(6); i += 6
            p1, p2, p3 = (a[0], a[1]), (a[2], a[3]), (a[4], a[5])
            pts += cubic(cur, p1, p2, p3); last_ctrl, cur = p2, p3
        elif cmd == "S":
            a = nums(4); i += 4
            p1 = (2*cur[0]-last_ctrl[0], 2*cur[1]-last_ctrl[1]) if last_ctrl else cur
            p2, p3 = (a[0], a[1]), (a[2], a[3])
            pts += cubic(cur, p1, p2, p3); last_ctrl, cur = p2, p3
    return [(x * sx, y * sy) for x, y in pts]


def _font(name, size, wght=None, opsz=None):
    f = ImageFont.truetype(os.path.join(SRC, "fonts", name), size)
    if wght is not None:
        try:
            f.set_variation_by_axes([wght, opsz or 72])
        except Exception:
            pass
    return f


def _wrap(draw, text, font, width):
    words, lines, line = text.split(), [], ""
    for w in words:
        t = (line + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            line = t
        else:
            if line:
                lines.append(line)
            line = w
    if line:
        lines.append(line)
    return lines


def _og(out, p):
    """1200x630 share image for Facebook / LinkedIn / texts. Photo if there is one, else a branded card."""
    if Image is None:
        return None
    try:
        tag = hashlib.md5((p.title + p.cat + p.query + (p.cover or "")).encode()).hexdigest()[:8]
        cover_file = _local(out, p.cover) if p.cover else None
        if cover_file and os.path.exists(cover_file):
            rel = f"/media/gen/og-{p.slug}-{tag}.jpg"
            dst = _local(out, rel)
            if not os.path.exists(dst):
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                with Image.open(cover_file) as im:
                    im = ImageOps.fit(ImageOps.exif_transpose(im).convert("RGB"), (1200, 630), Image.LANCZOS)
                    im.save(dst, "JPEG", quality=85, optimize=True, progressive=True)
            return rel
        rel = f"/media/gen/og-{p.slug}-{tag}.png"
        dst = _local(out, rel)
        if os.path.exists(dst):
            return rel
        W, H = 1200, 630
        img = Image.new("RGB", (W, H), "#0f2440")
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        for i, d in enumerate(ROADS[int(hashlib.md5(p.slug.encode()).hexdigest(), 16) % len(ROADS)].split("|")):
            dl.line(_bezier_points(d, W / 320, H / 180), fill=(255, 255, 255, 14 if i == 0 else 10), width=44 if i == 0 else 16, joint="curve")
        img.paste(lay, (0, 0), lay)
        dr = ImageDraw.Draw(img)
        X = 80
        logo = Image.open(os.path.join(out, "assets/img/logo-lockup-light@2x.png")).convert("RGBA")
        lh = 50; logo = logo.resize((round(logo.width * lh / logo.height), lh), Image.LANCZOS)
        img.paste(logo, (X, 64), logo)
        if p.cat:
            fc = _font("IBMPlexSans-600.ttf", 24)
            tw = dr.textlength(p.cat, font=fc)
            dr.rounded_rectangle((W - X - tw - 36, 70, W - X, 70 + 42), radius=21, fill="#163258")
            dr.text((W - X - tw - 18, 91), p.cat, font=fc, fill="#9dbbe3", anchor="lm")
        y = 168
        if p.query:
            fq = _font("IBMPlexSans-500.ttf", 28)
            q = p.query
            while dr.textlength(q, font=fq) > 860 and len(q) > 4:
                q = q[:-2].rstrip() + "…" if not q.endswith("…") else q[:-3].rstrip() + "…"
            pw = min(W - 2 * X, int(dr.textlength(q, font=fq)) + 120)
            dr.rounded_rectangle((X, y, X + pw, y + 66), radius=33, fill="#ffffff")
            cx, cy = X + 38, y + 31
            dr.ellipse((cx - 11, cy - 11, cx + 9, cy + 9), outline="#4b5668", width=3)
            dr.line((cx + 7, cy + 7, cx + 16, cy + 16), fill="#4b5668", width=3)
            dr.text((X + 66, y + 33), q, font=fq, fill="#1a1c20", anchor="lm")
            tx = X + 66 + dr.textlength(q, font=fq) + 6
            dr.rectangle((tx, y + 18, tx + 3, y + 48), fill="#3167aa")
            y += 112
        else:
            y += 20
        size, room = 64, (H - 64 - 56 - 36) - y          # space above the byline
        while True:
            ft = _font("Newsreader-var.ttf", size, 500, 72)
            lines = _wrap(dr, p.title, ft, W - 2 * X)
            if (len(lines) <= 3 and len(lines) * size * 1.14 <= room) or size <= 40:
                break
            size -= 2
        lines = lines[:3]
        for ln in lines:
            dr.text((X, y), ln, font=ft, fill="#ffffff")
            y += int(size * 1.14)
        # byline
        ph = os.path.join(out, AUTHOR_PHOTO)
        by = H - 64 - 56
        if os.path.exists(ph):
            face = ImageOps.fit(Image.open(ph).convert("RGB"), (56, 56), Image.LANCZOS)
            mask = Image.new("L", (56, 56), 0); ImageDraw.Draw(mask).ellipse((0, 0, 55, 55), fill=255)
            img.paste(face, (X, by), mask)
        dr.text((X + 74, by + 4), AUTHOR_NAME, font=_font("IBMPlexSans-600.ttf", 24), fill="#ffffff")
        dr.text((X + 74, by + 34), AUTHOR_ROLE, font=_font("IBMPlexSans-500.ttf", 19), fill="#9dbbe3")
        fs = _font("IBMPlexSans-500.ttf", 22)
        dr.text((W - X, by + 28), "logosdigitalagency.com", font=fs, fill="#9dbbe3", anchor="rm")
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        img.save(dst, "PNG", optimize=True)
        return rel
    except Exception as e:
        print("  (share image skipped:", e, ")")
        return None


# ---------------------------------------------------------------- pieces
def _meta(p, draft_chip=True):
    bits = []
    if p.cat:
        bits.append(f'<span class="post-cat">{esc(p.cat)}</span>')
    bits.append(f"<span>{p.minutes} min read</span>")
    out = '<span class="dot" aria-hidden="true">·</span>'.join(bits)
    if draft_chip and p.draft:
        out += '<span class="draft-chip">Draft</span>'
    return f'<p class="post-meta">{out}</p>'


def cover(p, out, big=False):
    """Uploaded photo, or the branded card: navy map with the search this post answers."""
    if p.cover:
        src, dims = _thumb(out, p.cover, 1200 if big else 800)
        wh = f' width="{dims[0]}" height="{dims[1]}"' if dims else ""
        return f'<img class="pc-img" src="{esc(src)}" alt=""{wh} loading="lazy" decoding="async">'
    inner = (f'<span class="pc-srch">{ICONS["search"]}<span class="pc-q">{esc(p.query)}</span><i class="pc-caret"></i></span>'
             if p.query else f'<span class="pc-title">{esc(p.title)}</span>')
    cat = f'<span class="pc-cat">{esc(p.cat)}</span>' if p.cat else ""
    return f'<span class="pc-cover" aria-hidden="true">{_roads_svg(p.slug)}{cat}{inner}</span>'


def card(p, out, featured=False, extra_cls="", level=None):
    h = level or ("h2" if featured else "h3")
    cls = "post-card" + (" is-featured" if featured else "") + (f" {extra_cls}" if extra_cls else "")
    return f"""
<article class="{cls}" data-cat="{esc(_slugify(p.cat or 'other'))}">
  <div class="post-card-media">{cover(p, out, big=featured)}</div>
  <div class="post-card-body">
    {_meta(p)}
    <{h} class="post-card-title"><a href="{p.url}">{esc(p.title)}</a></{h}>
    <p class="post-card-desc">{esc(p.desc)}</p>
    <p class="post-card-foot"><time datetime="{p.date.isoformat()}">{nice_date(p.date)}</time><span class="post-card-more">Read the post {ICONS['arrow']}</span></p>
  </div>
</article>"""


def rows(posts, limit=3):
    """Compact list (home page, Content Marketing page): titles, no pictures."""
    items = "".join(f"""
    <li class="post-row">
      {_meta(p)}
      <h3 class="post-row-title"><a href="{p.url}">{esc(p.title)}</a></h3>
      <p class="post-row-desc">{esc(p.desc)}</p>
      <span class="post-row-arrow" aria-hidden="true">{ICONS['arrow']}</span>
    </li>""" for p in posts[:limit])
    return f'<ul class="post-rows">{items}\n    </ul>'


def strip(posts, heading, sub, extra_cls="", limit=3):
    """The 'From the blog' section used on other pages. Empty string if there are no posts."""
    if not posts:
        return ""
    return f"""
<section class="section blog-strip{(' ' + extra_cls) if extra_cls else ''}">
  <div class="wrap blog-strip-grid">
    <div class="section-head">
      <h2>{heading}</h2>
      <p>{sub}</p>
      <a class="link strip-all" href="blog/index.html">See all posts {ICONS['arrow']}</a>
    </div>
    {rows(posts, limit)}
  </div>
</section>
"""


def _share(p):
    u, t = quote(p.abs_url, safe=""), quote(p.title, safe="")
    return f"""
<div class="post-share">
  <span class="post-share-label">Share this post</span>
  <a class="share-btn" href="https://www.linkedin.com/sharing/share-offsite/?url={u}" target="_blank" rel="noopener">LinkedIn</a>
  <a class="share-btn" href="https://www.facebook.com/sharer/sharer.php?u={u}" target="_blank" rel="noopener">Facebook</a>
  <a class="share-btn" href="mailto:?subject={t}&amp;body={u}">Email</a>
  <button class="share-btn" type="button" data-copy-link="{esc(p.abs_url)}" hidden>Copy link</button>
</div>"""


def _author_box():
    return f"""
<aside class="author-box" aria-label="About the author">
  <img src="{AUTHOR_PHOTO}" width="96" height="96" alt="" loading="lazy" decoding="async">
  <div>
    <p class="author-name">Written by {AUTHOR_NAME}</p>
    <p>{AUTHOR_BIO}</p>
    <a class="link" href="about.html">More about Michael</a>
  </div>
</aside>"""


def _aside(p):
    toc = ""
    if len(p.toc) >= 3:
        items = "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in p.toc)
        toc = f'<nav class="toc" aria-label="In this post"><p class="toc-title">In this post</p><ol>{items}</ol></nav>'
    return f"""
  <aside class="post-aside">
    <div class="post-aside-inner">
      {toc}
      <div class="aside-cta">
        <p class="aside-cta-title">Free SEO audit</p>
        <p>See where your business shows up on Google, and the three fixes that matter most. Reviewed by Michael within 48 hours.</p>
        <a class="btn btn-cta" href="free-audit.html">Get my free audit</a>
      </div>
    </div>
  </aside>"""


# ---------------------------------------------------------------- pages
_KEEP = "<!--BLOG-BODY-->"


def relocate(h, prefix="../"):
    """Pages in /blog/ live one folder down: point every relative link up a level."""
    skip = ("http:", "https:", "mailto:", "tel:", "#", "data:", "//", "javascript:", "../")
    def fix(u):
        u = u.strip()
        if u.startswith(skip) or not u:
            return u
        return prefix + u.lstrip("/")
    h = re.sub(r'\b(href|src|action)="([^"]*)"', lambda m: f'{m.group(1)}="{fix(m.group(2))}"', h)
    h = re.sub(r'\bsrcset="([^"]*)"', lambda m: 'srcset="' + ", ".join(
        " ".join([fix(part.split()[0])] + part.split()[1:]) for part in m.group(1).split(",") if part.strip()) + '"', h)
    return h


def _post_ld(p, og):
    img = SITE + og if og else f"{SITE}/assets/img/og-image.png"
    return ld({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BlogPosting",
                "@id": p.abs_url + "#post",
                "headline": p.title,
                "description": p.desc,
                "image": [img],
                "datePublished": p.date.isoformat(),
                "dateModified": (p.updated or p.date).isoformat(),
                "wordCount": p.words,
                "articleSection": p.cat or None,
                "inLanguage": "en-US",
                "mainEntityOfPage": p.abs_url,
                "author": {"@type": "Person", "name": AUTHOR_NAME, "jobTitle": "Founder",
                           "url": f"{SITE}/about.html", "image": f"{SITE}/{AUTHOR_PHOTO}",
                           "worksFor": {"@id": SITE + "/#org"}},
                "publisher": {"@type": "Organization", "@id": SITE + "/#org", "name": "Logos Digital Agency",
                              "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/img/icon-512.png"}},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                    {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"},
                    {"@type": "ListItem", "position": 3, "name": p.title, "item": p.abs_url},
                ],
            },
        ],
    })


RSS_LINK = f'<link rel="alternate" type="application/rss+xml" title="Logos Digital Agency blog" href="{SITE}/blog/feed.xml">'


def build_post(p, posts, out):
    og = _og(out, p)
    extra = [RSS_LINK,
             f'<meta property="article:published_time" content="{p.date.isoformat()}">',
             f'<meta property="article:author" content="{SITE}/about.html">']
    if p.cat:
        extra.append(f'<meta property="article:section" content="{esc(p.cat)}">')
    if p.draft:
        extra.append('<meta name="robots" content="noindex">')
    html_ = head(esc(f"{p.title} | Logos Digital Agency"), esc(p.desc), p.url, _post_ld(p, og),
                 og_type="article", og_image=(SITE + og) if og else None, extra_head="\n".join(extra))
    html_ += header("blog")
    crumbs = f'<li><a href="blog/index.html">Blog</a></li>' + (f"<li>{esc(p.cat)}</li>" if p.cat else "")
    updated = (f' <span class="dot" aria-hidden="true">·</span> Updated <time datetime="{p.updated.isoformat()}">{nice_date(p.updated)}</time>'
               if p.updated and p.updated > p.date else "")
    draft = '<p class="draft-note">Draft preview — this post isn’t published yet.</p>' if p.draft else ""
    fig = ""
    if p.cover:
        src, dims = _thumb(out, p.cover, 1600)
        wh = f' width="{dims[0]}" height="{dims[1]}"' if dims else ""
        fig = f'<figure class="post-cover"><img src="{esc(src)}" alt="{esc(p.cover_alt)}"{wh} fetchpriority="high" decoding="async"></figure>'
    html_ += f"""
<article class="post">
  <header class="post-head">
    <div class="wrap">
      <div class="post-head-inner">
        {draft}
        <nav class="crumbs" aria-label="Breadcrumb"><ol>{crumbs}</ol></nav>
        <h1>{esc(p.title)}</h1>
        <p class="post-dek">{esc(p.desc)}</p>
        <div class="byline">
          <img src="{AUTHOR_PHOTO}" width="48" height="48" alt="" decoding="async">
          <div>
            <a class="byline-name" href="about.html">{AUTHOR_NAME}</a>
            <span class="byline-meta"><time datetime="{p.date.isoformat()}">{nice_date(p.date)}</time> <span class="dot" aria-hidden="true">·</span> {p.minutes} min read{updated}</span>
          </div>
        </div>
      </div>
    </div>
  </header>
  <div class="wrap post-layout">
    <div class="post-main">
      {fig}
      <div class="prose">{_KEEP}</div>
      {_share(p)}
      {_author_box()}
    </div>
    {_aside(p)}
  </div>
</article>
"""
    others = [q for q in posts if q.slug != p.slug]
    same = [q for q in others if q.cat and q.cat == p.cat]
    related = (same + [q for q in others if q not in same])[:3]
    if related:
        cols = {1: " cols-1", 2: " cols-2"}.get(len(related), "")
        cards = (card(related[0], out, featured=True, extra_cls="is-solo", level="h3") if len(related) == 1
                 else "".join(card(q, out) for q in related))
        html_ += f"""
<section class="section band-tint related">
  <div class="wrap">
    <div class="section-head related-head">
      <h2>Keep reading.</h2>
      <a class="link strip-all" href="blog/index.html">All posts {ICONS['arrow']}</a>
    </div>
    <div class="post-grid{cols}">{cards}</div>
  </div>
</section>
"""
    html_ += closing("Want help with this for your business?",
                     f"Free SEO audit, reviewed by Michael within 48 hours. Or call {CALL}.", f"blog-{p.slug}")
    html_ += footer()
    return html_


def build_index(posts, out):
    title = "Blog: Plain-English Marketing Advice for NJ Small Businesses | Logos"
    desc = ("Practical posts from Michael Lopez on local SEO, Google Maps, content and Meta Ads "
            "for New Jersey small businesses.")
    blog_ld = ld({
        "@context": "https://schema.org", "@type": "Blog", "@id": SITE + "/blog/#blog",
        "name": "Logos Digital Agency Blog", "url": SITE + "/blog/", "description": desc,
        "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-US",
        "blogPost": [{"@type": "BlogPosting", "headline": p.title, "url": p.abs_url,
                      "datePublished": p.date.isoformat(), "author": {"@type": "Person", "name": AUTHOR_NAME}}
                     for p in posts],
    })
    html_ = head(esc(title), esc(desc), "blog/", blog_ld, extra_head=RSS_LINK) + header("blog")
    html_ += f"""
<section class="page-hero no-visual blog-hero">
  <div class="wrap">
    <div>
      <p class="eyebrow">Blog</p>
      <h1>Marketing advice in plain English.</h1>
      <p class="lede">Short, practical posts from Michael on getting found on Google, writing content people actually search for, and getting more from Facebook and Instagram ads.</p>
    </div>
  </div>
</section>
"""
    n = len(posts)
    if n == 2:                       # two posts: side by side, neither "featured"
        lead, rest = [], posts
    else:
        lead, rest = posts[:1], posts[1:]
    filters = ""
    cats = []
    for p in posts:
        if p.cat and p.cat not in cats:
            cats.append(p.cat)
    use_filters = n >= FILTERS_AT and len(cats) > 1
    if use_filters:
        chips = "".join(f'<button type="button" class="chip" data-filter="{esc(_slugify(c))}" aria-pressed="false">{esc(c)}</button>' for c in cats)
        filters = f'<div class="post-filters" role="group" aria-label="Filter posts by topic" hidden><button type="button" class="chip" data-filter="all" aria-pressed="true">All posts</button>{chips}</div>'
    cols = " cols-2" if len(rest) in (1, 2, 4) else ""
    grid_cards = "".join(card(p, out) for p in rest)
    if use_filters and lead:         # the featured post also gets a (hidden) grid card so filtering shows it
        grid_cards = card(lead[0], out, extra_cls="is-dup") + grid_cards
    more = ""
    if rest:
        more_head = '<h2 class="visually-hidden">More posts</h2>' if lead else '<h2 class="visually-hidden">Posts</h2>'
        more = f'{more_head}<div class="post-grid{cols}" data-posts>{grid_cards}</div>'
    html_ += f"""
<section class="section blog-list">
  <div class="wrap">
    {filters}
    {''.join(card(p, out, featured=True) for p in lead)}
    {more}
  </div>
</section>
"""
    html_ += closing("Want this done for your business?",
                     f"Start with a free SEO audit, reviewed by Michael within 48 hours. Or call {CALL}.", "blog-index")
    html_ += footer()
    return html_


def _rss(posts):
    def rfc(d):
        return datetime.datetime(d.year, d.month, d.day, 9, 0).strftime("%a, %d %b %Y %H:%M:%S -0400")
    items = "".join(f"""
  <item>
    <title>{esc(p.title)}</title>
    <link>{p.abs_url}</link>
    <guid isPermaLink="true">{p.abs_url}</guid>
    <pubDate>{rfc(p.date)}</pubDate>
    <description>{esc(p.desc)}</description>{f'''
    <category>{esc(p.cat)}</category>''' if p.cat else ''}
  </item>""" for p in posts[:20])
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>Logos Digital Agency Blog</title>
  <link>{SITE}/blog/</link>
  <atom:link href="{SITE}/blog/feed.xml" rel="self" type="application/rss+xml"/>
  <description>Plain-English marketing advice for New Jersey small businesses, from Michael Lopez.</description>
  <language>en-us</language>{items}
</channel>
</rss>
"""


def build(out, posts, finish):
    """Write the blog pages. `finish` is build.py's titlecase + reveal pass. Returns sitemap rows."""
    bdir, gdir = os.path.join(out, "blog"), os.path.join(out, "media", "gen")
    for d, exts in ((bdir, (".html", ".xml")), (gdir, (".png", ".jpg", ".webp"))):
        if os.path.isdir(d):                  # start clean: no pages/images left over from deleted or unpublished posts
            for fn in os.listdir(d):
                if fn.endswith(exts):
                    os.remove(os.path.join(d, fn))
    if not posts:
        for d in (bdir, gdir):
            if os.path.isdir(d) and not os.listdir(d):
                os.rmdir(d)
        return []
    os.makedirs(bdir, exist_ok=True)
    rows_ = []
    for p in posts:
        page = build_post(p, posts, out)
        page = finish(page)                    # titlecase/reveal never touch Michael's own words…
        page = page.replace(_KEEP, p.body)     # …because the article goes in afterwards
        open(os.path.join(bdir, f"{p.slug}.html"), "w", encoding="utf-8").write(relocate(page))
        print("wrote", p.url, "(draft)" if p.draft else "")
        if not p.draft:
            rows_.append((p.abs_url, (p.updated or p.date).isoformat(), "0.6"))
    open(os.path.join(bdir, "index.html"), "w", encoding="utf-8").write(relocate(finish(build_index(posts, out))))
    open(os.path.join(bdir, "feed.xml"), "w", encoding="utf-8").write(_rss([p for p in posts if not p.draft] or posts))
    print("wrote blog/index.html, blog/feed.xml")
    live = [p for p in posts if not p.draft]
    if live:
        rows_.insert(0, (SITE + "/blog/", max((p.updated or p.date) for p in live).isoformat(), "0.7"))
    return rows_
