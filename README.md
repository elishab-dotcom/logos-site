# Logos Digital Agency — website (v1.7, Oct 20 2026)

Static site built by `source/build.py` into `logos-site/`. **v1.7 adds a blog Michael runs himself** at
logosdigitalagency.com/admin. For that to work, the site has to deploy from GitHub (Netlify runs the build
on every save). Drag-and-drop deploys still work for everything else, but posts saved at /admin only show up
on a GitHub-connected site.

## Blog setup (one time, ~30 minutes, before launch)
1. **GitHub repo.** Install GitHub Desktop → File → Add local repository → pick this `Logos site v1` folder →
   "create a repository" → Publish, **Private**. (`.gitignore` already keeps the old zips, screenshots and the
   Audit Builder out.) Note the name, e.g. `elisha-b/logos-site`.
2. **Point the editor at it.** In `logos-site/admin/config.yml`, change `repo: CHANGE-ME/logos-site` to that
   name. Commit + push.
3. **Netlify.** Add new site → Import from Git → GitHub → this repo. Netlify reads `netlify.toml`
   (build command, `logos-site` publish folder, Python 3.12). First deploy takes ~1 minute.
4. **GitHub login for /admin.** GitHub → Settings → Developer settings → OAuth Apps → New:
   Homepage `https://logosdigitalagency.com`, callback `https://api.netlify.com/auth/done`. Copy the Client ID
   and a new Client secret into Netlify → Site configuration → Access & security → OAuth → Install provider → GitHub.
5. **Michael.** He makes a free GitHub account; add him to the repo (Settings → Collaborators, **Write**).
   He signs in at /admin with "Sign In with GitHub". Give him `Michael - How to post on the blog.pdf`.
6. Domain, forms, etc. as below. At handoff, delete the `logos-site/audit-builder/` line in `.gitignore` and push.

**Cost:** each deploy uses 15 Netlify credits (free plan = 300/month, shared by every site on the account; sites
pause if it runs out). Publishing or editing a live post = one deploy. Saving a draft does **not** deploy
(`source/skip_build.py` skips it). If Michael posts a lot, the $9/mo Personal plan (1,000 credits) covers it.

**How it works:** the editor is Sveltia CMS (free, open source, pinned in `admin/index.html`). Posts are Markdown
files in `content/blog/` with `published: true/false`. `build.py` turns published ones into `blog/index.html`,
`blog/<post>.html`, `blog/feed.xml`, share images and sitemap entries, and only then adds Blog to the nav/footer,
the home page ("From the blog", 2 newest) and the Content Marketing page ("Read our own blog", 3 newest).
No published posts = no Blog links anywhere. Topic filter chips appear on /blog at 6+ posts.

**Starter drafts:** `content/blog/` has two drafts written for Michael to edit or replace (Google Business
Profile checklist; what a small business should blog about). They're `published: false`, so nothing shows on the
live site until he publishes. The PREVIEW zip shows them marked "Draft".

**Local build:** `pip install -r requirements.txt` then `python3 source/build.py`
(`SHOW_DRAFTS=1` includes drafts; `OUT=<folder>` builds somewhere else).

## Deploy (Netlify)
1. Netlify → Add new site → **Import from Git** (see Blog setup above). Drag-and-drop of the `logos-site` folder still works for a quick preview, but /admin can't publish on a drag-and-drop site.
2. Site settings → Domain management → add `logosdigitalagency.com` and `www`, point Michael's DNS at Netlify. HTTPS is automatic.
3. **Forms:** Netlify detects the two forms (`free-audit`, `contact`) on the first deploy. Site settings → Forms → Form notifications → add an email notification to michael_lopez@logosdigitalagency.com (and SMS if he wants). Turn on spam filtering (honeypot is already in the markup).
4. Clean URLs (`/seo`, `/free-audit`, …) are handled by `netlify.toml`. Internal links use `.html` so the site also works when opened straight from the folder.

## v1.7 (Oct 20) — blog
Uploads: `logos-site-v1.7-FULL-for-launch.zip` (no posts published yet, so no Blog links) and
`logos-site-v1.7-PREVIEW-with-blog-drafts.zip` (drafts shown so the blog can be reviewed on the preview site).
Also in v1.7: header fits at 1024–1279px (phone number becomes an icon there; it was wrapping in v1.6), phone
numbers in closing bands don't break across lines, COOP header is `same-origin-allow-popups` (GitHub sign-in popup).
Details in DESIGN.md → v1.7.

