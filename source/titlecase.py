"""Title Case for sub-headings and labels (Michael, Oct 19): "Home Services", "Law Firms", "Content Marketing".
H1/H2 sentence headlines, body copy, summaries and button labels stay as written."""
import re
SMALL = {"a","an","and","as","at","but","by","for","in","of","on","or","the","to","vs","with","from","&amp;","&"}

def tc(text):
    words = text.split(" ")
    out = []
    for i, w in enumerate(words):
        if not w:
            out.append(w); continue
        lw = w.lower()
        if 0 < i < len(words) - 1 and lw in SMALL:
            out.append(lw); continue
        # capitalise each hyphen part's first letter; leave existing caps (SEO, AI, ChatGPT) alone
        parts = w.split("-")
        parts = [p[:1].upper() + p[1:] if p and p[0].isalpha() else p for p in parts]
        out.append("-".join(parts))
    return " ".join(out)

PATTERNS = [
    r'(<h3[^>]*>)([^<]+)(</h3>)',
    r'(<h2 class="h3">)([^<]+)(</h2>)',
    r'(<h4>)([^<]+)(</h4>)',
    r'(<strong>)([^<]+)(</strong>)',
    r'(<span class="q-label">)([^<]+)(</span>)',
    r'(<span class="r-k">)([^<]+)(</span>)',
    r'(<th scope="row">)([^<]+)(</th>)',
    r'(<p class="group-title">)([^<]+)(</p>)',
]
# nav / footer / mobile-menu link labels (text right after <a ...> in those regions)
NAV_LINK = re.compile(r'(<a href="[^"]+"(?: aria-current="page")?>)([A-Za-z][^<]*?)(\s*<span>|</a>)')
NAV_BTN = re.compile(r'(data-menu-toggle[^>]*>)([^<]+?)(\s*<svg)')
TRUST_LI = re.compile(r'(<li><svg viewBox="0 0 24 24" aria-hidden="true"><circle[^<]*</circle>|<li>)(<svg[^>]*>.*?</svg>\s*)([^<]+)(</li>)')

def apply(html):
    for p in PATTERNS:
        html = re.sub(p, lambda m: m.group(1) + tc(m.group(2)) + m.group(3), html)
    # industry section titles (who-we-serve)
    html = re.sub(r'(<article class="industry"[^>]*>.*?<h2>)([^<]+)(</h2>)', lambda m: m.group(1) + tc(m.group(2)) + m.group(3), html, flags=re.S)
    # header nav, mobile menu and footer link labels
    def region(tag_open, tag_close, s):
        i = s.find(tag_open)
        if i < 0: return s
        j = s.find(tag_close, i)
        seg = s[i:j]
        seg = NAV_LINK.sub(lambda m: m.group(1) + (tc(m.group(2)) if "@" not in m.group(2) and not m.group(2)[0].isdigit() and len(m.group(2)) < 40 else m.group(2)) + m.group(3), seg)
        seg = NAV_BTN.sub(lambda m: m.group(1) + tc(m.group(2)) + m.group(3), seg)
        return s[:i] + seg + s[j:]
    html = region('<header class="header">', '<main id="main">', html)
    html = region('<div class="footer-grid">', '</footer>', html)
    # trust strip labels
    i = html.find('<section class="trust"')
    if i >= 0:
        j = html.find('</section>', i)
        seg = re.sub(r'(</svg>\s*)([^<]+)(</li>)', lambda m: m.group(1) + tc(m.group(2).strip()) + m.group(3), html[i:j])
        html = html[:i] + seg + html[j:]
    # let long email addresses break after the @ on phones instead of mid-word
    html = re.sub(r'>([A-Za-z0-9._%+-]+)@([A-Za-z0-9.-]+\.[a-z]{2,})<', r'>\1@<wbr>\2<', html)
    return html
