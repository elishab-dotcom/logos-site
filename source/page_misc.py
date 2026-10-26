from partials import *
from page_home import faq_list

FAQ_ALL = [
    ("How long does SEO take?",
     "<p>Most local businesses see meaningful movement in three to six months, and results compound from there. Anyone promising page one in 30 days is selling something. If you need leads sooner, Meta Ads can run while SEO builds.</p>"),
    ("What’s the catch with the free audit?",
     "<p>There isn’t one. The audit is how Logos starts conversations. You send your website, Michael reviews it personally and sends back a one-page report within 48 hours. If it makes sense to work together, he’ll say so. If not, you keep the audit and the recommendations.</p>"),
    ("What does the audit actually check?",
     "<p>Where you rank for the searches your customers make, the state of your Google Maps listing, whether AI tools like Google’s AI answers and ChatGPT mention you, how your site loads on a phone, and whether it looks current and professional next to your competitors. It ends with your three most important fixes.</p>"),
    ("What does it cost?",
     "<p>Every proposal is scoped to your business, so pricing follows the audit and a short call. You’ll see exactly what’s included and what isn’t. Ad spend is always separate from the management fee and is paid directly to Meta.</p>"),
    ("Do I need a new website?",
     "<p>Maybe. A site built even a few years ago can look dated next to competitors, and many aren’t set up for phones or AI search. The audit will tell you whether yours needs fixes or a fresh start. If it’s time for a new one, Michael will recommend web developers he trusts to do it right, at a fair price.</p>"),
    ("I’m just starting my business. Is it too early?",
     "<p>It’s the best time. With a professional website and a complete Google listing from day one, you look established before your first review. Michael helps you plan it, points you to trusted developers for the build, and handles getting found from there.</p>"),
    ("Do you work outside New Jersey?",
     "<p>Not right now. Logos works with New Jersey businesses only, on purpose: the towns, the competition and the searches are local, and knowing them is part of the value.</p>"),
    ("What does “AI-assisted” mean? Will my content be written by a robot?",
     "<p>AI handles the research, analysis and first drafts, which keeps costs down. Michael sets the strategy and reviews every deliverable before you see it. Nothing is published without a person checking it for accuracy and whether it would actually help a customer.</p>"),
    ("Who will I be working with?",
     "<p>Michael. He runs the strategy, does the work and answers the phone. There’s no account manager between you and the person doing the job.</p>"),
    ("Will you guarantee rankings or a number of leads?",
     "<p>No, and you should be cautious of anyone who does. Logos will give you a clear picture of what’s happening, what it means and what’s next — every month.</p>"),
    ("Can I do just one service?",
     "<p>Yes. Most clients get the best results combining SEO, content and Meta Ads under one plan, but each can be scoped on its own depending on where your business is right now.</p>"),
    ("Who owns the accounts and the content?",
     "<p>You do. Your website, your Google Business Profile, your ad account and everything published under your name stay yours.</p>"),
    ("How do I get started?",
     f"<p>Send your website for a <a href=\"free-audit.html\">free audit</a>, or call <a href=\"tel:{PHONE_TEL}\">{PHONE}</a>. Michael gets back to you within 48 hours.</p>"),
]

def build_audit():
    title = "Free SEO Audit for NJ Businesses, Reviewed in 48 Hours | Logos"
    desc = "Request a free SEO audit of your New Jersey business website. Michael reviews your rankings, Maps listing, AI visibility and site speed within 48 hours."
    html = head(title, desc, "free-audit.html") + header("free-audit.html")
    html += f"""
<section class="page-hero">
  <div class="wrap">
    <div>
      <p class="eyebrow">Free SEO audit</p>
      <h1>Free SEO audit. Reviewed by a person, in 48 hours.</h1>
      <p class="lede">Send your website. Michael looks at your rankings, your Google Maps listing, whether AI answers mention you, how your site loads on a phone and the first impression it makes — then sends back a one-page report with your three most important fixes.</p>
      <ul class="checklist">
        <li>{ICONS['check']}<div><strong>No obligation, no sales pitch</strong><span>You keep the audit either way.</span></div></li>
        <li>{ICONS['check']}<div><strong>Reviewed personally</strong><span>Not an automated PDF. Michael reads your site.</span></div></li>
        <li>{ICONS['check']}<div><strong>Plain English</strong><span>What’s wrong, why it matters, what to fix first.</span></div></li>
      </ul>
    </div>
    <div class="hide-sm">{report_mock()}</div>
  </div>
</section>

<section class="section mobile-bar-off">
  <div class="wrap split split-7-5" style="align-items:start">
    <div>
      <h2>Request your audit.</h2>
      <p class="muted" style="margin-bottom:var(--s4)">Only the first two fields are required. The rest helps Michael tailor the review.</p>
      {audit_form("full", "audit-page")}
    </div>
    <div class="callout">
      <h3>What happens next</h3>
      <ol class="process">
        <li><span>You’ll get a confirmation by email right away.</span></li>
        <li><span>Within 48 hours, Michael sends your one-page audit.</span></li>
        <li><span>If you want to talk it through, book a 30-minute call. If not, no follow-up pressure.</span></li>
      </ol>
      <p style="margin-top:var(--s3)">Questions first? Call <a href="tel:{PHONE_TEL}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    </div>
  </div>
</section>
"""
    html += footer()
    return html

