"""Shared page sections. Page copy lives in content/pages. All text is escaped here."""
from html import escape
import json
from pathlib import Path

from partials import ICONS, BOOKING_URL

PAGES = Path(__file__).resolve().parents[1] / "content" / "pages"


def load(name):
    return json.loads((PAGES / f"{name}.json").read_text(encoding="utf-8"))


def paragraphs(lines):
    return "\n".join(f"<p>{escape(text)}</p>" for text in lines)


def major(section):
    title, *lines = section
    return f"<h2>{escape(title)}</h2>{paragraphs(lines)}"


def story(section, anchor, tone="", link=""):
    title, *lines = section
    return f"""
<section class="feature {tone}" id="{anchor}">
  <div class="wrap editorial">
    <div><h2>{escape(title)}</h2></div>
    <div>{paragraphs(lines)}{link}</div>
  </div>
</section>"""


def explore(page):
    link = f'<a class="text-link" href="who-we-serve.html">{escape(page["industries_link"])} {ICONS["arrow"]}</a>'
    return story(page["industries"], "industries", link=link)


def faq_list(items):
    # Existing general FAQ answers include links and paragraph markup.
    parts = ['<ul class="faq">']
    for q, a in items:
        parts.append(f'<li><details><summary>{q}{ICONS["plus"]}</summary><div class="answer">{a}</div></details></li>')
    parts.append("</ul>")
    return "\n".join(parts)


def questions(title, items):
    return f"""
<section class="feature band-tint" id="questions">
  <div class="wrap editorial">
    <h2>{escape(title)}</h2>
    {faq_list(items)}
  </div>
</section>"""


def timeline(page):
    rows = "".join(f'<li><h3>{escape(title)}</h3><p>{escape(body)}</p></li>'
                   for title, body in page["steps"])
    return f"""
<section class="feature band-tint" id="process">
  <div class="wrap editorial">
    <div class="anchor-copy">{major(page["process"])}</div>
    <ol class="timeline">{rows}</ol>
  </div>
</section>"""


def definitions(items):
    rows = "".join(f'<div><dt>{escape(title)}</dt><dd>{escape(body)}</dd></div>'
                   for title, body in items)
    return f'<dl class="definition-list">{rows}</dl>'


def example(visual, label):
    return f'<figure class="example">{visual}<figcaption>{escape(label)}</figcaption></figure>'


def service_index(seo):
    items = [("overview", "Overview"), ("benefits", "Benefits"), ("included", "What’s included")]
    if seo:
        items.append(("content-marketing", "Content marketing"))
    items.append(("process", "Process"))
    if not seo:
        items.append(("exclusions", "Exclusions"))
    items.extend([("performance", "Performance"), ("expectations", "Expectations"),
                  ("industries", "Industries"), ("questions", "FAQ")])
    links = "".join(f'<a href="#{anchor}">{label}</a>' for anchor, label in items)
    return f"""<nav class="service-links" aria-label="On this page">
  <div class="wrap">
    <div class="full-index">{links}</div>
    <details><summary>On this page {ICONS["chevron"]}</summary>{links}</details>
  </div>
</nav>"""


def service_start(page, visual, seo):
    h1, *intro = page["hero"]
    action = ('<a class="btn btn-cta" href="free-audit.html">Get my free audit</a>' if seo else
              f'<a class="btn btn-cta" href="{BOOKING_URL}">{escape(page["button"])}</a>')
    benefits = "".join(f'<li>{ICONS["check"]}<h3>{escape(k)}</h3><p>{escape(v)}</p></li>'
                       for k, v in page["advantages"])
    work = "".join(f'<details{" open" if i == 0 else ""}><summary>{escape(title)}{ICONS["plus"]}</summary><p>{escape(body)}</p></details>'
                   for i, (title, body) in enumerate(page["work"]))
    note = f'<p class="scope">{escape(page["scope_note"])}</p>' if seo else ""
    return f"""
<section class="page-hero service-top">
  <div class="wrap">
    <div>
      <p class="eyebrow">{escape(page["label"])}</p>
      <h1>{escape(h1)}</h1>
      <div class="service-intro">{paragraphs(intro)}</div>
      <div class="actions">{action}</div>
    </div>
    {visual}
  </div>
</section>
{service_index(seo)}
{story(page["overview"], "overview")}
<section class="feature band-tint" id="benefits">
  <div class="wrap">
    <div class="feature-heading">{major(page["benefits"])}</div>
    <ul class="advantages">{benefits}</ul>
  </div>
</section>
<section class="feature" id="included">
  <div class="wrap editorial">
    <div class="anchor-copy">{major(page["included"])}{note}</div>
    <div class="work-list">{work}</div>
  </div>
</section>"""


def measurement(page):
    return f"""
<section class="feature band-navy" id="performance">
  <div class="wrap editorial">
    <div>{major(page["measure"])}<p>{escape(page["reports"])}</p></div>
    {definitions(page["metrics"])}
  </div>
</section>
{story(page["expectations"], "expectations", "band-tint")}
{explore(page)}
{questions(page["faq"], [(escape(q), paragraphs([a])) for q, a in page["questions"]])}"""
