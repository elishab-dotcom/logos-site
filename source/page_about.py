from partials import *

def build_about():
    title = "About Logos Digital Agency | Michael Lopez, Founder | NJ"
    desc = "Logos Digital Agency is a New Jersey marketing agency run by its founder, Michael Lopez. One strategy for SEO, content and Meta Ads — no silos, no overhead."
    person = ld({"@context": "https://schema.org", "@type": "Person", "name": "Michael Lopez", "jobTitle": "Founder",
                 "worksFor": {"@id": SITE + "/#org"}, "url": SITE + "/about.html", "image": SITE + "/assets/img/michael-lopez-800.webp",
                 "telephone": "+1-908-809-2052", "email": EMAIL})
    html = head(title, desc, "about.html", person) + header("about.html")
    html += f"""
<section class="page-hero no-visual">
  <div class="wrap">
    <div>
      <p class="eyebrow">About Logos</p>
      <h1>Marketing with reason.</h1>
      <p class="lede">Logos is a New Jersey digital marketing agency built on one idea: SEO, content and paid advertising should work together, not in silos. It’s run by the person you’ll actually talk to.</p>
      <p class="word"><b>logos</b> <i>Greek · word, reason</i></p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap founder">
    <div class="founder-photo">
      <img src="assets/img/michael-lopez-800.webp" srcset="assets/img/michael-lopez-480.webp 480w, assets/img/michael-lopez-800.webp 800w, assets/img/michael-lopez-1200.webp 1200w" sizes="(max-width: 1023px) 90vw, 440px" width="800" height="1000" alt="Michael Lopez, founder of Logos Digital Agency">
    </div>
    <div>
      <h2>Michael Lopez, founder.</h2>
      <p class="lede">Most small businesses end up with disconnected marketing — an agency on the ads, a freelancer on the blog, and nobody making sure any of it points the same way. I started Logos to fix that.</p>
      <p>I do the strategy, I review every deliverable, and I’m the one who picks up when you call. You get one plan, one point of contact and reports you can read without a glossary.</p>
      <div class="actions" style="margin-top:var(--s3)">
        <a class="btn btn-blue" href="tel:{PHONE_TEL}">{ICONS['phone']} Call {PHONE}</a>
        <a class="btn btn-outline" href="mailto:{EMAIL}">Email Michael</a>
      </div>
    </div>
  </div>
</section>

<section class="section band-tint">
  <div class="wrap cols-2">
    <div>
      <h2>Lean on purpose.</h2>
      <p class="lede">Logos is an AI-assisted agency. AI handles the research, analysis and busywork. Michael handles the strategy, and a person reviews everything before you see it.</p>
      <p>That means no layers of account managers and no padding on your bill to cover them. The efficiency goes back into the work.</p>
    </div>
    <div class="callout">
      <h3>How Logos works</h3>
      <ul class="checklist">
        <li>{ICONS['check']}<div><strong>One strategy</strong><span>SEO, content and ads pointed at the same goal: real inquiries.</span></div></li>
        <li>{ICONS['check']}<div><strong>Clear scope</strong><span>Every proposal says what’s included and what isn’t.</span></div></li>
        <li>{ICONS['check']}<div><strong>Honest timelines</strong><span>SEO takes months. Ads move faster. You’ll hear both.</span></div></li>
        <li>{ICONS['check']}<div><strong>Plain-English reporting</strong><span>What changed, what it means, what’s next.</span></div></li>
        <li>{ICONS['check']}<div><strong>New Jersey only</strong><span>Local businesses, local searches, local competition.</span></div></li>
      </ul>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap cols-2">
    <div>
      <h2>Who it’s for.</h2>
      <p class="lede">Small and local businesses throughout New Jersey — service companies, professional practices and growing businesses that need marketing to actually do something.</p>
      <a class="btn btn-outline" href="who-we-serve.html">Who we serve</a>
    </div>
    <div>
      <h2>Where it’s going.</h2>
      <p class="lede">Logos starts in New Jersey because that’s where it can do the best work. As clients grow, so does the plan — more services, deeper pages, and eventually more of the map.</p>
    </div>
  </div>
</section>
"""
    html += closing("Start with the free audit.", f"Michael reviews your site personally and gets back to you within 48 hours.", "about-closing") + footer()
    return html


def build_serve():
    title = "Who We Serve: NJ Home Services, Law Firms & Practices | Logos"
    desc = "Logos works with New Jersey home service companies, law firms, dental and medical practices and local businesses whose customers search before they call."
    html = head(title, desc, "who-we-serve.html") + header("who-we-serve.html")
    def industry(anchor, name, query, lede, body, fits, note):
        chips = "".join(f"<span>{f}</span>" for f in fits)
        return f"""
<article class="industry" id="{anchor}">
  {query_card(name, query, note, "free-audit.html")}
  <div>
    <h2>{name}</h2>
    <p class="lede">{lede}</p>
    <p>{body}</p>
    <div class="fits">{chips}</div>
  </div>
</article>"""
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
    {industry("home-services", "Home services", "water heater repair near me",
      "Plumbers, HVAC companies, roofers, electricians and other contractors who need to show up the moment a homeowner has a problem.",
      "Most of these searches happen on a phone and end in a call within minutes. Your Google Maps listing and a fast, clear website do most of the work; Meta Ads put seasonal offers in front of the right neighborhoods.",
      ["Local SEO", "Google Maps", "Meta Ads"], "Typed on a phone, usually while the problem is happening")}
    {industry("law-firms", "Law firms", "estate planning attorney nj",
      "Local practices that run on trust, reputation and being found for the right kind of case.",
      "Useful content builds authority before the first consultation. SEO puts you in front of people researching their situation, and carefully targeted ads can promote a seminar or consultation to local homeowners.",
      ["SEO", "Content", "Meta Ads"], "Typed by someone already researching their situation")}
    {industry("dental-medical", "Dental &amp; medical practices", "dentist open saturday edison nj",
      "Dentists, medical offices and specialists who need a steady flow of new patients from the towns they serve.",
      "Reviews, a complete Business Profile and pages that answer patient questions drive new-patient calls. Ads can promote a new-patient special to the local area.",
      ["Local SEO", "Content", "Meta Ads"], "Often searched in the evening, after work")}
    {industry("local-businesses", "Local service businesses", "auto detailing morristown",
      "Any New Jersey business that serves a local customer base and needs more of the right people to find it online.",
      "If your customers search before they call, the same plan applies: show up, earn trust, make the next step obvious — and measure what happened.",
      ["SEO", "Content", "Meta Ads"], "The search that happens right before the call")}
    {industry("new-businesses", "Just starting out", "bakery near me",
      "New owners who want to look established from day one.",
      "First impressions happen online now. Start with a professional website, a complete Google listing and a plan to get found. Michael helps you plan it, recommends web developers he trusts to build it at a fair price, and handles the marketing from there.",
      ["Website plan", "Google Maps", "Local SEO"], "Your first customers will search before they visit")}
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