def build_contact():
    title = "Contact Logos Digital Agency | NJ SEO & Digital Marketing"
    desc = f"Talk to Michael Lopez at Logos Digital Agency. Call {PHONE}, email, book a consultation or request a free SEO audit for your New Jersey business."
    html = head(title, desc, "contact.html") + header("contact.html")
    html += f"""
<section class="page-hero no-visual">
  <div class="wrap">
    <div>
      <p class="eyebrow">Contact</p>
      <h1>Talk to Michael.</h1>
      <p class="lede">Ready to talk about your business? Call, email, book a time, or start with the free audit. You’ll hear back within one business day.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap contact-grid">
    <div class="contact-ways">
      <div class="way">
        <strong>Call or text</strong>
        <a href="tel:{PHONE_TEL}">{PHONE}</a>
        <span>Weekdays. Leave a message and Michael calls back.</span>
      </div>
      <div class="way">
        <strong>Email</strong>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <span>Replies within one business day.</span>
      </div>
      <div class="way" id="book">
        <strong>Book a consultation</strong>
        {('<a href="' + BOOKING_URL + '">Pick a time for a 30-minute call</a>') if BOOKING_EXTERNAL else '<a href="mailto:' + EMAIL + '?subject=Consultation%20request&body=Hi%20Michael%2C%0A%0AI%27d%20like%20to%20book%20a%20consultation.%20My%20business%20is%20...%20and%20a%20good%20time%20to%20talk%20is%20...">Request a 30-minute call</a>'}
        <span>Walk through where your business is, what’s not working and what a realistic plan looks like.</span>
      </div>
      <div class="way">
        <strong>Free SEO audit</strong>
        <a href="free-audit.html">Request your audit</a>
        <span>Not ready for a conversation? Start here. Reviewed within 48 hours.</span>
      </div>
    </div>
    <div>
      <h2>Send a message.</h2>
      <form class="form-stack" name="contact" method="POST" action="thank-you.html?from=contact" data-netlify="true" netlify-honeypot="bot-field" data-validate>
        <input type="hidden" name="form-name" value="contact">
        <p class="form-hp" aria-hidden="true"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
        <div class="form-grid">
          <div class="field">
            <label for="c-name">Name</label>
            <input class="input" id="c-name" name="name" type="text" maxlength="120" autocomplete="name" required>
            <span class="field-error" aria-live="polite"></span>
          </div>
          <div class="field">
            <label for="c-email">Email</label>
            <input class="input" id="c-email" name="email" type="email" maxlength="254" autocomplete="email" required>
            <span class="field-error" aria-live="polite"></span>
          </div>
          <div class="field">
            <label for="c-phone">Phone <span class="muted" style="font-weight:400">(optional)</span></label>
            <input class="input" id="c-phone" name="phone" type="tel" maxlength="30" autocomplete="tel">
          </div>
          <div class="field">
            <label for="c-business">Business <span class="muted" style="font-weight:400">(optional)</span></label>
            <input class="input" id="c-business" name="business" type="text" maxlength="120" autocomplete="organization">
          </div>
          <div class="field span-2">
            <label for="c-message">How can Michael help?</label>
            <textarea class="input" id="c-message" name="message" rows="5" maxlength="3000" required></textarea>
            <span class="field-error" aria-live="polite"></span>
          </div>
        </div>
        <div class="actions">
          <button class="btn btn-blue btn-lg" type="submit">Send message</button>
        </div>
        <div class="form-status" role="status" aria-live="polite"></div>
      </form>
    </div>
  </div>
</section>
"""
    html += footer()
    return html

