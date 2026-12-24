from partials import *

import sections as sec
from html import escape


def build_about():
    data = sec.load("about")
    title = "About Logos Digital Agency | Michael Lopez, Founder | NJ"
    desc = "Logos Digital Agency is a New Jersey marketing agency run by founder Michael Lopez. Learn how we plan, manage and report on SEO and Meta Ads."
    person = ld({"@context": "https://schema.org", "@type": "Person", "name": "Michael Lopez", "jobTitle": "Founder",
                 "worksFor": {"@id": SITE + "/#org"}, "url": SITE + "/about", "image": SITE + "/assets/img/michael-lopez-800.webp",
                 "telephone": "+1-908-809-2052", "email": EMAIL})
    html = head(title, desc, "about.html", person) + header("about.html")
    html += f"""
<section class="page-hero about-top">
  <div class="wrap">
    <div>
      <p class="eyebrow">About Logos</p>
      <h1>{escape(data["intro"][0])}</h1>
      {sec.paragraphs(data["intro"][1:]).replace("Greek word logos,", "Greek word <i>logos</i>,")}
    </div>
    <img class="about-mark" src="assets/img/logo-mark-dark@2x.png" alt="" width="248" height="242">
  </div>
</section>

{sec.story(data["story"], "our-story")}

<section class="section band-tint">
  <div class="wrap founder">
    <div class="founder-photo">
      <img src="assets/img/michael-lopez-800.webp" srcset="assets/img/michael-lopez-480.webp 480w, assets/img/michael-lopez-800.webp 800w, assets/img/michael-lopez-1200.webp 1200w" sizes="(max-width: 1023px) 90vw, 440px" width="800" height="1000" alt="Michael Lopez, founder of Logos Digital Agency">
    </div>
    <div>
      <h2>Michael Lopez, founder.</h2>
      {sec.paragraphs(data["founder"])}
      <div class="actions" style="margin-top:var(--s3)">
        <a class="btn btn-blue" href="tel:{PHONE_TEL}">{ICONS['phone']} Call {PHONE}</a>
        <a class="btn btn-outline" href="mailto:{EMAIL}">Email Michael</a>
      </div>
    </div>
  </div>
</section>

<section class="feature" id="how-logos-works">
  <div class="wrap">
    <h2>{escape(data["works"])}</h2>
    {sec.definitions(data["values"])}
  </div>
</section>
{sec.explore(data)}
"""
    html += closing("Start with the free audit.", f"Michael reviews your site personally and gets back to you within 48 hours.", "about-closing") + footer()
    return html


def build_serve():
    # v1.9: overview page — each industry has its own page (see page_industries.py)
    from page_industries import INDUSTRIES
    title = "Industries We Serve in New Jersey | Logos Digital Agency"
    desc = "Logos works with New Jersey doctors, law firms, dentists, HVAC companies, plumbers, roofers, electricians, auto repair shops, local service businesses and new businesses."
    html = head(title, desc, "who-we-serve.html") + header("who-we-serve.html")
    cards = "".join(query_card(i["name"], i["query"], i["sub"] + f' <span class="q-more">See the page {ICONS["arrow"]}</span>', f'{i["slug"]}.html') for i in INDUSTRIES)
    html += f"""
<section class="page-hero no-visual">
  <div class="wrap">
    <div>
      <p class="eyebrow">Who we serve</p>
      <h1>Built for New Jersey businesses whose customers search first.</h1>
      <p class="lede">If people type what you do into Google before they call anyone, there’s a search, content and ads opportunity worth taking. These are the businesses Logos works best with.</p>
      <div class="actions"><a class="btn btn-cta" href="free-audit.html">Get my free audit</a><a class="btn btn-outline" href="{BOOKING_URL}">Book a call</a></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="serve-grid">{cards}</div>
  </div>
</section>

<section class="section band-tint">
  <div class="wrap cols-2">
    <div>
      <h2>What our clients have in common.</h2>
    </div>
    <ul class="checklist">
      <li>{ICONS['check']}<div><strong>Based in New Jersey</strong><span>Serving a local or regional market.</span></div></li>
      <li>{ICONS['check']}<div><strong>Want one plan</strong><span>Not three vendors pointing in different directions.</span></div></li>
      <li>{ICONS['check']}<div><strong>Want to understand the work</strong><span>What’s being done and why — not a report they can’t read.</span></div></li>
      <li>{ICONS['check']}<div><strong>Ready for a real strategy</strong><span>Not looking for a shortcut.</span></div></li>
    </ul>
  </div>
</section>
"""
    html += closing("Not sure you’re a fit?", f"Send your website. Michael will tell you honestly whether Logos can help — within 48 hours.", "serve-closing") + footer()
    return html
