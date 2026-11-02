# Shared partials for the Logos Digital Agency static build.
SITE = "https://logosdigitalagency.com"
PHONE = "908-809-2052"
PHONE_TEL = "+19088092052"
EMAIL = "michael_lopez@logosdigitalagency.com"
# Booking link for every "Book a call" button. Michael sets it at /admin -> Site settings (content/settings.yml).
# Empty -> buttons go to the Contact page's "Book a consultation" box (an email request) instead.
def _settings():
    import os, re
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "content", "settings.yml")
    try:
        txt = open(p, encoding="utf-8").read()
    except OSError:
        return {}
    m = re.search(r'^booking_url:\s*["\']?([^"\'\n]*)', txt, re.M)
    return {"booking_url": (m.group(1).strip() if m else "")}
_BOOK = _settings().get("booking_url", "")
BOOKING_EXTERNAL = _BOOK.startswith("https://")
import html as _hh
BOOKING_URL = _hh.escape(_BOOK, quote=True) if BOOKING_EXTERNAL else "contact.html#book"

# ---------- Security: Content-Security-Policy (v1.4) ----------
# Every page carries this as a <meta> tag, so the browser only runs this site's own files.
# The one inline script (adds the "js" class) is allowed by its hash, computed below, so editing it can't break the policy.
# WHEN ADDING GOOGLE ANALYTICS / GOOGLE ADS / META PIXEL: put the tag code in assets/js/tracking.js (not inline),
# load it with <script src="assets/js/tracking.js" defer>, and set TRACKING_ON = True below to allow their domains.
import hashlib as _h, base64 as _b
# Bump on every release: assets are cached for a year, so a new ?v= makes returning visitors get the new CSS/JS
ASSET_VER = "1.8"
JS_FLAG = 'document.documentElement.classList.add("js")'
_JS_FLAG_HASH = "sha256-" + _b.b64encode(_h.sha256(JS_FLAG.encode()).digest()).decode()
TRACKING_ON = False
_T_SCRIPT = " https://www.googletagmanager.com https://connect.facebook.net" if TRACKING_ON else ""
_T_CONNECT = " https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com https://www.facebook.com" if TRACKING_ON else ""
_T_IMG = " https://*.google-analytics.com https://www.googletagmanager.com https://www.facebook.com" if TRACKING_ON else ""
CSP = ("default-src 'self'; "
       f"script-src 'self' '{_JS_FLAG_HASH}'{_T_SCRIPT}; "
       "style-src 'self' 'unsafe-inline'; "
       f"img-src 'self' data:{_T_IMG}; "
       "font-src 'self'; "
       f"connect-src 'self'{_T_CONNECT}; "
       "form-action 'self'; base-uri 'self'; object-src 'none'; frame-src 'none'; "
       "upgrade-insecure-requests")

ICONS = {
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>',
    "check_fill": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="currentColor"/><path d="m7.5 12.5 3 3 6-6.5" fill="none" stroke="#0f2440" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg>',
    "chevron": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
    "plus": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "menu": '<svg class="icon-menu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "close": '<svg class="icon-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11.5 12 4l9 7.5"/><path d="M5.5 10v9h13v-9"/><path d="M10 19v-5h4v5"/></svg>',
}

# v1.7: True once at least one blog post is published (set by build.py). Adds Blog to the nav and footer.
BLOG_ON = False
BLOG_POSTS = []   # published posts, newest first (filled by build.py)

def head(title, desc, path, extra_ld="", og_type="website", og_image=None, extra_head=""):
    url = f"{SITE}/{path}" if path != "index.html" else f"{SITE}/"
    og_image = og_image or f"{SITE}/assets/img/og-image.png"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Logos Digital Agency">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f2440">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" href="assets/img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/newsreader-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/plex-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css?v={ASSET_VER}">