def build_faq():
    title = "FAQ: SEO, Content & Meta Ads Questions | Logos Digital Agency"
    desc = "Straight answers about working with Logos Digital Agency: how long SEO takes, what the free audit includes, pricing, AI-assisted work, and who you’ll work with."
    faq_ld = ld({"@context": "https://schema.org", "@type": "FAQPage",
                 "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": __import__('re').sub('<[^>]+>', '', a)}} for q, a in FAQ_ALL]})
    html = head(title, desc, "faq.html", faq_ld) + header("faq.html")
    html += f"""
<section class="page-hero no-visual">
  <div class="wrap">
    <div>
      <p class="eyebrow">FAQ</p>
      <h1>Questions, answered straight.</h1>
      <p class="lede">If yours isn’t here, call <a href="tel:{PHONE_TEL}">{PHONE}</a> or <a href="contact.html">send a message</a>.</p>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap faq-grid">
    <div>
      <h2>Working with Logos.</h2>
      <p class="muted">Everything a New Jersey business owner usually asks before the first call.</p>
    </div>
    {faq_list(FAQ_ALL)}
  </div>
</section>
"""
    html += closing(source="faq-closing") + footer()
    return html

def build_thanks():
    title = "Thanks — Michael has your request | Logos Digital Agency"
    html = head(title, "Your request is in. Michael will be in touch within 48 hours.", "thank-you.html") + header("")
    html = html.replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1)
    html += f"""
<section class="center-page">
  <div class="wrap">
    <h1 style="max-width:18ch">Got it. Michael will review your site within 48 hours.</h1>
    <p class="lede">You’ll get a one-page audit by email: where you rank, what’s broken, and the three fixes that matter most.</p>
    <p class="lede" style="margin-bottom:var(--s4)">Want to go faster? Book a 30-minute call now and walk through the results together.</p>
    <div class="actions">
      <a class="btn btn-blue btn-lg" href="{BOOKING_URL}">Book a 30-minute call</a>
      <a class="btn btn-outline btn-lg" href="tel:{PHONE_TEL}">{ICONS['phone']} Call {PHONE}</a>
    </div>
    <p class="muted" style="margin-top:var(--s5)"><a href="index.html">Back to the homepage</a></p>
  </div>
</section>
<!-- Conversion tracking fires here. Add once accounts exist — as a FILE, not inline code
     (the security policy blocks inline scripts). See TRACKING_ON in source/partials.py.
  assets/js/tracking-lead.js:
    // Google Ads / GA4: gtag('event', 'conversion', {{ 'send_to': 'AW-XXXXXXX/XXXXXXX' }});
    // Meta Pixel:      fbq('track', 'Lead');
  then here: <script src="assets/js/tracking-lead.js" defer></script>
-->
"""
    html += footer()
    return html

def build_404():
    title = "Page not found | Logos Digital Agency"
    html = head(title, "That page isn’t here.", "404.html") + header("")
    html = html.replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1)
    html += f"""
<section class="center-page">
  <div class="wrap">
    <h1 style="max-width:16ch">That page isn’t ranking. Or existing.</h1>
    <p class="lede">The link may be old or mistyped. Here’s where most people are headed.</p>
    <div class="actions">
      <a class="btn btn-cta btn-lg" href="free-audit.html">Free SEO audit</a>
      <a class="btn btn-outline btn-lg" href="index.html">Homepage</a>
    </div>
  </div>
</section>
"""
    html += footer()
    return html

