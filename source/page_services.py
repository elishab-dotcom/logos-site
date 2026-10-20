from partials import *
import partials as _p, blog

def included(items):
    out = ['<div class="included">']
    for h, p in items:
        out.append(f'<div><h3>{h}</h3><p>{p}</p></div>')
    out.append('</div>')
    return "\n".join(out)

def process(steps):
    return '<ol class="process">' + "".join(f"<li><span>{s}</span></li>" for s in steps) + "</ol>"

def service_ld(name, desc, path):
    return ld({"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc,
               "url": f"{SITE}/{path}", "provider": {"@id": SITE + "/#org"},
               "areaServed": {"@type": "State", "name": "New Jersey"}, "serviceType": name})

def cta_row(primary="Get my free audit", secondary="Book a call"):
    return f"""<div class="actions"><a class="btn btn-cta" href="free-audit.html">{primary}</a><a class="btn btn-outline" href="{BOOKING_URL}">{secondary}</a></div>"""

# ---------------- Services overview ----------------
def build_services():
    title = "Services: SEO, Content & Meta Ads for NJ Businesses | Logos"
    desc = "SEO, content marketing and Meta Ads management for New Jersey small businesses — three services, one strategy. Start with a free SEO audit."
    html = head(title, desc, "services.html") + header("services.html")
    html += f"""
<section class="page-hero no-visual">
  <div class="wrap">
    <div>
      <p class="eyebrow">Services</p>
      <h1>Three services. One plan.</h1>
      <p class="lede">SEO brings people who are already searching. Content earns their trust. Meta Ads reach the ones who aren’t searching yet. Most clients use all three; each can be scoped on its own.</p>
      {cta_row()}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="svc-rows svc-zig">
      <div class="svc-row">
        {mock_snippet()}
        <div>
          <h2 class="h3">SEO</h2>
          <p>Keyword research, audits, technical analysis, competitor gaps, internal linking and monthly reporting — including your Google Maps listing.</p>
          <a class="link" href="seo.html">SEO in detail</a>
        </div>
      </div>
      <div class="svc-row">
        {mock_article()}
        <div>
          <h2 class="h3">Content marketing</h2>
          <p>Planned, written, optimized and published articles built around what your customers search — plus fixes to the pages you already have.</p>
          <a class="link" href="content-marketing.html">Content marketing in detail</a>
        </div>
      </div>
      <div class="svc-row">
        {mock_ad()}
        <div>
          <h2 class="h3">Meta Ads management</h2>
          <p>Strategy, targeting, copy and creative, testing, conversion tracking and plain-English reporting for Facebook and Instagram. Ad spend is separate.</p>
          <a class="link" href="meta-ads.html">Meta Ads in detail</a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section band-tint">
  <div class="wrap split split-5-7 compare-split">
    <div class="section-head">
      <h2>Three vendors. Nobody steering.</h2>
      <p>Most small businesses buy these from three people who never talk to each other. Logos runs all three as one plan.</p>
    </div>
    {vendors_compare()}
  </div>
</section>

<section class="section">
  <div class="wrap split split-5-7 refresh-split">
    <div class="section-head">
      <h2>Old website. New era.</h2>
      <p>Customers decide in seconds whether you look legit, and AI search now picks who gets recommended. A dated site makes a good business look unofficial.</p>
      <p>Michael will tell you what yours needs and recommend web developers he trusts to build it right, at a fair price.</p>
      <a class="link" href="free-audit.html">See how your site measures up</a>
    </div>
    {then_now()}
  </div>
</section>

<section class="section band-tint">
  <div class="wrap cols-2">
    <div>
      <h2>Every engagement starts the same way.</h2>
      <p class="lede">With your business, your market and your goals — not a package. The free audit sets the baseline; a short call sets the plan.</p>
    </div>
    <div class="callout">
      <h3>What you can expect</h3>
      <p>A written proposal that lists what’s included and what isn’t. Honest timelines — SEO takes months, ads move faster. Reports you can read without a glossary. And one person, Michael, accountable for all of it.</p>
    </div>
  </div>
</section>
"""
    html += closing(source="services-closing") + footer()
    return html