<script>{JS_FLAG}</script>
{extra_head}
{extra_ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""

NAV_ITEMS = [
    ("services", "Services"),
    ("serve", "Who we serve"),
    ("about.html", "About"),
    ("faq.html", "FAQ"),
    ("contact.html", "Contact"),
]

def header(current=""):
    def cur(p): return ' aria-current="page"' if current == p else ""
    svc_open = current in ("services.html","seo.html","content-marketing.html","meta-ads.html","free-audit.html")
    blog_li = f'<li><a href="blog/index.html"{cur("blog")}>Blog</a></li>' if BLOG_ON else ""
    blog_m = '<li><a href="blog/index.html">Blog</a></li>' if BLOG_ON else ""
    return f"""
<header class="header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Logos Digital Agency — home">
      <img src="assets/img/logo-lockup-dark@2x.png" width="212" height="46" alt="Logos Digital Agency">
    </a>
    <nav aria-label="Main">
      <ul class="nav">
        <li>
          <button type="button" data-menu-toggle aria-expanded="false" aria-controls="menu-services"{' class="is-current"' if svc_open else ''}>Services {ICONS['chevron']}</button>
          <ul class="menu" id="menu-services" data-open="false">
            <li><a href="seo.html">SEO <span>Show up on Google and Google Maps</span></a></li>
            <li><a href="content-marketing.html">Content marketing <span>Articles that answer what customers search</span></a></li>
            <li><a href="meta-ads.html">Meta Ads management <span>Facebook and Instagram, set up right</span></a></li>
            <li><a href="services.html">All services <span>How the three work together</span></a></li>
            <li class="menu-cta"><a href="free-audit.html">Free SEO audit <span>Reviewed within 48 hours</span></a></li>
          </ul>
        </li>
        <li>
          <button type="button" data-menu-toggle aria-expanded="false" aria-controls="menu-serve"{' class="is-current"' if current=='who-we-serve.html' else ''}>Who we serve {ICONS['chevron']}</button>
          <ul class="menu" id="menu-serve" data-open="false">
            <li><a href="who-we-serve.html#home-services">Home services <span>Plumbers, HVAC, roofers, electricians</span></a></li>
            <li><a href="who-we-serve.html#law-firms">Law firms <span>Local practices that run on referrals and search</span></a></li>
            <li><a href="who-we-serve.html#dental-medical">Dental &amp; medical <span>Practices that need new patients</span></a></li>
            <li><a href="who-we-serve.html#local-businesses">Local service businesses <span>Anyone customers search for before calling</span></a></li>
          </ul>
        </li>
        <li><a href="about.html"{cur('about.html')}>About</a></li>
        {blog_li}
        <li><a href="faq.html"{cur('faq.html')}>FAQ</a></li>
        <li><a href="contact.html"{cur('contact.html')}>Contact</a></li>
      </ul>
    </nav>
    <div class="header-right">
      <a class="header-phone" href="tel:{PHONE_TEL}" aria-label="Call {PHONE}">{ICONS['phone']} <span class="hp-num">{PHONE}</span></a>
      <a class="btn btn-cta btn-sm" href="free-audit.html">Free SEO audit</a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="Menu">{ICONS['menu']}{ICONS['close']}<span class="nav-toggle-label" aria-hidden="true"><span class="l-open">Menu</span><span class="l-close">Close</span></span></button>
    </div>
  </div>
</header>
<div class="mobile-nav" id="mobile-nav" data-open="false">
  <div class="group">
    <p class="group-title">Services</p>
    <ul>
      <li><a href="seo.html">SEO <span>Show up on Google and Google Maps</span></a></li>
      <li><a href="content-marketing.html">Content marketing <span>Articles that answer what customers search</span></a></li>
      <li><a href="meta-ads.html">Meta Ads management <span>Facebook and Instagram, set up right</span></a></li>
      <li><a href="services.html">All services</a></li>
    </ul>
  </div>
  <div class="group">
    <p class="group-title">Who we serve</p>
    <ul>
      <li><a href="who-we-serve.html#home-services">Home services</a></li>
      <li><a href="who-we-serve.html#law-firms">Law firms</a></li>
      <li><a href="who-we-serve.html#dental-medical">Dental &amp; medical</a></li>
      <li><a href="who-we-serve.html#local-businesses">Local service businesses</a></li>
    </ul>
  </div>
  <div class="group">
    <ul>
      <li><a href="about.html">About Michael and Logos</a></li>
      {blog_m}
      <li><a href="faq.html">Questions</a></li>
      <li><a href="contact.html">Contact</a></li>
    </ul>
  </div>
  <div class="mobile-cta">
    <a class="btn btn-cta btn-lg" href="free-audit.html">Get my free SEO audit</a>
    <a class="btn btn-outline btn-lg" href="tel:{PHONE_TEL}">{ICONS['phone']} Call {PHONE}</a>
  </div>
</div>
<main id="main">
"""

def audit_form(variant="inline", source="home-hero", dark=False):
    """Netlify form. variant: inline (website+email+button) or full (adds optional fields)."""
    sid = source.replace("-", "_")
    if variant == "inline":
        return f"""
<form class="form-inline" name="free-audit" method="POST" action="thank-you.html" data-netlify="true" netlify-honeypot="bot-field" data-validate>
  <input type="hidden" name="form-name" value="free-audit">
  <input type="hidden" name="source" value="{source}">
  <p class="form-hp" aria-hidden="true"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
  <div class="field">
    <label for="website-{sid}">Your website</label>
    <input class="input" id="website-{sid}" name="website" type="text" maxlength="200" inputmode="url" autocomplete="url" placeholder="yourbusiness.com" required>
    <span class="field-error" aria-live="polite"></span>
  </div>
  <div class="field">
    <label for="email-{sid}">Email</label>
    <input class="input" id="email-{sid}" name="email" type="email" maxlength="254" autocomplete="email" placeholder="you@yourbusiness.com" required>
    <span class="field-error" aria-live="polite"></span>
  </div>
  <button class="btn btn-cta" type="submit">Get my free audit</button>
  <div class="form-status" role="status" aria-live="polite" style="grid-column:1/-1"></div>
</form>"""
    # full
    return f"""
<form class="form-stack" name="free-audit" method="POST" action="thank-you.html" data-netlify="true" netlify-honeypot="bot-field" data-validate>
  <input type="hidden" name="form-name" value="free-audit">
  <input type="hidden" name="source" value="{source}">
  <p class="form-hp" aria-hidden="true"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
  <div class="form-grid">
    <div class="field">
      <label for="website-{sid}">Your website</label>
      <input class="input" id="website-{sid}" name="website" type="text" maxlength="200" inputmode="url" autocomplete="url" placeholder="yourbusiness.com" required>
      <span class="field-error" aria-live="polite"></span>
    </div>
    <div class="field">
      <label for="email-{sid}">Email</label>
      <input class="input" id="email-{sid}" name="email" type="email" maxlength="254" autocomplete="email" placeholder="you@yourbusiness.com" required>
      <span class="field-error" aria-live="polite"></span>
    </div>
    <div class="field">
      <label for="business-{sid}">Business name <span class="muted" style="font-weight:400">(optional)</span></label>
      <input class="input" id="business-{sid}" name="business" type="text" maxlength="120" autocomplete="organization" placeholder="Somerville Plumbing &amp; Heating">
    </div>
    <div class="field">
      <label for="type-{sid}">Type of business <span class="muted" style="font-weight:400">(optional)</span></label>
      <select class="input" id="type-{sid}" name="business_type">
        <option value="">Choose one</option>
        <option>Home services (plumbing, HVAC, roofing, electrical)</option>
        <option>Law firm</option>
        <option>Dental or medical practice</option>
        <option>Other local service business</option>
      </select>
    </div>
    <div class="field">
      <label for="town-{sid}">Town <span class="muted" style="font-weight:400">(optional)</span></label>
      <input class="input" id="town-{sid}" name="town" type="text" maxlength="80" autocomplete="address-level2" placeholder="Somerville, NJ">
    </div>
    <div class="field">
      <label for="phone-{sid}">Phone <span class="muted" style="font-weight:400">(optional)</span></label>
      <input class="input" id="phone-{sid}" name="phone" type="tel" maxlength="30" autocomplete="tel" placeholder="(908) 555-0100">
    </div>
    <div class="field span-2">
      <label for="goal-{sid}">What would make this worth it for you? <span class="muted" style="font-weight:400">(optional)</span></label>
      <textarea class="input" id="goal-{sid}" name="goal" rows="3" maxlength="1000" placeholder="More calls for water heater jobs. Showing up on Maps. Fewer bad-fit leads."></textarea>
    </div>
  </div>
  <div class="actions">
    <button class="btn btn-cta btn-lg" type="submit">Get my free audit</button>
    <span class="or">Reviewed within 48 hours. No obligation.</span>
  </div>
  <div class="form-status" role="status" aria-live="polite"></div>
</form>"""

def closing(heading="Find out where your website stands.", sub=f"Free SEO audit, reviewed by Michael within 48 hours. Or call <span class=\"nowrap\">{PHONE}</span>.", source="closing"):
    return f"""
<section class="section band-navy closing">
  <div class="wrap">
    <h2>{heading}</h2>
    <p class="lede" style="margin-bottom:var(--s4)">{sub}</p>
    {audit_form("inline", source)}
    <p class="form-note">Prefer to talk first? <a href="{BOOKING_URL}">Book a 30-minute call</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  </div>
</section>
"""

def footer():
    blog_f = '<li><a href="blog/index.html">Blog</a></li>' if BLOG_ON else ""
    return f"""
</main>
<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="assets/img/logo-stacked-light@2x.png" width="74" height="52" alt="Logos Digital Agency" loading="lazy">
        <p>SEO, content and Meta Ads for small businesses across New Jersey — one strategy, run by the founder.</p>
      </div>
      <div>
        <h4>Services</h4>
        <ul>
          <li><a href="seo.html">SEO</a></li>
          <li><a href="content-marketing.html">Content marketing</a></li>
          <li><a href="meta-ads.html">Meta Ads management</a></li>
          <li><a href="free-audit.html">Free SEO audit</a></li>
        </ul>
      </div>
      <div>
        <h4>Company</h4>
        <ul>
          <li><a href="about.html">About</a></li>
          <li><a href="who-we-serve.html">Who we serve</a></li>
          {blog_f}
          <li><a href="faq.html">FAQ</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="tel:{PHONE_TEL}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>Serving small businesses throughout New Jersey</li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p style="margin:0">© <span data-year>2026</span> Logos Digital Agency. All rights reserved.</p>
      <ul>
        <li><a href="privacy.html">Privacy</a></li>
        <li><a href="terms.html">Terms</a></li>
      </ul>
    </div>
  </div>
</footer>
<div class="mobile-bar" aria-label="Quick actions">
  <a class="btn btn-outline" href="tel:{PHONE_TEL}">{ICONS['phone']} Call</a>
  <a class="btn btn-cta" href="free-audit.html">Free SEO audit</a>
</div>
<script src="assets/js/site.js?v={ASSET_VER}" defer></script>
</body>
</html>
"""

def ld(obj):
    import json
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

ORG = {
  "@context": "https://schema.org",
  "@type": "ProfessionalService",
  "@id": SITE + "/#org",
  "name": "Logos Digital Agency",
  "url": SITE + "/",
  "logo": SITE + "/assets/img/icon-512.png",
  "image": SITE + "/assets/img/og-image.png",
  "telephone": "+1-908-809-2052",
  "email": EMAIL,
  "description": "SEO, content marketing and Meta Ads management for small and local businesses in New Jersey. Free SEO audit reviewed within 48 hours.",
  "areaServed": {"@type": "State", "name": "New Jersey"},
  "address": {"@type": "PostalAddress", "addressRegion": "NJ", "addressCountry": "US"},
  "founder": {"@type": "Person", "name": "Michael Lopez", "jobTitle": "Founder"},
  "priceRange": "$$",
  "sameAs": []
}

def phone_mock():
    return f"""
<div class="phone" data-animate aria-hidden="true">
  <div class="phone-screen">
    <div class="srch">{ICONS['search']}<span class="srch-q" data-text="emergency plumber near me"></span><span class="srch-caret"></span></div>
    <div class="pmap">
      <svg viewBox="0 0 292 128" preserveAspectRatio="xMidYMid slice">
        <path class="road" d="M-10 30 C 60 20, 120 60, 200 40 S 300 50, 310 30"/>
        <path class="road" d="M40 -10 C 60 40, 30 80, 70 140"/>
        <path class="road" d="M180 -10 C 170 50, 220 70, 230 140"/>
        <path class="road-2" d="M-10 90 L 310 100"/>
        <path class="road-2" d="M120 -10 L 110 140"/>
        <path class="road-2" d="M250 -10 L 270 140"/>
        <g class="pin" transform="translate(60 66)"><path d="M0 -14a8 8 0 0 1 8 8c0 6-8 14-8 14S-8 0-8-6a8 8 0 0 1 8-8z"/></g>
        <g class="pin" transform="translate(236 78)"><path d="M0 -14a8 8 0 0 1 8 8c0 6-8 14-8 14S-8 0-8-6a8 8 0 0 1 8-8z"/></g>
        <g transform="translate(158 62)"><g class="pin-you"><path d="M0 -20a11 11 0 0 1 11 11c0 8-11 20-11 20S-11-1-11-9A11 11 0 0 1 0-20z"/><circle class="pin-you-dot" cx="0" cy="-9" r="4"/></g></g>
      </svg>
    </div>
    <ol class="plist">
      <li class="you">
        <div class="l-name">Your business</div>
        <div class="l-meta">Plumber · Somerville, NJ · Open now</div>
        <div class="l-actions"><span class="call">Call</span><span>Directions</span><span>Website</span></div>
      </li>
      <li><div class="bar-name"></div><div class="bar w60"></div><div class="bar w40"></div></li>
      <li><div class="bar-name"></div><div class="bar w75"></div><div class="bar w40"></div></li>
    </ol>
  </div>
</div>"""

def report_mock():
    return f"""
<div class="report" aria-hidden="true">
  <div class="report-head">
    <img src="assets/img/logo-mark-dark@2x.png" width="35" height="34" alt="">
    <div><strong>SEO visibility audit</strong><span>Sample · plumbing company, Somerset County</span></div>
    <div class="score" data-score="41">
      <svg viewBox="0 0 64 64"><circle class="sc-track" cx="32" cy="32" r="27"/><circle class="sc-arc" cx="32" cy="32" r="27"/></svg>
      <span class="sc-n">41</span><span class="sc-l">of 100</span>
    </div>
  </div>
  <ul class="report-rows">
    <li><span class="r-k">Google rankings</span><span class="r-v">Not in the top 20 for “water heater repair somerville”</span><span class="r-s warn">Fix first</span></li>
    <li><span class="r-k">Google Maps listing</span><span class="r-v">Missing hours and service categories</span><span class="r-s warn">Fix first</span></li>
    <li><span class="r-k">AI answers</span><span class="r-v">Not mentioned by Google’s AI or ChatGPT</span><span class="r-s info">Opportunity</span></li>
    <li><span class="r-k">Site speed on phones</span><span class="r-v">Slow to load; images aren’t compressed</span><span class="r-s warn">Fix first</span></li>
    <li><span class="r-k">First impression</span><span class="r-v">Looks dated next to local competitors</span><span class="r-s info">Opportunity</span></li>
    <li><span class="r-k">Reviews</span><span class="r-v">Steady and recent</span><span class="r-s ok">Strong</span></li>
  </ul>
  <div class="report-foot"><strong>Your top 3 fixes</strong><div class="line w90"></div><div class="line w80"></div><div class="line w65"></div></div>
</div>"""

def mock_snippet():
    # v1.6: looks like a real Google Maps result (green URL, blue title, gold stars) instead of gray bars
    return f"""
<div class="mock mock-snippet" aria-hidden="true">
  <div class="srch">{ICONS['search']}<span class="srch-q">plumber near me</span></div>
  <div class="result">
    <div class="url"><i class="fav">YB</i> yourbusiness.com</div>
    <div class="title">Your Business — Plumbing &amp; Heating in Somerville, NJ</div>
    <div class="stars"><span class="st">★★★★★</span> <b>4.9</b> (112) · <em>Open now</em></div>
    <div class="desc">Same-day water heater repair across Somerset County. Licensed &amp; insured.</div>
    <div class="pos"><i>1</i> Top result · Google Maps</div>
  </div>
</div>"""

def mock_article():
    # v1.6: excerpt + ranking positions in green instead of gray bars
    return f"""
<div class="mock mock-article" aria-hidden="true">
  <div class="kicker"><b>Blog post</b> · yourbusiness.com</div>
  <div class="headline">How much does it cost to replace a water heater in New Jersey?</div>
  <div class="desc">Most Somerset County homeowners pay $1,800–$3,200 installed. Here’s what moves the price…</div>
  <div class="ranks"><span>“water heater cost nj” <b>#2</b></span><span>“tankless vs tank” <b>#1</b></span><span>“water heater replacement somerville” <b>#3</b></span></div>
</div>"""

def mock_ad():
    # v1.6: looks like a real Facebook ad — brand-colored avatar, "photo" with sky, blue button, reactions line
    sun = '<svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="6"/></svg>'
    return f"""
<div class="mock mock-ad" aria-hidden="true">
  <div class="ad-head"><div class="avatar">YB</div><div><strong>Your Business Roofing</strong><span>Sponsored · <i class="globe"></i></span></div></div>
  <div class="ad-img">{sun}{ICONS['home']}</div>
  <div class="ad-text">Free roof inspection for Somerset County homeowners</div>
  <div class="ad-cta"><span>yourbusiness.com</span><span class="b">Book inspection</span></div>
  <div class="ad-react"><i class="like"></i><i class="love"></i> 48 · 12 comments · 6 shares</div>
</div>"""

def then_now():
    # v1.3: "Old website. New era." — a dated site vs one built for today (illustration, not a real business)
    x = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7 7 17"/></svg>'
    c = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 12.5 4 4 8-9"/></svg>'
    return f"""
<div class="then-now">
  <figure class="tn tn-then">
    <figcaption class="tn-label">Built years ago</figcaption>
    <div class="tn-frame" aria-hidden="true">
      <div class="tn-bar"><i></i><i></i><i></i></div>
      <div class="tn-body">
        <span class="old-h">Welcome to Our Website!</span>
        <span class="old-img"></span>
        <span class="old-txt"></span><span class="old-txt w70"></span>
        <span class="old-links">Home | About | Services | Contact</span>
        <span class="old-btn">Click Here</span>
      </div>
    </div>
    <ul class="tn-list"><li>{x}<span>Clunky on phones</span></li><li>{x}<span>Invisible to AI</span></li><li>{x}<span>Looks unofficial</span></li></ul>
  </figure>
  <figure class="tn tn-now">
    <figcaption class="tn-label">Built for today</figcaption>
    <div class="tn-frame" aria-hidden="true">
      <div class="tn-bar"><i></i><i></i><i></i></div>
      <div class="tn-body">
        <div class="now-nav"><b></b><span>Your Business</span><em></em></div>
        <div class="now-hero">
          <span class="now-h">Trusted local service, done right.</span>
          <span class="now-bar"></span><span class="now-bar w70"></span>
          <span class="now-cta">Call now</span>
          <span class="now-stars">★★★★★</span>
        </div>
      </div>
    </div>
    <ul class="tn-list"><li>{c}<span>Built for phones</span></li><li>{c}<span>Ready for AI search</span></li><li>{c}<span>Looks established</span></li></ul>
  </figure>
</div>"""

def query_card(label, query, note, href):
    return f"""
<a class="query" href="{href}">
  <span class="q-label">{label}</span>
  <span class="srch">{ICONS['search']}<span class="srch-q">{query}</span></span>
  <span class="q-note">{note}</span>
</a>"""

# Moved here from page_home in v1.5 (now on the Services page).
def vendors_compare():
    # Plain side-by-side comparison (replaced the 3-box flowchart, Oct 19 — it didn't read at a glance).
    x = '<svg class="ic-x" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7 7 17"/></svg>'
    c = '<svg class="ic-ok" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 12.5 4 4 8-9"/></svg>'
    rows = [
        ("Who you call", "3 people", "Just Michael"),
        ("Invoices", "3", "1"),
        ("Reports", "3, all different", "1, plain English"),
        ("Who’s steering", "Nobody", "Michael"),
    ]
    body = "".join(f'<tr><th scope="row">{k}</th><td class="c-them"><span class="cell">{x}<span>{a}</span></span></td><td class="c-us"><span class="cell">{c}<span>{b}</span></span></td></tr>' for k, a, b in rows)
    return f"""
<table class="compare">
  <caption class="visually-hidden">Three separate vendors compared with Logos</caption>
  <thead><tr><td></td><th scope="col" class="c-them">Three vendors</th><th scope="col" class="c-us">Logos</th></tr></thead>
  <tbody>{body}</tbody>
</table>"""
