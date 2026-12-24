from partials import *
import partials as _p, blog
import sections as sec
from html import escape

def included(items):
    out = ['<div class="included">']
    for h, p in items:
        out.append(f'<div><h3>{h}</h3><p>{p}</p></div>')
    out.append('</div>')
    return "\n".join(out)

def service_ld(name, desc, path):
    return ld({"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc,
               "url": f"{SITE}/{path[:-5] if path.endswith('.html') else path}", "provider": {"@id": SITE + "/#org"},
               "areaServed": {"@type": "State", "name": "New Jersey"}, "serviceType": name})

def cta_row(primary="Get my free audit", secondary="Book a call"):
    return f"""<div class="actions"><a class="btn btn-cta" href="free-audit.html">{primary}</a><a class="btn btn-outline" href="{BOOKING_URL}">{secondary}</a></div>"""

# ---------------- Services overview ----------------
def build_services():
    title = "Services: SEO, Content & Meta Ads for NJ Businesses | Logos"
    desc = "SEO, content marketing and Meta Ads management for New Jersey businesses — three services, one strategy. Start with a free SEO audit."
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
          <p>A premium add-on to SEO: planned, written, optimized and published articles built around what your customers search — plus fixes to the pages you already have.</p>
          <a class="link" href="seo.html#content-marketing">Content marketing add-on</a>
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
      <p>Most businesses buy these from three people who never talk to each other. Logos runs all three as one plan.</p>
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
    page = sec.load("seo")
    title = "SEO Services in New Jersey | Logos Digital Agency"
    desc = "Improve search visibility with local SEO, keyword research, technical analysis and ongoing optimization. Request your free New Jersey SEO audit."
    html = head(title, desc, "seo.html", service_ld("SEO", desc, "seo.html")) + header("seo.html")
    html += sec.service_start(page, sec.example(mock_snippet(), "Sample search result"), seo=True)
    html += f"""
<section class="feature" id="content-marketing">
  <div class="wrap editorial">
    <div>
      <p class="eyebrow">Optional SEO add-on</p>
      {sec.major(page["content"])}
    </div>
    <div>
      {sec.definitions(page["extras"])}
      <p class="scope">{escape(page["content_note"])}</p>
    </div>
  </div>
</section>"""
    html += sec.timeline(page) + sec.measurement(page)
    html += blog.strip(_p.BLOG_POSTS, "Read our own blog.", "Plain-English posts from Michael. The same kind of content we write for clients.", "content-blog")
    html += closing("See where you rank today.", "Free SEO audit of your rankings, Maps listing and site, reviewed by Michael within 48 hours.", "seo-closing")
    return html + footer()


def build_meta():
    page = sec.load("meta-ads")
    title = "Meta Ads Management Services in New Jersey | Logos Digital Agency"
    desc = "Reach new customers with Facebook and Instagram campaigns tailored to your New Jersey business. Schedule a free Meta Ads consultation."
    html = head(title, desc, "meta-ads.html", service_ld("Meta Ads management", desc, "meta-ads.html")) + header("meta-ads.html")
    html += sec.service_start(page, sec.example(mock_ad(illustrated=True), "Sample Facebook ad"), seo=False)
    html += sec.timeline(page)
    html += f"""
<section class="feature" id="exclusions">
  <div class="wrap editorial">
    <div>{sec.major(page["excluded"])}<p class="scope">{escape(page["scope_note"])}</p></div>
    {sec.definitions(page["exclusions"])}
  </div>
</section>"""
    html += sec.measurement(page)
    html += f"""
<section class="feature band-navy closing consult">
  <div class="wrap editorial">
    <h2>{escape(page["closing"][0])}</h2>
    <div>
      {sec.paragraphs(page["closing"][1:])}
      <a class="btn btn-cta" href="{BOOKING_URL}">{escape(page["button"])}</a>
    </div>
  </div>
</section>"""
    return html + footer(consult=True)