# ---------------- SEO ----------------
def build_seo():
    title = "SEO for New Jersey Small Businesses | Logos Digital Agency"
    desc = "Local SEO for New Jersey plumbers, contractors, law firms and practices: keyword research, audits, Google Business Profile and plain-English reporting."
    html = head(title, desc, "seo.html", service_ld("SEO", desc, "seo.html")) + header("seo.html")
    html += f"""
<section class="page-hero">
  <div class="wrap">
    <div>
      <p class="eyebrow">SEO · New Jersey</p>
      <h1>Show up when New Jersey searches for what you do.</h1>
      <p class="lede">A plumber in Somerset County typing “emergency plumber near me.” A family in Edison looking for a dentist. SEO is how your business becomes the one they find.</p>
      {cta_row()}
    </div>
    {mock_snippet()}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>What’s included.</h2>
      <p>Analysis and prioritized recommendations are the core of the work. Straightforward edits are made within scope; large technical builds are scoped separately.</p>
    </div>
    {included([
      ("Keyword research and strategy", "What your customers actually type, what they mean by it, and which searches are worth going after first."),
      ("SEO audit and website analysis", "Where your site stands today — visibility, page structure, content and technical setup — before anything is recommended."),
      ("Local SEO and Google Business Profile", "Your Maps listing is where plumbers and dentists get calls. Categories, hours, photos, posts and consistency across the web."),
      ("Technical SEO analysis", "Crawling, indexing, broken links, redirects and site structure — the quiet problems that hold rankings back."),
      ("Competitor and content-gap analysis", "What your competitors rank for that you don’t, and the topics they’ve missed."),
      ("Internal linking", "How your pages connect, and which links help visitors and Google understand your site."),
      ("Monitoring and reporting", "Impressions, clicks and trends from Google Search Console, explained in plain English every month."),
      ("AI search readiness", "Clear answers, consistent business details and structured content so AI tools can cite you when people ask."),
    ])}
  </div>
</section>

<section class="section band-tint">
  <div class="wrap cols-2">
    <div>
      <h2>How it works.</h2>
      {process([
        "Establish a baseline: where your site stands today.",
        "Research keywords, competitors and technical issues.",
        "Prioritize the highest-value opportunities.",
        "Optimize agreed-upon content and make straightforward fixes.",
        "Monitor, report and refine the plan over time.",
      ])}
    </div>
    <div class="callout">
      <h3>A note on expectations</h3>
      <p>SEO doesn’t produce overnight results, and anyone who tells you otherwise is selling something. Meaningful improvement usually takes months. Logos won’t promise specific rankings or a set number of leads — but you will always know what’s happening and why.</p>
      <p>Complex technical fixes and development work are scoped separately rather than treated as unlimited inclusions.</p>
    </div>
  </div>
</section>
"""
    html += closing("See where you rank today.", f"Free SEO audit of your rankings, Maps listing and site, reviewed by Michael within 48 hours.", "seo-closing") + footer()
    return html

