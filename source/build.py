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
import page_home, page_services, page_about, page_misc, titlecase

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get("OUT") or os.path.join(ROOT, "logos-site")
PAGES = {
    "index.html": page_home.build,
    "services.html": page_services.build_services,
    "seo.html": page_services.build_seo,
    "meta-ads.html": page_services.build_meta,
    "about.html": page_about.build_about,
    "who-we-serve.html": page_about.build_serve,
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

open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /thank-you.html\nDisallow: /thank-you\nDisallow: /admin/\n\nSitemap: {SITE}/sitemap.xml\n")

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
print("done")