## v1.6 (Oct 19) — visual rhythm pass
Latest upload: `logos-site-v1.6-FULL-for-launch.zip` (preview site: `logos-site-v1.6-PREVIEW-no-audit-builder.zip`). Navy audit band, deeper tint, colored mock-ups, scroll-in motion. Details in DESIGN.md → v1.6.

## v1.4 (Oct 19) — security pass + homepage middle
Latest upload at the time: `logos-site-for-netlify-v1.4.zip`. `logos-site/` on disk now matches it exactly (incl. the newer images). Details in DESIGN.md → v1.4.
- Pages have a Content-Security-Policy. **Tracking code (GA4 / Google Ads / Meta Pixel) must go in a .js file, not inline** — then set `TRACKING_ON = True` in `source/partials.py` and rebuild.
- Bump `ASSET_VER` in `source/partials.py` on every release (CSS/JS are cached for a year).

## Before launch — fill these in
| Item | Where | What to do |
|---|---|---|
| Booking link | `src/partials.py` → `BOOKING_URL` (currently points to the Contact page) | Once Michael picks Calendly / Cal.com, set the URL and rebuild — every "Book a call" button updates. The Contact page's "Request a 30-minute call" is a mailto link until then. |
| Conversion tracking | `thank-you.html` (comment near the bottom), `<head>` of every page | Add GA4 / Google Ads tag and Meta Pixel snippets once the accounts exist. Fire the lead event on thank-you.html. |
| Privacy & Terms | `privacy.html`, `terms.html` | Plain-English drafts. Michael should read them; a lawyer should look if he wants more than boilerplate. Date says "November 2026". |
| Town / county | footer, schema | Site says "throughout New Jersey". Add his town once he's OK naming it (helps local SEO). |
| Logo | `assets/img/` | Built from the serif "Elegant Interlocked LD" logo (matches his Times New Roman / traditional brief). The geometric blue one is unused — easy swap if he prefers it. |
| Blog | /admin | Do "Blog setup" above. Michael writes/publishes his 2 posts (or edits the starter drafts). Blog links appear by themselves. |

## Things the copy says that Michael should confirm (they're reasonable defaults, not from his brief)
- "Replies within one business day" / "You'll hear back within one business day" (Contact)
- "Weekdays. Leave a message and Michael calls back." (Contact)
- "You own the accounts and the content" (FAQ)
- AI-answer visibility is listed as one of the four audit checks (home, audit page, SEO page) — it's what competitors (TJB) now sell; drop it if he doesn't want to promise it.
- No pricing shown anywhere; FAQ says every proposal is scoped. Add "plans from $X/mo" later if he wants to pre-qualify.

## Editing
- Pages are generated from `source/*.py` by `python3 source/build.py` (header, footer and forms live once in `source/partials.py`; blog in `source/blog.py`). Don't hand-edit HTML in `logos-site/` any more: Netlify rebuilds it from `source/` on every deploy.
- Design decisions: `DESIGN.md` (tokens, type, spacing, rules). Brief: `BRIEF.md`.
- Fonts are self-hosted (Newsreader + IBM Plex Sans, both SIL OFL). No Google Fonts call, no cookies from fonts.

## What's in `logos-site/`
index · services · seo · content-marketing · meta-ads · who-we-serve · about · free-audit · contact · faq · thank-you · 404 · privacy · terms · blog/ (built from posts) · admin/ (Michael's editor) · media/blog/ (his uploaded photos)
`sitemap.xml`, `robots.txt`, `netlify.toml`, `site.webmanifest`, favicons, OG share image, headshot WebPs, logo PNGs.

## Design notes (so the next client's site is different)
Fonts: Newsreader (display) + IBM Plex Sans (body). Palette: white / #EEF3F9 tint / #1A1C20 ink / #3167AA logo blue / #0F2440 navy / #C8102E red (CTA only). Signature element: the hero phone where the search query types itself and "Your business" appears as the top result; the same interface-card language repeats as the sample audit report, search snippet, article card and Meta ad card.
