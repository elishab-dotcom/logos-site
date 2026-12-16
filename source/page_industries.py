"""v1.9 (Nov 24 2026, updated Dec 16): one page per industry in the "Who we serve" menu (Michael's request).
Dec 15 list from Michael: doctors, law firms, dentists, HVAC, plumbers, roofers, electricians, auto repair,
plus "Local service businesses" and "Just starting out" as their own pages.
Starter copy — Michael will decide what each page should finally say. Edit the INDUSTRIES list below."""
from partials import *
from page_services import included, cta_row

# slug, menu label, menu sub-line, meta description, hero search, Maps-result title, Maps-result line, eyebrow noun,
# h1, lede, [(help heading, help text) x4], [searches x3], audit line
INDUSTRIES = [
  dict(slug="doctors", name="Doctors", sub="Primary care, specialists and medical offices",
    desc="SEO, content and Meta Ads for New Jersey doctors and medical practices. Help new patients find and choose you. Free audit in 48 hours.",
    query="primary care doctor accepting new patients", r_title="Your Practice — Primary Care in Westfield, NJ",
    r_desc="Accepting new patients. Same-week appointments, most insurance plans.",
    h1="Help new patients find your practice — and choose it.",
    lede="Patients search by specialty, location and insurance, then read reviews before they call. Logos helps New Jersey doctors and specialists show up for the right searches and make the next step easy.",
    help=[("Google Business Profile for each location", "Accurate hours, insurance details, photos and reviews for every office you run."),
          ("Pages for services and specialties", "Clear pages for what you treat and where, so patients find the right provider."),
          ("Plain-English patient content", "Answers to common questions, reviewed by your providers, that build trust before the first visit."),
          ("Ads for new services and locations", "Meta Ads for a new office, new provider or extended hours, within the platforms’ health advertising rules.")],
    searches=[("dermatologist near me", "Someone comparing who’s taking patients"), ("urgent care open now", "Needs to be seen today"), ("physical therapy westfield nj", "A referral checking you out")]),
  dict(slug="law-firms", name="Law Firms", sub="Practices that run on trust and referrals",
    desc="SEO, content and Meta Ads for New Jersey law firms. Be found while clients research their situation. Free audit reviewed in 48 hours.",
    query="estate planning attorney nj", r_title="Your Firm — Estate Planning Attorneys in Red Bank, NJ",
    r_desc="Wills, trusts and estate administration for Monmouth County families. Free consultation.",
    h1="Be the firm people find while they research their situation.",
    lede="People rarely hire a lawyer on impulse. They read, compare and ask around first. Logos helps New Jersey law firms show up during that research, with content that builds trust before the first consultation.",
    help=[("SEO for each practice area", "Pages for the cases you want — by practice area and by town — so the right people find the right page."),
          ("Content that answers real questions", "Plain-English answers to what clients ask in every first meeting, building authority before they ever call."),
          ("Google Business Profile and reviews", "A complete listing and steady reviews — often the first thing a referral checks."),
          ("Seminar and consultation ads", "Carefully targeted Meta Ads that promote a seminar or consultation, written with attorney advertising rules in mind.")],
    searches=[("divorce lawyer morristown", "Someone comparing local firms"), ("how much does a will cost in nj", "Researching weeks before they call"), ("personal injury attorney near me", "Ready to talk to someone now")]),
  dict(slug="dentists", name="Dentists", sub="General, cosmetic and specialty practices",
    desc="SEO, content and Meta Ads for New Jersey dental practices. Bring in new patients from the towns you serve. Free audit in 48 hours.",
    query="dentist open saturday edison nj", r_title="Your Practice — Family &amp; Cosmetic Dentistry in Edison, NJ",
    r_desc="New patients welcome. Saturday hours, most insurance accepted.",
    h1="Bring in new patients from the towns you serve.",
    lede="When someone moves to town or needs a new dentist, they search, check reviews and choose the practice that looks easiest to book. Logos helps New Jersey dental practices be that practice.",
    help=[("Google Business Profile and reviews", "Hours, insurance, photos and a steady flow of reviews — what patients look at before they call."),
          ("Pages for every service", "Implants, Invisalign, emergency visits and kids’ dentistry, each with its own page."),
          ("Answers to patient questions", "“How long does a crown take?” Content that puts nervous patients at ease before they book."),
          ("New-patient campaigns", "Meta Ads that promote a new-patient offer to families in your area.")],
    searches=[("emergency dentist near me", "Someone in pain, ready to book"), ("invisalign cost nj", "Researching a big decision"), ("kids dentist hoboken", "A parent comparing practices")]),
  dict(slug="hvac", who="HVAC companies", name="HVAC", sub="Heating, cooling and maintenance plans",
    desc="SEO, content and Meta Ads for New Jersey HVAC companies. Be the first call when the heat goes out or the AC quits. Free audit in 48 hours.",
    query="furnace repair near me", r_title="Your Business — Heating &amp; Cooling in Bridgewater, NJ",
    r_desc="Furnace, AC and heat pump service across central Jersey. Same-day appointments.",
    h1="Be the first call when the heat goes out.",
    lede="Heating and cooling searches spike with the weather, and the company at the top of Google Maps gets the call. Logos helps New Jersey HVAC companies stay there, season after season.",
    help=[("Google Business Profile and Maps", "A complete, active listing with the right categories, service area and steady reviews — so you show up on the coldest night of the year."),
          ("Pages for every service", "Repairs, installs, heat pumps and maintenance plans, each with its own page, so Google knows exactly what you do."),
          ("Seasonal content", "Answers to the questions homeowners ask every fall and spring, published before the rush."),
          ("Tune-up and install campaigns", "Meta Ads for tune-up specials before the first heat wave and the first cold snap.")],
    searches=[("ac not cooling near me", "The first hot week of summer"), ("heat pump installation nj", "A homeowner planning a big purchase"), ("furnace not turning on", "Searched before they decide who to call")]),
  dict(slug="plumbers", name="Plumbers", sub="Emergency calls, water heaters, drains",
    desc="Local SEO, content and Meta Ads for New Jersey plumbers. Show up first on Google Maps when homeowners need a plumber. Free audit in 48 hours.",
    query="emergency plumber near me", r_title="Your Business — Plumbing &amp; Heating in Somerville, NJ",
    r_desc="Same-day water heater repair across Somerset County. Licensed &amp; insured.",
    h1="Get the call when a pipe bursts in your service area.",
    lede="Most plumbing searches happen on a phone and end in a call within minutes. Logos helps New Jersey plumbers show up first — on Google Maps, in search and in front of homeowners in the towns you serve.",
    help=[("Google Business Profile and Maps", "Categories, service areas, hours, photos and reviews — the listing that decides who gets the emergency call."),
          ("Service and town pages", "Pages for the jobs you want more of — water heaters, drain cleaning, repiping — in the towns you actually drive to."),
          ("Answers to homeowner questions", "“Why is my water heater leaking?” Clear answers bring people to you before they need to call, and they remember you when they do."),
          ("Meta Ads by season and neighborhood", "Water heater and frozen-pipe offers in front of homeowners in your service area, right when they need them.")],
    searches=[("water heater repair near me", "Usually typed while the problem is happening"), ("drain cleaning somerville nj", "A homeowner comparing who’s close"), ("24 hour plumber edison", "Late at night, ready to call")]),
  dict(slug="roofers", name="Roofers", sub="Repairs, replacements and storm damage",
    desc="SEO, content and Meta Ads for New Jersey roofers. Earn trust before the estimate and show up when homeowners search. Free audit in 48 hours.",
    query="roof leak repair near me", r_title="Your Business — Roofing &amp; Gutters in Morristown, NJ",
    r_desc="Roof repair and replacement across Morris County. Free estimates, photos of every job.",
    h1="Show up when homeowners need a roofer they can trust.",
    lede="A roof is one of the biggest checks a homeowner writes. Before they call, they search, compare reviews and look at past work. Logos makes sure what they find is you.",
    help=[("Google Business Profile and reviews", "Photos of real jobs, a steady stream of reviews and a listing that shows up across the towns you cover."),
          ("Project and service pages", "Replacement, repair, gutters and storm damage — each with its own page and photos from your work."),
          ("Answers before the estimate", "“How long does a roof last?” “Does insurance cover storm damage?” Content that builds trust before you ever show up."),
          ("Meta Ads after storms and in the spring", "Put your name in front of the right neighborhoods when roofs are on people’s minds.")],
    searches=[("roof replacement cost nj", "Researching weeks before they call"), ("roofer near me", "Comparing reviews and photos"), ("storm damage roof repair", "Right after the storm")]),
  dict(slug="electricians", name="Electricians", sub="Panels, EV chargers, generators",
    desc="SEO, content and Meta Ads for New Jersey electricians. Win searches for panel upgrades, EV chargers and generators. Free audit in 48 hours.",
    query="electrician near me", r_title="Your Business — Electrical Contractor in Princeton, NJ",
    r_desc="Panel upgrades, EV chargers and generators across Mercer County. Licensed &amp; insured.",
    h1="Get found for the electrical work you want more of.",
    lede="From panel upgrades to EV chargers, homeowners search before they call an electrician. Logos helps New Jersey electricians win those searches and turn them into booked jobs.",
    help=[("Google Business Profile and Maps", "The right categories, service area, photos and reviews, so you show up when someone needs an electrician nearby."),
          ("Pages for your best jobs", "Panel upgrades, EV chargers, generators and lighting — pages built around the work with the best margins."),
          ("Answers to common questions", "“Do I need a permit for an EV charger in New Jersey?” Content that brings in people already planning a project."),
          ("Meta Ads for generators and EV chargers", "Promote the installs you want more of to homeowners in your area.")],
    searches=[("ev charger installation nj", "A new EV owner planning ahead"), ("panel upgrade cost", "Researching before the quote"), ("generator installer near me", "Usually right after an outage")]),
  dict(slug="auto-repair", name="Auto Repair", who="auto repair shops", sub="Repair shops, brakes, tires and inspections",
    desc="SEO, content and Meta Ads for New Jersey auto repair shops. Be the shop drivers find and trust when something goes wrong. Free audit in 48 hours.",
    query="auto repair near me", r_title="Your Shop — Auto Repair &amp; Service in Clifton, NJ",
    r_desc="Brakes, diagnostics and inspection repairs. Honest estimates, same-day service.",
    h1="Be the shop drivers call when the check-engine light comes on.",
    lede="When a warning light comes on or a car won’t start, drivers search for a shop nearby and pick the one with the best reviews. Logos helps New Jersey auto repair shops be that shop — and the one people come back to.",
    help=[("Google Business Profile and reviews", "Hours, services, photos of your shop and a steady flow of reviews — what drivers check before they pull in."),
          ("Pages for the work you want", "Brakes, diagnostics, transmissions, tires and inspection repairs, each with its own page so Google knows what you fix."),
          ("Answers to driver questions", "“Why is my check-engine light on?” “How much do brakes cost?” Content that brings drivers to you before they need a tow."),
          ("Meta Ads for seasonal service", "Winter tire, A/C and brake specials in front of drivers in the towns you serve.")],
    searches=[("check engine light diagnostic near me", "Worried, and ready to book"), ("brake repair clifton nj", "Comparing nearby shops"), ("failed nj inspection repair", "Needs it fixed before the deadline")]),
  dict(slug="local-service-businesses", who="local service businesses", name="Local Service Businesses", sub="Anyone customers search for before calling",
    desc="SEO, content and Meta Ads for New Jersey local service businesses. Get found, get trusted, get the call. Free audit in 48 hours.",
    query="house cleaning service morristown", r_title="Your Business — Home Cleaning in Morristown, NJ",
    r_desc="Weekly, biweekly and move-out cleaning across Morris County. Insured and background-checked.",
    h1="If your customers search before they call, we can help.",
    lede="Detailers, cleaners, landscapers, movers — any New Jersey business with local customers runs on the same three things: being found, being trusted and being easy to contact.",
    help=[("Google Business Profile and Maps", "The listing most local customers see first, set up and kept active."),
          ("A website that turns visits into calls", "Clear pages for what you do and where, with the next step obvious on every one."),
          ("Content that answers what customers ask", "The questions you hear every week, turned into pages people find on Google."),
          ("Meta Ads for your area", "Offers in front of the right people in the towns you serve, measured by real calls and forms.")],
    searches=[("auto detailing near me", "Comparing reviews before booking"), ("landscaper bridgewater nj", "Planning spring work"), ("moving company nj", "Getting quotes from a few companies")]),
  dict(slug="just-starting-out", name="Just Starting Out", who="new businesses", sub="New owners who want to look established",
    desc="Starting a business in New Jersey? Logos helps you plan your website, set up your Google listing and get found from the day you open.",
    query="bakery near me", r_title="Your Business — Bakery &amp; Café in Montclair, NJ",
    r_desc="Now open. Fresh bread, pastries and custom cakes. Order ahead for pickup.",
    h1="Look established from the day you open.",
    lede="First impressions happen online now, and your first customers will search before they visit. Logos helps new businesses in New Jersey start with a plan to get found, instead of fixing things later.",
    help=[("A website plan", "Michael helps you plan the site — pages, wording and what it needs to rank — and recommends web developers he trusts to build it at a fair price."),
          ("Google Business Profile from day one", "Your listing set up right the first time: categories, hours, photos and a plan for your first reviews."),
          ("Local SEO foundations", "The basics Google looks for, in place before you launch, so you aren’t starting from zero."),
          ("Launch ads for your area", "Meta Ads that let the neighborhood know you’re open, measured by real calls, visits and forms.")],
    searches=[("best pizza in montclair", "Locals ready to try somewhere new"), ("hair salon near me", "Someone new to town"), ("coffee shop open now", "Ready to walk in")]),
]
INDUSTRY_PAGES = [f"{i['slug']}.html" for i in INDUSTRIES]