def build_privacy():
    title = "Privacy Policy | Logos Digital Agency"
    html = head(title, "How Logos Digital Agency collects, uses and protects information submitted through this website.", "privacy.html") + header("")
    html += f"""
<section class="page-hero no-visual"><div class="wrap"><div><h1>Privacy policy</h1><p class="lede">Last updated: October 2026</p></div></div></section>
<section class="section"><div class="wrap legal">
<p>Logos Digital Agency (“Logos,” “we,” “us”) respects your privacy. This policy explains what information we collect through logosdigitalagency.com, how we use it, and the choices you have.</p>
<h2>Information we collect</h2>
<h3>Information you give us</h3>
<p>When you request a free SEO audit, book a consultation or send a message, we collect what you enter: your website address, email, and optionally your name, business name, business type, town, phone number and goals.</p>
<h3>Information collected automatically</h3>
<p>Like most websites, we may use analytics tools (such as Google Analytics) and advertising pixels (such as the Meta Pixel) that collect information about your visit — pages viewed, approximate location, device and browser type, and referring site — using cookies or similar technologies.</p>
<h2>How we use information</h2>
<ul>
  <li>To prepare and deliver the audit or information you asked for.</li>
  <li>To respond to your messages and schedule consultations.</li>
  <li>To understand how the site is used and improve it.</li>
  <li>To measure the effectiveness of our own advertising.</li>
</ul>
<p>We do not sell your personal information.</p>
<h2>Sharing</h2>
<p>We share information only with service providers that help us run this website and our business — for example, form handling and hosting (Netlify), email, scheduling, analytics and advertising platforms — and only as needed for them to provide those services. We may also disclose information when required by law.</p>
<h2>Cookies and your choices</h2>
<p>You can control cookies through your browser settings. Opting out of Google Analytics is possible through Google’s browser add-on, and Meta offers ad-preference controls in your account settings. Disabling cookies may affect parts of the site.</p>
<h2>Data retention</h2>
<p>We keep form submissions for as long as needed to respond to you and for reasonable business records. You can ask us to delete your information at any time.</p>
<h2>Your rights</h2>
<p>You may request access to, correction of, or deletion of the personal information we hold about you by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Children</h2>
<p>This site is intended for business owners and is not directed to children under 13. We do not knowingly collect information from children.</p>
<h2>Changes</h2>
<p>We may update this policy from time to time. The date at the top shows when it was last revised.</p>
<h2>Contact</h2>
<p>Logos Digital Agency · New Jersey · <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="tel:{PHONE_TEL}">{PHONE}</a></p>
</div></section>
"""
    html += footer()
    return html

def build_terms():
    title = "Terms of Use | Logos Digital Agency"
    html = head(title, "Terms for using the Logos Digital Agency website and requesting a free SEO audit.", "terms.html") + header("")
    html += f"""
<section class="page-hero no-visual"><div class="wrap"><div><h1>Terms of use</h1><p class="lede">Last updated: October 2026</p></div></div></section>
<section class="section"><div class="wrap legal">
<p>By using logosdigitalagency.com (the “Site”), you agree to these terms. If you do not agree, please do not use the Site.</p>
<h2>The free SEO audit</h2>
<p>The free SEO audit is a high-level, good-faith review of publicly available information about your website and online presence. It is provided for informational purposes, without obligation on either side, and is not a guarantee of results. Implementing any recommendation is your decision and responsibility.</p>
<h2>Services</h2>
<p>Paid services are governed by a separate written proposal or agreement, which controls over these terms where they differ. Nothing on the Site constitutes an offer to provide services at a specific price or a promise of specific rankings, traffic or leads.</p>
<h2>Use of the Site</h2>
<p>You agree not to misuse the Site — for example, by submitting false information, interfering with its operation, or using automated tools to scrape or overload it.</p>
<h2>Intellectual property</h2>
<p>The Site’s content, design and logo belong to Logos Digital Agency unless otherwise noted. Sample reports and interface illustrations on the Site are for illustration only and do not depict real clients or results.</p>
<h2>Third-party links</h2>
<p>The Site may link to third-party websites and tools (for example, scheduling or form services). We are not responsible for their content or practices.</p>
<h2>Disclaimer and limitation of liability</h2>
<p>The Site and the free audit are provided “as is.” To the fullest extent permitted by law, Logos Digital Agency disclaims all warranties and will not be liable for any indirect, incidental or consequential damages arising from your use of the Site or reliance on its content.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of the State of New Jersey, without regard to conflict-of-law rules.</p>
<h2>Changes</h2>
<p>We may update these terms from time to time. Continued use of the Site after changes means you accept the revised terms.</p>
<h2>Contact</h2>
<p>Questions about these terms: <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="tel:{PHONE_TEL}">{PHONE}</a></p>
</div></section>
"""
    html += footer()
    return html
