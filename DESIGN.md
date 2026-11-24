# Logos Digital Agency — DESIGN.md (locked)

## Directions considered
- **A. The search result** — white canvas, serif headlines, hero graphic is a phone showing a Google-style local search with "Your business" at #1. Signature: the query types itself and the listing appears. Grounded in: every customer starts with words in a search bar (Logos = word).
- **B. The audit report** — hero shows the actual deliverable: a Logos-letterhead audit scorecard, marked SAMPLE. Grounded in: the audit is the whole sales engine; show the product (Adaptive's move).
- **C. The map pack** — a stylized New Jersey map as the signature, pins for counties, phone with the 3-pack. Grounded in local SEO, but NJ outlines are the first thing every NJ business does.

**Chosen: A for the hero, B as the second screen.** Hero = the offer (headline + 2-field form) next to the outcome (your business at #1). Immediately after = what you get (the report). Both are interface cards drawn in the brand palette; that card language repeats on service pages (search snippet / article card / Meta ad card) and Who We Serve (search bars with real NJ queries). C is reduced to a line of NJ town names in the queries and the footer.

"Would I build this for any similar agency?" — the typed search is specific to an SEO shop whose name means *word*; the queries are real NJ searches; the report is Michael's actual deliverable; the founder is the only face on the site. Removed: eyebrow labels, accent-colored words, icon-card grids, numbered markers except in the real 5-step sequence, dark gradient hero, blobs/glows.

## Color tokens (every color has one job)
| Token | Hex | Job |
|---|---|---|
| --paper | #FFFFFF | Canvas |
| --tint | #EEF3F9 | Alternate bands, input fills, mock map |
| --tint-2 | #DDE6F1 | Mock map roads, subtle fills |
| --ink | #1A1C20 | Headings and body text (logo black) |
| --ink-2 | #4B5668 | Secondary text (blue-tinted grey, 7:1 on white) |
| --blue | #3167AA | Brand blue from the logo: links, "your business" highlight, secondary buttons |
| --blue-deep | #24508A | Link/button hover |
| --blue-soft | #9DBBE3 | Secondary text on navy (tinted from the hue, not grey) |
| --navy | #0F2440 | Dark bands: how-it-works, closing CTA, footer, phone bezel |
| --cta | #1A7F4B | ONLY the Free SEO audit buttons (hover #136339). Was red #C8102E until v1.2 — Michael asked for green. 5.0:1 with white text |
| --red | #C8102E | Form errors only |
| --rule | #D6DEE8 | 1px borders and dividers |
| --ok | #2F855A | Report mock: "Strong" |
| --warn | #B7791F | Report mock: "Fix first" / "Opportunity" |
| --focus | #3167AA | 2px focus ring, 2px offset |

## Type
- Display: **Newsreader** (variable, opsz + wght) 500 — the Times New Roman spirit Michael asked for, sharpened for screens. Headings use optical size automatically; tracking -0.015em on display sizes, never tighter than -0.02em.
- Body / UI: **IBM Plex Sans** 400 / 500 / 600 — sturdy, slightly engineered, reads as "reason".
- Scale: 64 (hero, 56 on tablet, 40 on phone) · 44 · 32 · 24 · 20 · 17 body · 15 small · 13 micro (labels in mocks only).
- Line heights: display 1.05–1.1, headings 1.15, body 1.55.
- Body measure ≤ 62ch. No all-caps labels anywhere in page copy (mock UI chips may use 13px caps-free text).

## Spacing (8-based)
8 · 16 · 24 · 32 · 48 · 64 · 96 · 128. Section padding 96 desktop / 64 phone. Heading margin-top > margin-bottom (48 above, 16 below). Tight inside groups (8/16), generous between (48+).

## Shape and elevation
- Radius: 6px controls and inputs, 12px cards and mock panels, 36px phone frame. Pills only for the small chips inside mocks.
- Elevation: **1px borders only** (--rule). No box-shadows. Depth comes from color blocking (tint and navy bands) and the ink bezel on the phone.

## Imagery
- Michael's headshot (supplied), WebP, two sizes. Cropped portrait, neutral grey background kept.
- Logo: supplied "Elegant Interlocked LD" — processed to transparent PNG lockups (dark for white, white for navy).
- All other visuals are code-drawn interface cards in the palette: search result, audit report, article card, Meta ad card, search bars. Every illustrative business is labeled sample / illustrative. No stock photos, no generated people, no decorative illustration.

## Icons
Inline SVG, 1.5px stroke, round caps, currentColor. Only: search, phone, check, chevron, plus/minus, arrow-right (only on the sticky bar and primary links, not every link), map pin, menu/close.

## Motion
One orchestrated moment: the hero search panel on load — query types (1.2s), results slide in (0.4s), "Your business" highlights and its pin settles (0.3s). Nothing else animates on scroll. Interactions that answer a click animate 180ms ease-out (accordion, dropdown, mobile menu). `prefers-reduced-motion`: show final state, no transitions.

## Copy voice
Plain words, active voice, sentence case. Specific: New Jersey towns, Michael's name, 48 hours, "you work with me". Buttons say what happens: "Get my free audit", "Call 908-809-2052", "Book a call". Banned: unlock, elevate, transform, seamless, empower, supercharge, cutting-edge, one-stop shop, "in today's…". Never invent stats, reviews, clients, prices or certifications.

## Browser surfaces
`::selection` blue on white text; focus ring --focus; caret-color --blue; underline-offset 3px; scrollbar colors on navy bands via `scrollbar-color`.

## States
Buttons: hover, focus-visible, active, disabled, loading ("Sending…"). Inputs: focus, invalid, filled. Forms: inline error, success (thank-you page). Accordion: open/closed. Nav: current page underlined.

## Small-business basics
Click-to-call everywhere the number appears · sticky mobile bar (Call · Free SEO audit) · form in the hero · NAP in footer · WebP + lazy loading · meta titles/descriptions/canonicals · ProfessionalService + Person + FAQPage + Service schema · favicon set · 404 · thank-you page with conversion hooks.

## v1.1 changes (Elisha's reference screenshot, Oct 16)
- Eyebrow label above each page H1 (blue, letter-spaced caps) — requested by Elisha; Impeccable flags it as kicker-above-heading, kept on purpose.
- Hero and inner page heroes: soft white-to-pale-blue gradient band. Headings now navy (#0F2440).
- Hero form sits in a white card (16px radius, soft shadow). Phone mock sits on a pale-blue rounded backdrop with a soft blue glow and drop shadow.
- Elevation updated: floating cards (hero form, report, mocks, phone) use a soft shadow; everything else stays 1px borders.
- Header CTA is outlined red; solid red stays on form submit buttons. Header CTA hidden under 900px since the sticky bar carries it.
- Trust strip: navy band, white text, filled light-blue check icons.
- Mobile: 20px gutters, 36px H1, 56px section padding, compact phone mock, 2x2 trust strip, 260px founder photo, 2-column footer, audit page shows the form before the sample report.

## v1.2 changes (Oct 19 — Michael's notes + phone pass)
- Michael: consultation is a **30-minute** call everywhere (was 15). Sub-headings, card labels, nav/menu/footer links and checklist labels are **Title Case** ("Home Services", "Law Firms", "Content Marketing") via `src/titlecase.py` in the build; H1/H2 sentence headlines, summaries and button labels stay as written. Free audit buttons are **green** (`--cta`), header button is solid green.
- Home "Three vendors. Nobody steering." — the 3-box flowchart is replaced by a plain comparison table (Three vendors vs Logos: who you call / invoices / reports / who's steering). Reads in two seconds on any screen.
- Phone pass (≤760px), from NN/g, Baymard, web.dev, Apple HIG and WCAG 2.2 research:
  - Heading before visual everywhere (service rows, Who We Serve sections); duplicate labels removed.
  - Hero phone mock becomes a short result card under the form; the form's button sits in the first screen.
  - "What's in the audit": the sample report is the list on phones (checklist hidden — it repeated the report), CTA follows the report.
  - Service mocks trimmed (skeleton bars removed, shorter ad image). Home page went from ~9,570px to ~8,360px tall at 390px.
  - Body 17px; every input 16px (stops iOS zoom-on-focus); buttons full-width, two buttons split the row evenly.
  - Labeled "Menu"/"Close" button; header tucks away on scroll-down and comes back on scroll-up.
  - Bottom Call / Free SEO audit bar slides in only after the hero is off-screen, and gets out of the way at the closing form, the audit form and the footer.
  - Founder photo is a full-width 5:4 crop; footer links have 40px+ tap targets; long emails break after the @.
  - `text-wrap: balance` on headings, `pretty` on paragraphs.
  - Checked for horizontal overflow at 360 / 390 / 430 / 1440 on all 14 pages.

## v1.4 changes (Oct 19 — security pass + homepage middle)
**Security**
- Every page has a Content-Security-Policy (`<meta>`, built from `CSP` in `source/partials.py`): only the site's own scripts run; the one inline line is allowed by its SHA-256 hash, computed at build time. Injected scripts are refused (tested).
- `netlify.toml` adds HSTS (1 year, no includeSubDomains so Michael's email/other subdomains aren't affected), Permissions-Policy (camera/mic/location/payment/USB off), Cross-Origin-Opener-Policy; `noindex` header on `/audit-builder/*` and `/thank-you*`; `/netlify.toml` itself returns 404.
- Forms: honeypot can't be autofilled or tabbed into (a browser autofilling it would have silently dropped a real lead); max lengths on every field.
- Audit Builder: jsPDF 2.5.1 → 4.2.1 (old version has published security advisories); its own strict CSP (no network connections at all); backup files are cleaned on restore (only plain text in known fields) and saved-audit IDs are escaped.
- Privacy/Terms dated October 2026 (said November — a future date).
- **Adding tracking later:** put tag code in `assets/js/*.js` files (inline scripts are blocked), set `TRACKING_ON = True` in partials.py, rebuild. That allows Google Tag Manager/Analytics and Meta Pixel domains.

**Homepage middle**
- New order: Hero → trust → What's in the audit → **What we do → Three vendors vs Logos** → Who we serve → Old website → How it works → Founder → FAQ → closing. The vendor table now comes right after the three services it's comparing ("Most small businesses buy these from three people…"). Bands still alternate white / tint.
- What's in the audit: the left-hand checklist repeated the sample report beside it (and didn't match it — no Reviews). Replaced by what you *get*: Reviewed personally · Plain English · No obligation (same wording as the Free Audit page).
- What we do: three side-by-side cards on desktop (picture on top, text under, CSS subgrid keeps headings aligned) instead of three tall rows. Desktop home ~7,360 → ~6,830px. Phone/tablet layout unchanged.
- Color jobs: How it works step 1 is white, not green — green is only for buttons you click. Footer is deep navy (#0A1A30) instead of charcoal, so it doesn't make a seam under the navy closing band.
- Old website lists shortened so they don't wrap on phones ("Clunky on phones", "Invisible to AI"); its link is bold like every other section link. Phone comparison table header stays on one line.
- CSS/JS links carry `?v=1.4` (`ASSET_VER` in partials.py). Assets are cached for a year, so without this, returning visitors would keep seeing the old styles. **Bump it every release.**

## v1.5 changes (Oct 19 — shorter homepage)
- Elisha: homepage was too much scrolling (11 sections, ~1,250 words). Now 6: Hero → trust → What we do → Start with a free audit → Founder → closing.
- "How it works" folded into the audit section as 3 numbered steps (Free audit / Short call / A plan you can read).
- "What we do" intro now carries the three-vendors line and a "See who we serve" link (query cards removed from home; Who We Serve page unchanged).
- Moved to Services: "Three vendors. Nobody steering." table and "Old website. New era." (replaces the small "Website looking dated?" note). `vendors_compare()` now lives in partials.py.
- FAQ removed from home (all 13 questions are on faq.html with its own FAQPage schema); founder section links to it. Founder text shortened to one line.
- Below 1024px the homepage service cards drop their pictures (Services page keeps them); 3 text columns on tablet.
- Heights: desktop 1440 ~6,830 → ~4,100px; phone 390 → ~5,450px; tablet 768 → ~5,500px. No overflow 360–1440, no console errors.
- `build.py` accepts `OUT=...` env var. `ASSET_VER = "1.5"`. Zips: `logos-site-v1.5-FULL-for-launch.zip`, `logos-site-v1.5-PREVIEW-no-audit-builder.zip`.

## v1.6 changes (Oct 19 — visual rhythm pass, no copy changes)
- Elisha: site read as monotone — white and gray, every section the same heading-plus-card recipe, gray placeholder bars everywhere, no color until the footer. Wordiness was fine (~550 words on home incl. nav/footer), so copy is untouched.
- **Section backgrounds you can see.** Home now goes hero (light) → trust (navy) → What we do (white) → **Start with a free audit (navy)** → Founder (tint) → closing (navy). The tint band is `--band #E4ECF6` (was #EEF3F9, too close to white). `band-tint` is used site-wide, so every inner page picks this up.
- **Mock-ups in real colors, real words.** Google result: green URL, Google-blue title, gold stars "4.9 (112) · Open now", one line of description. Blog card: an excerpt and ranking chips "#1 / #2 / #3" in green. Facebook ad: terracotta avatar, sky-and-lawn "photo" with a sun, Facebook-blue button, reactions line. Audit card: brighter Fix first / Opportunity / Strong badges and a **score ring (41 of 100)** in place of the "Sample" tag.
- **Layout rhythm.** Founder block is narrower and centered (max 1040px) with an offset tint block behind the photo. Services page rows alternate sides (`.svc-zig`).
- **Quiet motion.** Elements tagged `rv` at build (`_REVEAL` list in build.py) fade up once when they scroll into view; service cards stagger; audit card rows slide in one at a time and the badges pop; the score ring draws and counts 0 → 41; steps count in; mock cards lift 3px on hover. `site.js` marks everything already on screen as `is-in` *before* adding `rv-ready` to `<html>`, so there's no flash on load — and if site.js ever fails to load, nothing is hidden. All of it is off under `prefers-reduced-motion`. No inline scripts (CSP unchanged).
- Heights: desktop 1440 ~3,930px; phone 390 ~5,250px. No overflow 390–1440, no console errors. `ASSET_VER = "1.6"`. Zips: `logos-site-v1.6-FULL-for-launch.zip`, `logos-site-v1.6-PREVIEW-no-audit-builder.zip`.

## v1.7 changes (Oct 20 — blog Michael can run himself)
- **Research basis:** small-business/agency blogs work best as a plain "Blog" link in the main nav, a short "latest posts" block near the bottom of the home page, an author byline with photo + bio on every post (Google's guidance: name the author, link a bio page, BlogPosting + Person markup), one clear next step at the end of a post, related posts, and a reading column of ~65–75 characters. Categories/filters only once there are enough posts to need them.
- **Placement, without crowding:** nav gets one word ("Blog", between About and FAQ); footer Company column gets "Blog". Home gets one light section between Founder (tint) and the closing band (navy): heading left, the **2** newest posts as text rows right (no pictures), so the rhythm stays light → tint → white → navy. Content Marketing page gets the same block with 3 posts ("Read our own blog."), since Michael's own posts are the proof of that service. None of this renders until a post is published.
- **Blog page (/blog/):** short page hero, then the newest post as a wide featured card, the rest in a 3-up grid (2-up when that balances better; 2 posts = side by side, no "featured"). Topic chips appear at 6+ posts.
- **Card cover without stock photos:** a navy panel with faint map roads and a white search bar showing the search the post answers ("google business profile tips") — the same idea as the hero phone. Posts without a search phrase show the title in serif instead. If Michael uploads a photo, it's used instead (cropped 16:9; 2:1 on phones).
- **Post page:** light gradient header (breadcrumb Blog / Topic, H1, summary, byline with photo, date, minutes to read); reading column 46rem, 19px Plex / 1.72 (17px on phones), Newsreader H2s, blue list markers, quotes as a tinted note, tables in a bordered box that scrolls sideways on phones. Wide screens get a sticky sidebar: "In this post" (follows along as you read) + a navy Free SEO audit card. After the article: share row (LinkedIn, Facebook, Email, Copy link — plain links, no tracking scripts), author box, "Keep reading" on tint, then the standard closing form (its hidden `source` is `blog-<post>` so Michael can see which post brought a lead).
- **Share images:** each post gets a 1200×630 image at build (navy, roads, logo, search bar, title, Michael's byline) — or his cover photo — so links look right on Facebook, LinkedIn and texts.
- **SEO plumbing:** BlogPosting + BreadcrumbList JSON-LD, Blog schema on /blog/, `og:type=article`, RSS at /blog/feed.xml, sitemap entries with post dates, drafts `noindex`.
- **Michael's own words are never restyled:** Title Case (titlecase.py) and smart reveals skip the article body; curly quotes are applied to titles/summaries typed with straight ones.
- **Editor (/admin):** Sveltia CMS, fields in the order he needs them: Show on the website (off = draft), Title, Short summary, Topic, Post (bold/italic/link/H2/H3/lists/quote/image/table only), Publish date, then optional Search phrase, Cover photo + description. Photos are converted to WebP (max 1800px) in his browser before upload. Preview pane uses the site's fonts and colors.
- **Header fix (all pages):** 1024–1279px showed "Who We Serve" and the phone number wrapping (already in v1.6). There the phone becomes an icon button and nav labels never wrap.
- `ASSET_VER = "1.7"`. No overflow 360–1440 on all 17 pages, no console errors.

## v1.9 (Nov 24 2026) — one page per industry
- Michael asked for each "Who we serve" item to be its own page, and for no "small business" wording anywhere (he plans to grow past small clients).
- `source/page_industries.py`: the `INDUSTRIES` list drives the 8 pages (plumbers, hvac, roofers, electricians, law-firms, dentists, medical-practices, local-service-businesses), the 2-column dropdown, the mobile menu and the overview cards. Copy is a starter — Michael will decide what each page says.
- Page pattern: hero with a Maps-style result for that trade's search → "How Logos helps …" (4 items) → "Searches worth winning" (3 searches) → other industries chips → closing form (`source=<slug>-closing`).
- who-we-serve.html is now an overview: industry cards + "Just starting out" + what clients have in common.