def snippet(i):
    return f"""
<div class="mock mock-snippet" aria-hidden="true">
  <div class="srch">{ICONS['search']}<span class="srch-q">{i['query']}</span></div>
  <div class="result">
    <div class="url"><i class="fav">YB</i> yourbusiness.com</div>
    <div class="title">{i['r_title']}</div>
    <div class="stars"><span class="st">★★★★★</span> <b>4.9</b> (112) · <em>Open now</em></div>
    <div class="desc">{i['r_desc']}</div>
    <div class="pos"><i>1</i> Top result · Google Maps</div>
  </div>
</div>"""

def page_for(i):
    path = f"{i['slug']}.html"
    plain = i['name'].replace("&amp;", "&")
    title = f"Marketing for New Jersey {plain} | Logos Digital Agency"
    if len(title) > 60:
        title = f"Marketing for NJ {plain} | Logos"
    desc = i['desc']
    sld = ld({"@context": "https://schema.org", "@type": "Service", "name": f"Digital marketing for {plain}",
              "description": desc, "url": page_url(path), "provider": {"@id": SITE + "/#org"},
              "areaServed": {"@type": "State", "name": "New Jersey"}, "audience": {"@type": "Audience", "audienceType": plain}})
    sld += ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Who we serve", "item": page_url("who-we-serve.html")},
        {"@type": "ListItem", "position": 2, "name": plain, "item": page_url(path)}]})
    others = "".join(f'<a href="{o["slug"]}.html">{o["name"]}</a>' for o in INDUSTRIES if o is not i)
    html = head(title, desc, path, sld) + header(path)
    cards = "".join(f'<a class="query" href="free-audit.html"><span class="srch">{ICONS["search"]}<span class="srch-q">{q}</span></span><span class="q-note">{note}</span></a>' for q, note in i['searches'])
    html += f"""
<section class="page-hero">
  <div class="wrap">
    <div>
      <p class="eyebrow"><a href="who-we-serve.html">Who we serve</a> · {i['name']}</p>
      <h1>{i['h1']}</h1>
      <p class="lede">{i['lede']}</p>
      {cta_row()}
    </div>
    {snippet(i)}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>How Logos helps {i.get('who', i['name'].lower())}.</h2>
      <p>SEO, content and Meta Ads, run as one plan by Michael — not three vendors pointing in different directions.</p>
    </div>
    {included(i['help'])}
  </div>
</section>

<section class="section band-tint">
  <div class="wrap cols-2">
    <div>
      <h2>Searches worth winning.</h2>
      <p>A few of the searches your next customers are typing right now. The free audit shows where you stand on the ones that matter most to you.</p>
    </div>
    <div class="query-stack">{cards}</div>
  </div>
</section>

<section class="section other-ind">
  <div class="wrap">
    <h2 class="h3">Other industries we serve</h2>
    <div class="chips">{others}<a class="chip-all" href="who-we-serve.html">All industries {ICONS['arrow']}</a></div>
  </div>
</section>
"""
    html += closing("See where you stand today.", "Free SEO audit of your rankings, Maps listing and site, reviewed by Michael within 48 hours.", f"{i['slug']}-closing") + footer()
    return html

def builders():
    return {f"{i['slug']}.html": (lambda i=i: page_for(i)) for i in INDUSTRIES}
