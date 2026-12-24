#!/usr/bin/env python3
"""Build the Logos Digital Agency static site into ../logos-site/ (or $OUT).

Netlify runs this on every deploy (see ../netlify.toml), so a blog post Michael publishes at /admin
becomes a real page about a minute later. Locally:  python3 source/build.py
Needs: markdown-it-py, PyYAML, Pillow  (pip install -r requirements.txt)
"""
import os, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
import partials
from partials import SITE
import blog
# v1.7: read the blog posts first, so the header/footer/home know whether to show Blog links
POSTS = blog.load()
partials.BLOG_POSTS[:] = POSTS
partials.BLOG_ON = bool(POSTS)
import page_home, page_services, page_about, page_misc, page_industries, titlecase

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get("OUT") or os.path.join(ROOT, "logos-site")
PAGES = {
    "index.html": page_home.build,
    "services.html": page_services.build_services,
    "seo.html": page_services.build_seo,
    "meta-ads.html": page_services.build_meta,
    "about.html": page_about.build_about,
    "who-we-serve.html": page_about.build_serve,
    **page_industries.builders(),   # v1.9: doctors.html, law-firms.html, ... (one page per industry)
    "free-audit.html": page_misc.build_audit,
    "contact.html": page_misc.build_contact,
    "faq.html": page_misc.build_faq,
    "thank-you.html": page_misc.build_thanks,
    "404.html": page_misc.build_404,
    "privacy.html": page_misc.build_privacy,
    "terms.html": page_misc.build_terms,
}
NOINDEX = {"thank-you.html", "404.html"}

import re as _re
# v1.6: quiet scroll-in. Elements with these classes get "rv"; site.js adds "is-in" when they scroll into view.
_REVEAL = ("section-head", "svc-row", "report", "callout", "then-now", "compare", "included", "query", "founder-photo", "process", "way", "faq-grid", "post-card", "post-rows", "author-box")
def _reveal(html):
    def fix(m):
        cls = m.group(1)
        first = cls.split(" ", 1)[0] + " "
        if any(first == k or first.rstrip() == k.rstrip() for k in _REVEAL) and " rv" not in cls and "report-" not in first:
            return f'class="{cls} rv"'
        return m.group(0)
    return _re.sub(r'class="([^"]+)"', fix, html)

def finish(html):
    return _reveal(titlecase.apply(html))

for name, fn in PAGES.items():
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(finish(fn()))
    print("wrote", name)

# v1.7: blog pages (blog/index.html, one page per post, RSS). Nothing is built if no post is published.
BLOG_ROWS = blog.build(OUT, POSTS, finish)

