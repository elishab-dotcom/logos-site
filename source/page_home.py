from partials import *
import partials as _p, blog


def faq_list(items):
    out = ['<ul class="faq">']
    for q, a in items:
        out.append(f'<li><details><summary>{q}{ICONS["plus"]}</summary><div class="answer">{a}</div></details></li>')
    out.append('</ul>')
    return "\n".join(out)


def build():
    title = "SEO & Digital Marketing for NJ Small Businesses | Logos"
    desc = "Free SEO audit for your New Jersey business, reviewed within 48 hours. SEO, content and Meta Ads under one strategy, run by founder Michael Lopez."
    html = head(title, desc, "index.html", ld(ORG))
    html += header("index.html")
    html += f"""
<section class="hero">
  <div class="wrap">
    <div>
      <p class="eyebrow">Local SEO · New Jersey</p>
      <h1>Free SEO audit for your New&nbsp;Jersey business.</h1>
      <p class="lede">See exactly where you show up on Google — and what’s holding you back. Reviewed personally by Michael within 48 hours.</p>
      <div class="hero-form">
        {audit_form("inline", "home-hero")}
        <p class="form-note">No obligation. No sales pitch. Or call <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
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
      <li>{ICONS['check_fill']} Based in New Jersey</li>
      <li>{ICONS['check_fill']} Work directly with Michael</li>
      <li>{ICONS['check_fill']} Reports in plain English</li>
      <li>{ICONS['check_fill']} Honest timelines</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>What we do.</h2>
      <p>SEO, content and Meta Ads, run as one plan — not three vendors who never talk. For New Jersey home services, law firms, dental practices and local businesses. <a href="who-we-serve.html">See who we serve</a>.</p>
    </div>
    <div class="svc-rows svc-grid">
      <div class="svc-row">
        {mock_snippet()}
        <div>
          <h3>SEO</h3>
          <p>Show up when someone nearby searches for what you do — on Google, Google Maps and, increasingly, in AI answers.</p>
          <a class="link" href="seo.html">How SEO works at Logos</a>
        </div>
      </div>
      <div class="svc-row">
        {mock_article()}
        <div>
          <h3>Content marketing</h3>
          <p>Articles that answer the questions your customers already type into Google — so they find you, trust you, and call.</p>
          <a class="link" href="content-marketing.html">How content works at Logos</a>
        </div>
      </div>
      <div class="svc-row">
        {mock_ad()}
        <div>
          <h3>Meta Ads management</h3>
          <p>Facebook and Instagram ads aimed at the right homeowners and patients, with tracking that shows what you got for the money.</p>
          <a class="link" href="meta-ads.html">How Meta Ads work at Logos</a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section band-navy audit-band">
  <div class="wrap split split-5-7 audit-split">
    <div class="rv">
      <h2>Start with a free audit.</h2>
      <p class="lede">A one-page report on your website, in plain English. Where you rank, what’s broken, and the three fixes that matter most.</p>
      <ol class="audit-gets audit-steps">
        <li><span class="n" aria-hidden="true">1</span><div><strong>Free audit</strong><span>Send your website. Michael reviews it personally within 48 hours.</span></div></li>
        <li><span class="n" aria-hidden="true">2</span><div><strong>Short call</strong><span>Walk through the findings and your goals. No obligation.</span></div></li>
        <li><span class="n" aria-hidden="true">3</span><div><strong>A plan you can read</strong><span>A custom proposal, then a plain-English report every month.</span></div></li>
      </ol>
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
    html += closing("Your customers are already searching.", f"Find out what they see. Free SEO audit, reviewed by Michael within 48 hours.", "home-closing", nj_map())
    html += footer()
    return html
