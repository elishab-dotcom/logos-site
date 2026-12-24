from partials import *
from phone import phone_mock
import partials as _p, blog
from html import escape
from page_misc import FAQ_ALL
import sections as sec


def directory(data):
    from page_industries import INDUSTRIES
    entries = "".join(
        f'<li><a href="{item["slug"]}.html"><span>{item["name"]}{ICONS["arrow"]}</span>'
        f'<p>{escape(data["sectors"][item["name"]])}</p></a></li>'
        for item in INDUSTRIES
    )
    return f"""
<section class="feature band-tint" id="industries">
  <div class="wrap">
    <div class="feature-heading">{sec.major(data["industries"])}</div>
    <ul class="sector-links">{entries}</ul>
    <a class="btn btn-outline" href="who-we-serve.html">{escape(data["industries_link"])}</a>
  </div>
</section>"""


def build():
    data = sec.load("home")
    services = data["services"]
    title = "SEO & Digital Marketing for NJ Businesses | Logos"
    desc = "Free SEO audit for your New Jersey business, reviewed within 48 hours. SEO and Meta advertising with founder Michael Lopez."
    home_styles = f'<link rel="stylesheet" href="assets/css/home.css?v={ASSET_VER}">'
    html = head(title, desc, "index.html", ld(ORG), extra_head=home_styles)
    html += header("index.html")
    html += f"""
<section class="hero">
  <div class="wrap">
    <div>
      <p class="eyebrow">{escape(data["label"])}</p>
      <h1>Free SEO audit for your <span>New&nbsp;Jersey</span> business.</h1>
      <p class="lede">See exactly where you show up on&nbsp;Google — and what’s holding you back.</p>
      <div class="reviewer">
        <img src="assets/img/michael-lopez-square-400.webp" alt="" width="50" height="50">
        <p>Reviewed personally by <a href="about.html">Michael Lopez</a><br>Get your report within <b>48 hours.</b></p>
      </div>
      <div class="hero-form">
        {audit_form("inline", "home-hero")}
        <div class="audit-note"><span><svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" fill="none" aria-hidden="true"><path d="M12 2.5c-3.5 2-6.5 2.6-8 2.8v6.1c0 5 3.4 8 8 10.3 4.6-2.3 8-5.3 8-10.3V5.3c-2-.2-5-1-8-2.8Z"/><path d="m8.4 11.8 2.6 2.6 4.8-5"/></svg>{escape(data["note"])}</span>
          <button class="sample-link" type="button" aria-haspopup="dialog" aria-controls="audit-example"><svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" fill="none" aria-hidden="true"><path d="M14 2H5a1 1 0 0 0-1 1v18a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1V8Zm0 0v6h6M8 12h8M8 16h6"/></svg>See a sample audit</button>
        </div>
      </div>
    </div>
    <div class="hero-visual">
      {phone_mock()}
    </div>
  </div>
</section>

<section class="trust" aria-label="Why Logos">
  <div class="wrap">
    <ul>
      <li><svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" fill="none" aria-hidden="true"><path d="M20 10c0 5.8-8 12-8 12S4 15.8 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.6"/></svg> Based in New Jersey</li>
      <li><svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" fill="none" aria-hidden="true"><circle cx="9" cy="7.3" r="3.8"/><path d="M2 21v-1.5a6.4 6.4 0 0 1 6.4-6.4h1.2a6.4 6.4 0 0 1 6.4 6.4V21m0-17.5a3.8 3.8 0 0 1 0 7.2M18 14a6 6 0 0 1 4 6.4"/></svg> Work Directly with Michael</li>
      <li><svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" fill="none" aria-hidden="true"><rect x="4" y="2.5" width="16" height="19" rx="2"/><path d="M8 16v-3m4 3V8m4 8v-5"/></svg> Reports in Plain English</li>
      <li><svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="9.6"/><path d="M12 6.7v5.5l3.7 2.2"/></svg> Honest Timelines</li>
    </ul>
  </div>
</section>

<nav class="service-links home-index" aria-label="On this page">
  <div class="wrap">
    <details>
      <summary>On this page {ICONS["chevron"]}</summary>
      <a href="#approach">Our approach</a>
      <a href="#services">Services</a>
      <a href="#why-marketing">Why digital marketing matters</a>
      <a href="#industries">Who we serve</a>
      <a href="#why-logos">Why choose Logos?</a>
      <a href="#process">Our process</a>
      <a href="#questions">FAQ</a>
    </details>
  </div>
</nav>

<section class="feature" id="approach">
  <div class="wrap editorial">
    <div>{sec.major(data["intro"][:2])}</div>
    <div>{sec.paragraphs(data["intro"][2:])}</div>
  </div>
</section>

<section class="feature band-tint" id="services">
  <div class="wrap">
    <div class="feature-heading">{sec.major(services[:2])}</div>
    <div class="service-pair">
      <article>
        {sec.example(mock_snippet(), "Sample search result")}
        <h3>SEO</h3>
        <p>{escape(services[2])}</p>
        <a class="text-link" href="seo.html">How SEO works at Logos {ICONS["arrow"]}</a>
      </article>
      <article>
        {sec.example(mock_ad(illustrated=True), "Sample Facebook ad")}
        <h3>Meta Ads Management</h3>
        <p>{escape(services[3])}</p>
        <a class="text-link" href="meta-ads.html">How Meta Ads work at Logos {ICONS["arrow"]}</a>
      </article>
    </div>
  </div>
</section>

{sec.story(data["matters"], "why-marketing")}
{directory(data)}

<section class="feature" id="why-logos">
  <div class="wrap editorial">
    <div class="anchor-copy">{sec.major(data["why"])}</div>
    {sec.definitions(data["values"])}
  </div>
</section>
{sec.timeline(data)}

<section class="section band-navy audit-band">
  <div class="wrap split split-5-7 audit-split">
    <div class="rv">
      <h2>Start with a free audit.</h2>
      <p class="lede">A one-page report on your website, in plain English. Where you rank, what’s broken, and the three fixes that matter most.</p>
      <div class="actions hide-sm" style="margin-top:var(--s4)">
        <a class="btn btn-cta" href="free-audit.html">Get my free audit</a>
        <span class="or">Reviewed within 48 hours</span>
      </div>
    </div>
    <div class="report-col">
      {report_mock()}
      <div class="actions show-sm">
        <a class="btn btn-cta" href="free-audit.html">Get my free audit</a>
        <span class="or">Reviewed within 48 hours</span>
      </div>
    </div>
  </div>
</section>

<section class="section band-tint">
  <div class="wrap founder">
    <div class="founder-photo rv">
      <img src="assets/img/michael-lopez-800.webp" srcset="assets/img/michael-lopez-480.webp 480w, assets/img/michael-lopez-800.webp 800w, assets/img/michael-lopez-1200.webp 1200w" sizes="(max-width: 1023px) 90vw, 440px" width="800" height="1000" alt="Michael Lopez, founder of Logos Digital Agency" loading="lazy">
    </div>
    <div>
      <h2 class="rv">You’ll work with me, not an account manager.</h2>
      <p class="lede rv">I’m Michael Lopez. I do the strategy, review every deliverable, and answer the phone.</p>
      <p class="word"><b>logos</b> <i>Greek · word, reason. Marketing with reason.</i></p>
      <div class="actions" style="margin-top:var(--s3)">
        <a class="btn btn-outline" href="about.html">More about Logos</a>
        <a class="btn btn-blue" href="tel:{PHONE_TEL}">{ICONS['phone']} Call {PHONE}</a>
      </div>
      <p class="muted founder-faq">Questions first? <a href="faq.html">Read straight answers</a>.</p>
    </div>
  </div>
</section>
"""
    # v1.7: latest posts (only appears once Michael has published one)
    html += blog.strip(_p.BLOG_POSTS, "From the blog.", "Plain-English advice from Michael on getting found on Google and getting the call.", "home-blog", limit=2)
    # The homepage describes two services and an optional content add-on.
    faq = {question: answer for question, answer in FAQ_ALL if "AI-assisted" not in question}
    faq["Can I do just one service?"] = (
        '<p>Yes. You can choose SEO, Meta Ads, or both. '
        '<a href="seo.html#content-marketing">Content marketing</a> is an optional add-on to SEO.</p>'
    )
    html += sec.questions("Frequently Asked Questions", faq.items())
    html += closing("Your customers are already searching.", f"Find out what they see. Free SEO audit, reviewed by Michael within 48 hours.", "home-closing", nj_map())
    html += f"""
<dialog id="audit-example" aria-labelledby="example-heading">
  <div class="example-heading">
    <div><div class="eyebrow">Sample report</div>
      <h2 id="example-heading">SEO visibility audit</h2>
      <p>Plumbing company in Somerset County, NJ</p>
    </div>
    <button type="button" aria-label="Close sample"><svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" fill="none" aria-hidden="true"><path d="m5 5 14 14M5 19 19 5"/></svg></button>
  </div>
  <div class="example-body">{report_rows()}
    <h3>Three fixes to start with</h3>
    <ol>
      <li>Update business hours and service categories on Google Maps.</li>
      <li>Give water heater repair its own page with the towns served.</li>
      <li>Compress the largest photos to speed up mobile loading.</li>
    </ol>
  </div>
  <div class="example-end"><button class="btn btn-cta" type="button">Request my free audit <svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" fill="none" aria-hidden="true"><path d="M4 12h15m-6-6 6 6-6 6"/></svg></button></div>
</dialog>
"""
    html += footer()
    return html