today = datetime.date.today().isoformat()
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for name in PAGES:
        if name in NOINDEX: continue
        loc = partials.page_url(name)  # clean URLs (no .html), same as the canonicals
        pri = "1.0" if name == "index.html" else ("0.9" if name == "free-audit.html" else ("0.3" if name in ("privacy.html","terms.html") else "0.7"))
        f.write(f"  <url><loc>{loc}</loc><lastmod>{today}</lastmod><priority>{pri}</priority></url>\n")
    for loc, lastmod, pri in BLOG_ROWS:
        f.write(f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod><priority>{pri}</priority></url>\n")
    f.write("</urlset>\n")

# Dec 2026 (Michael): /llms.txt, a plain-text guide to the site for AI assistants (format: llmstxt.org).
# Rebuilt on every deploy, so blog posts Michael publishes are listed automatically.
import html as _hh
def _llms_txt():
    u = partials.page_url
    book = partials._BOOK if partials.BOOKING_EXTERNAL else u("contact.html") + "#book"
    L = [
        "# Logos Digital Agency",
        "",
        "> Logos Digital Agency is a New Jersey digital marketing agency run by founder Michael Lopez. "
        "It offers SEO (with content marketing as a premium add-on) and Meta Ads management for Facebook "
        "and Instagram under one strategy, plus a free SEO audit reviewed by Michael within 48 hours.",
        "",
        "- Serves businesses throughout New Jersey: doctors, law firms, dentists, HVAC companies, plumbers, roofers, "
        "electricians, auto repair shops, other local service businesses, and businesses just starting out.",
        "- Clients work directly with Michael, and reports are written in plain English.",
        f"- Phone: {partials.PHONE}",
        f"- Email: {partials.EMAIL}",
        f"- Book a 30-minute consultation: {book}",
        "",
        "## Services",
        "",
        f"- [SEO]({u('seo.html')}): Local SEO for New Jersey businesses: keyword research, audits, Google Business Profile, "
        "content marketing (premium add-on) and plain-English reporting.",
        f"- [Meta Ads management]({u('meta-ads.html')}): Facebook and Instagram ad management: strategy, targeting, creative and conversion tracking.",
        f"- [Free SEO audit]({u('free-audit.html')}): Michael reviews your rankings, Google Maps listing, AI visibility and site speed within 48 hours.",
        "",
        "## Company",
        "",
        f"- [About]({u('about.html')}): Who Michael Lopez is and how Logos works.",
        f"- [Who we serve]({u('who-we-serve.html')}): Every industry Logos works with, each with its own page.",
        f"- [FAQ]({u('faq.html')}): How long SEO takes, what the free audit includes, pricing, AI-assisted work and who you work with.",
        f"- [Contact]({u('contact.html')}): Call, email, book a consultation or request a free audit.",
        "",
        "## Industries",
        "",
    ]
    L += [f"- [{i['name']}]({u(i['slug'] + '.html')}): {_hh.unescape(i['desc'])}" for i in page_industries.INDUSTRIES]
    live = [p for p in POSTS if not p.draft]
    if live:
        L += ["", "## Blog", "", f"- [All posts]({SITE}/blog/): Plain-English marketing advice for New Jersey businesses."]
        L += [f"- [{p.title}]({p.abs_url})" + (f": {p.desc}" if p.desc else "") for p in live]
    L += ["", "## Optional", "",
          f"- [Services overview]({u('services.html')}): How SEO, content and Meta Ads work together.",
          f"- [Privacy policy]({u('privacy.html')})",
          f"- [Terms]({u('terms.html')})"]
    return "\n".join(L) + "\n"

open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8").write(_llms_txt())
print("wrote llms.txt")

open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /thank-you.html\nDisallow: /thank-you\nDisallow: /admin/\n\nSitemap: {SITE}/sitemap.xml\n")

INDUSTRY_RULES = "".join(f'''[[redirects]]
  from = "/{p}"
  to = "/{p[:-5]}"
  status = 301
  force = true
[[redirects]]
  from = "/{p[:-5]}"
  to = "/{p}"
  status = 200
''' for p in page_industries.INDUSTRY_PAGES)
NETLIFY_RULES = '''
# Dec 2026: the clean URL is the real address (canonicals, sitemap). Old .html addresses 301 to it.
[[redirects]]
  from = "/services.html"
  to = "/services"
  status = 301
  force = true
[[redirects]]
  from = "/seo.html"
  to = "/seo"
  status = 301
  force = true
[[redirects]]
  from = "/meta-ads.html"
  to = "/meta-ads"
  status = 301
  force = true
[[redirects]]
  from = "/about.html"
  to = "/about"
  status = 301
  force = true
[[redirects]]
  from = "/who-we-serve.html"
  to = "/who-we-serve"
  status = 301
  force = true
[[redirects]]
  from = "/free-audit.html"
  to = "/free-audit"
  status = 301
  force = true
[[redirects]]
  from = "/contact.html"
  to = "/contact"
  status = 301
  force = true
[[redirects]]
  from = "/faq.html"
  to = "/faq"
  status = 301
  force = true
[[redirects]]
  from = "/privacy.html"
  to = "/privacy"
  status = 301
  force = true
[[redirects]]
  from = "/terms.html"
  to = "/terms"
  status = 301
  force = true
# Clean URLs: /seo also serves seo.html (internal links use the .html files so the site works anywhere)
[[redirects]]
  from = "/services"
  to = "/services.html"
  status = 200
[[redirects]]
  from = "/seo"
  to = "/seo.html"
  status = 200
[[redirects]]
  from = "/content-marketing"
  to = "/seo#content-marketing"
  status = 301
  force = true
[[redirects]]
  from = "/content-marketing.html"
  to = "/seo#content-marketing"
  status = 301
  force = true
[[redirects]]
  from = "/meta-ads"
  to = "/meta-ads.html"
  status = 200
[[redirects]]
  from = "/about"
  to = "/about.html"
  status = 200
[[redirects]]
  from = "/who-we-serve"
  to = "/who-we-serve.html"
  status = 200
[[redirects]]
  from = "/free-audit"
  to = "/free-audit.html"
  status = 200
[[redirects]]
  from = "/audit"
  to = "/free-audit"
  status = 301
[[redirects]]
  from = "/contact"
  to = "/contact.html"
  status = 200
[[redirects]]
  from = "/faq"
  to = "/faq.html"
  status = 200
[[redirects]]
  from = "/privacy"
  to = "/privacy.html"
  status = 200
[[redirects]]
  from = "/terms"
  to = "/terms.html"
  status = 200
[[redirects]]
  from = "/thank-you"
  to = "/thank-you.html"
  status = 200

# v1.9: one page per industry (generated from page_industries.INDUSTRIES)
''' + INDUSTRY_RULES + '''
# Don't serve this config file or other non-site files
[[redirects]]
  from = "/netlify.toml"
  to = "/404.html"
  status = 404
  force = true

[[headers]]
  for = "/assets/*"
  [headers.values]
    Cache-Control = "public, max-age=31536000, immutable"
[[headers]]
  for = "/*"
  [headers.values]
    X-Frame-Options = "DENY"
    X-Content-Type-Options = "nosniff"
    Referrer-Policy = "strict-origin-when-cross-origin"
    Strict-Transport-Security = "max-age=31536000"
    Permissions-Policy = "camera=(), microphone=(), geolocation=(), payment=(), usb=(), browsing-topics=()"
    Cross-Origin-Opener-Policy = "same-origin-allow-popups"   # v1.7: lets the /admin GitHub sign-in popup report back
# AI-assistant guide (llms.txt): serve as UTF-8 text
[[headers]]
  for = "/llms.txt"
  [headers.values]
    Content-Type = "text/plain; charset=utf-8"
# Private tools/pages: keep out of Google even if someone links to them
[[headers]]
  for = "/audit-builder/*"
  [headers.values]
    X-Robots-Tag = "noindex, nofollow"
    Cache-Control = "no-cache"
# Michael's blog editor: never in Google, never cached (so config changes show up right away)
[[headers]]
  for = "/admin/*"
  [headers.values]
    X-Robots-Tag = "noindex, nofollow"
    Cache-Control = "no-cache"
[[headers]]
  for = "/thank-you*"
  [headers.values]
    X-Robots-Tag = "noindex"
'''

# Publish-folder copy: used when the folder is dragged into Netlify by hand
open(os.path.join(OUT, "netlify.toml"), "w").write('''# Netlify configuration for logosdigitalagency.com (drag-and-drop deploys)
[build]
  publish = "."
''' + NETLIFY_RULES)

# Repo-root copy: used when Netlify builds from GitHub (needed for the blog editor at /admin)
open(os.path.join(ROOT, "netlify.toml"), "w").write('''# Netlify configuration for logosdigitalagency.com (GitHub deploys)
# Netlify runs build.py on every push, so posts saved at /admin turn into pages.
[build]
  command = "pip install -r requirements.txt && python3 source/build.py"
  publish = "logos-site"
  # Don't spend a deploy when Michael only saved a draft (each deploy costs Netlify credits)
  ignore = "python3 source/skip_build.py"

[build.environment]
  PYTHON_VERSION = "3.12"
''' + NETLIFY_RULES)


open(os.path.join(OUT, "site.webmanifest"), "w").write('''{
  "name": "Logos Digital Agency",
  "short_name": "Logos",
  "icons": [
    { "src": "assets/img/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "assets/img/icon-512.png", "sizes": "512x512", "type": "image/png" }
  ],
  "theme_color": "#0f2440",
  "background_color": "#ffffff",
  "display": "browser"
}
''')

# Isolate client reviews from the live forms, crawler settings and blog admin.
if os.getenv("CONTEXT") in ("deploy-preview", "branch-deploy"):
    from pathlib import Path
    review = Path(OUT)
    for page in review.rglob("*.html"):
        if page.relative_to(review).parts[0] in ("admin", "audit-builder"):
            continue
        html = page.read_text(encoding="utf-8")
        if 'name="robots"' not in html:
            html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex, nofollow">')
        prefix = "../" * (len(page.relative_to(review).parts) - 1)
        html = html.replace('href="https://logosdigitalagency.com/"', f'href="{prefix}index.html"')
        html = html.replace("form-action 'self'", "form-action 'none'")
        html = html.replace('data-netlify="true"', 'data-preview="true"')
        html = html.replace('</body>', f'<script src="{prefix}assets/js/preview.js" defer></script>\n</body>')
        page.write_text(html, encoding="utf-8")
    (review / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    (review / "_headers").write_text("/*\n  X-Robots-Tag: noindex, nofollow\n  Content-Security-Policy: form-action 'none'\n", encoding="utf-8")

print("done")