# ---------------- Content marketing ----------------
def build_content():
    title = "Content Marketing for NJ Small Businesses | Logos Digital Agency"
    desc = "SEO blog posts, content planning, on-page optimization and publishing for New Jersey small businesses — content built around what your customers search."
    html = head(title, desc, "content-marketing.html", service_ld("Content marketing", desc, "content-marketing.html")) + header("content-marketing.html")
    html += f"""
<section class="page-hero">
  <div class="wrap">
    <div>
      <p class="eyebrow">Content marketing</p>
      <h1>Answer the questions your customers are already asking.</h1>
      <p class="lede">Good content does two jobs at once: it helps you show up in search, and it gives people a reason to trust you before they call. At Logos, every article is tied to a search someone in New Jersey is actually making.</p>
      {cta_row()}
    </div>
    {mock_article()}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>What’s included.</h2>
      <p>Research, writing, optimization and publishing. You review anything before it goes live.</p>
    </div>
    {included([
      ("SEO blog posts", "Researched, written, optimized and published articles that target real searches — useful to the reader, not filler."),
      ("Content planning", "Topics chosen from keyword research, customer questions and gaps in your competitors’ content, so the blog builds toward something."),
      ("On-page optimization", "Titles, headings, meta descriptions, structure and internal links on the pages you already have."),
      ("Publishing in your CMS", "Uploaded and formatted in your website platform with metadata, alt text and links. When it goes live, it’s done right."),
      ("Content optimization", "Existing pages that can perform better get flagged and improved."),
      ("Human review", "AI speeds up the research and drafting. Michael checks every piece for accuracy, brand fit and whether it would actually help a customer."),
    ])}
  </div>
</section>

<section class="section band-tint">
  <div class="wrap cols-2">
    <div>
      <h2>How it works.</h2>
      {process([
        "Research the topic, the intent behind the search and the sources.",
        "Write and optimize for search without sacrificing accuracy or usefulness.",
        "Review for quality, brand fit and facts — with your input where it matters.",
        "Publish with proper headings, metadata, images and internal links.",
        "Verify the page and track how it performs.",
      ])}
    </div>
    <div class="callout">
      <h3>What’s not included</h3>
      <p>Blog writing and agreed-upon publishing are part of the service. New service pages, large website rewrites, custom design and complex development aren’t automatically included unless your proposal says so.</p>
    </div>
  </div>
</section>
"""
    # v1.7: proof — Michael's own posts (only once one is published)
    html += blog.strip(_p.BLOG_POSTS, "Read our own blog.", "Plain-English posts from Michael. The same kind of content we write for clients.", "content-blog")
    html += closing("Find the questions your site isn’t answering.", f"The free audit shows the searches you’re missing. Reviewed by Michael within 48 hours.", "content-closing") + footer()
    return html

# ---------------- Meta Ads ----------------
def build_meta():
    title = "Meta Ads Management for NJ Businesses | Logos Digital Agency"
    desc = "Facebook and Instagram ad management for New Jersey home services, practices and local businesses — strategy, targeting, creative, testing and conversion tracking."
    html = head(title, desc, "meta-ads.html", service_ld("Meta Ads management", desc, "meta-ads.html")) + header("meta-ads.html")
    html += f"""
<section class="page-hero">
  <div class="wrap">
    <div>
      <p class="eyebrow">Meta Ads management</p>
      <h1>Reach the right people in your area — this month, not next year.</h1>
      <p class="lede">SEO builds over time. Facebook and Instagram ads can put your offer in front of local homeowners and patients right now — a roofer’s free inspection, a dentist’s new-patient special, an attorney’s estate-planning seminar.</p>
      {cta_row()}
    </div>
    {mock_ad()}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>What’s included.</h2>
      <p>Strategy before spend. Your ad budget is separate from the management fee, and you keep ownership of your ad account.</p>
    </div>
    {included([
      ("Campaign strategy and setup", "Objective, structure, offer, audience and launch plan — agreed before anything goes live."),
      ("Audience research and targeting", "The right people for your business and your market, not a template applied to every client."),
      ("Ad copy and creative", "Messaging and creative concepts. Your proposal says whether Logos produces finished graphics or works from your assets."),
      ("Monitoring", "Spend, delivery and performance reviewed on an ongoing basis — issues flagged before they get expensive."),
      ("Testing and optimization", "Creative, messaging and audiences compared against each other, with changes based on results."),
      ("Conversion tracking and reporting", "Inquiries, leads and other actions measured where your setup allows. Clear summaries of spend, reach, clicks, conversions and what to do next."),
    ])}
  </div>
</section>

<section class="section band-tint">
  <div class="wrap cols-2">
    <div>
      <h2>How it works.</h2>
      {process([
        "Agree on the objective, audience, offer, budget and what success looks like.",
        "Build the campaign, copy, creative and tracking.",
        "Launch and verify that delivery and tracking work.",
        "Monitor, test and make justified adjustments.",
        "Report performance and recommend the next round.",
      ])}
    </div>
    <div class="callout">
      <h3>What’s not included</h3>
      <p>Your advertising spend is paid directly to Meta and is separate from the management fee. Landing pages, extensive creative production, complex tracking builds and extra campaigns are defined in your proposal.</p>
      <p>Results depend on the offer, the audience, the budget, the creative, your website and how quickly you follow up on leads.</p>
    </div>
  </div>
</section>
"""
    html += closing("Not sure ads are the right first move?", f"Start with the free audit. Michael will tell you where the fastest wins are — ads, SEO or both.", "meta-closing") + footer()
    return html
