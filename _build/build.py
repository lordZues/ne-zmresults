"""Builds the ZM Results website pages from shared templates.

Run from the repo root:  python3 _build/build.py
It regenerates every .html page plus sitemap.xml in the repo root.
Edit content (pages, area pages, blog POSTS) in this file, never the generated .html files.
"""
import json, html, pathlib, re

SITE = pathlib.Path(__file__).resolve().parent.parent  # repo root: pages are served from here
BASE = "https://zmresults.co.za"
PHONE_DISPLAY = "073 695 7783"
PHONE_TEL = "+27736957783"
WA = "https://wa.me/27736957783?text=Hi%20ZM%20Results%2C%20I%27d%20like%20a%20free%20growth%20audit."
EMAIL = "zmresults@gmail.com"          # shown publicly on the site
FORM_EMAIL = "zuesjordan@gmail.com"   # where every form submission is emailed
REVIEW_URL = "https://g.page/r/CQwwFzKsM4ULEAE/review"  # Google Business Profile review link
MAPS_URL = "https://share.google/gZWnF4aFIT76BYTSZ"
MAP_EMBED = "https://maps.google.com/maps?cid=830126520987496460&output=embed"  # Business Profile map, embedded on homepage and footer  # Google Business Profile / Maps listing
LINKEDIN_URL = "https://www.linkedin.com/in/zusakhe-mazibu-55b72037a"  # owner's personal LinkedIn
LINKEDIN_COMPANY_URL = "https://www.linkedin.com/company/zm-results/"  # ZM Results company page
FACEBOOK_URL = "https://www.facebook.com/ZMResults"  # ZM Results Facebook page
INSTAGRAM_URL = "https://www.instagram.com/zm_results/"  # ZM Results Instagram
ONE_LINER = "ZM Results helps Durban and KZN small businesses get found on Google and win more customers."  # the one sentence used the same everywhere (site, Business Profile, listings)

BUSINESS = {
    "@type": "ProfessionalService",
    "@id": BASE + "/#business",
    "name": "ZM Results Marketing Agency",
    "alternateName": "ZM Results",
    "url": BASE + "/",
    "telephone": PHONE_TEL,
    "email": EMAIL,
    "description": ONE_LINER,
    "foundingDate": "2023",
    "founder": {"@id": BASE + "/about.html#zusakhe"},
    "address": {"@type": "PostalAddress", "streetAddress": "45 Bale Avenue", "addressLocality": "Durban", "addressRegion": "KwaZulu-Natal", "postalCode": "4004", "addressCountry": "ZA"},
    "areaServed": [{"@type": "City", "name": n} for n in ["Durban", "Umhlanga", "Ballito", "Pinetown", "Pietermaritzburg"]],
    "priceRange": "R",
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "16:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "08:00", "closes": "12:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "08:00", "closes": "11:00"}],
    "logo": BASE + "/logo.png",
    "image": BASE + "/og-image.png",
    "hasMap": MAPS_URL,
    "sameAs": [MAPS_URL, LINKEDIN_COMPANY_URL, FACEBOOK_URL, INSTAGRAM_URL],
}

WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2Zm5.8 14.13c-.24.68-1.42 1.3-1.96 1.35-.5.05-.97.23-3.28-.68-2.78-1.1-4.55-3.95-4.69-4.13-.13-.18-1.11-1.48-1.11-2.82 0-1.34.7-2 .95-2.27.25-.27.54-.34.72-.34h.52c.17 0 .39-.06.61.47.24.56.79 1.92.86 2.06.07.14.11.3.02.48-.09.18-.14.3-.27.46-.14.16-.29.36-.41.48-.14.14-.28.29-.12.56.16.27.71 1.17 1.52 1.9 1.05.93 1.93 1.22 2.2 1.36.27.14.43.11.59-.07.16-.18.68-.8.86-1.07.18-.27.36-.23.61-.14.25.09 1.59.75 1.86.89.27.14.45.2.52.32.07.11.07.66-.17 1.34Z"/></svg>'


def clean_urls(text):
    """Drop .html from links to our own pages: Cloudflare serves /seo-durban and redirects /seo-durban.html to it,
    so links, canonical tags, schema and the sitemap must all use the short address. File names keep .html."""
    text = re.sub(r"((?:href=[\"']|" + re.escape(BASE) + r"/))index\.html(?=[\"'#?<]|$)", lambda m: BASE + "/" if m[1].startswith(BASE) else m[1] + "/", text)
    return re.sub(r"((?:href=[\"']|" + re.escape(BASE) + r"/)[a-z0-9-]+)\.html(?=[\"'#?<]|$)", r"\1", text)


def header(active=""):
    def link(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    return f"""<a class="skip-link" href="#main">Skip to content</a>
    <header class="site-header" id="top">
      <div class="container nav-wrap">
        <a class="brand" href="/" aria-label="ZM Results home"><span class="brand-mark"><img src="logo-icon.svg" alt="" width="30" height="25" /></span><span class="brand-name">ZM <em>Results</em></span></a>
        <button class="menu-toggle" type="button" aria-label="Open navigation" aria-expanded="false" aria-controls="site-nav"><span></span><span></span><span></span></button>
        <nav class="nav" id="site-nav" aria-label="Main navigation">
          {link("services.html", "Services", "services")}
          {link("/#pricing", "Pricing", "pricing")}
          {link("/#reviews", "Reviews", "reviews")}
          {link("contact.html", "Contact", "contact")}
          <a class="button button-dark nav-cta" href="#contact">Get your free audit</a>
        </nav>
      </div>
    </header>"""


def footer():
    return f"""<footer class="footer">
      <div class="container">
        <div class="footer-top">
          <div>
            <a class="brand" href="/"><span class="brand-mark"><img src="logo-icon.svg" alt="" width="30" height="25" /></span><span class="brand-name">ZM <em>Results</em></span></a>
            <p>{ONE_LINER}</p>
          </div>
          <div>
            <h4>Services</h4>
            <ul>
              <li><a href="seo-durban.html">SEO in Durban</a></li>
              <li><a href="local-seo-durban.html">Local SEO &amp; Google Maps</a></li>
              <li><a href="social-media-management-durban.html">Social media management</a></li>
              <li><a href="google-ads-durban.html">Google Ads management</a></li>
              <li><a href="website-design-durban.html">Website design</a></li>
              <li><a href="chatbot-ai-integration-durban.html">Chatbots &amp; AI integration</a></li>
              <li><a href="/#pricing">90-Day Google Growth Plan</a></li>
              <li><a href="blog.html">Marketing tips blog</a></li>
            </ul>
          </div>
          <div>
            <h4>Areas we serve</h4>
            <ul>
              <li><a href="/">Durban</a></li>
              <li><a href="marketing-agency-umhlanga.html">Umhlanga</a></li>
              <li><a href="marketing-agency-ballito.html">Ballito</a></li>
              <li><a href="marketing-agency-pinetown.html">Pinetown</a></li>
              <li><a href="marketing-agency-pietermaritzburg.html">Pietermaritzburg</a></li>
              <li><a href="marketing-agency-chatsworth.html">Chatsworth</a></li>
              <li><a href="marketing-agency-hillcrest.html">Hillcrest</a></li>
              <li><a href="marketing-agency-queensburgh.html">Queensburgh</a></li>
              <li><a href="marketing-agency-umlazi.html">Umlazi</a></li>
              <li><a href="marketing-agency-new-germany.html">New Germany</a></li>
              <li><a href="marketing-agency-bluff.html">Bluff</a></li>
            </ul>
          </div>
          <div>
            <h4>Contact</h4>
            <ul>
              <li><a href="about.html">About ZM Results</a></li>
              <li><a href="contact.html">Get your free audit</a></li>
              <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
              <li><a href="{WA}" target="_blank" rel="noopener">WhatsApp us</a></li>
              <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
              <li><a href="{MAPS_URL}" target="_blank" rel="noopener">📍 45 Bale Avenue, Montclair, Durban 4004 (Google Maps)</a></li>
            </ul>
          </div>
        </div>
        <div class="footer-map"><iframe src="{MAP_EMBED}" title="ZM Results Marketing Agency on Google Maps" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
        <p class="footer-nap"><strong>ZM Results Marketing Agency</strong> · 45 Bale Avenue, Montclair, Durban 4004 · <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> · Mon–Fri 08:00–16:00, Sat 08:00–12:00, Sun 08:00–11:00</p>
        <p class="footer-bottom">© <span data-year>2026</span> ZM Results. Built for growth in Durban. · <a href="privacy-policy.html">Privacy policy</a> · <a href="terms.html">Terms of use</a></p>
      </div>
    </footer>
    <a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="Chat with ZM Results on WhatsApp">{WA_SVG}</a>
    <script src="script.js" defer></script>"""


HEARD_OPTIONS = ["Google search", "Google Maps", "ChatGPT or another AI assistant", "Facebook", "Instagram", "LinkedIn", "A friend or colleague", "Other"]
HEARD_FIELD = ('<label class="full"><span>How did you hear about us? <span class="optional">(optional)</span></span>'
               '<select name="heard_about"><option value="">Choose one</option>'
               + "".join(f"<option>{html.escape(o)}</option>" for o in HEARD_OPTIONS) + "</select></label>")


def contact(eyebrow="Free growth audit", title="See why your competitors<br /><em>get the calls.</em>",
            intro="Tell us your business and area. We check how you show up on Google and Google Maps next to your top competitors, and send you the fixes that would bring in the most calls. Free, and yours to keep even if you never hire us.",
            preselect="SEO & Google rankings"):
    options = ["SEO & Google rankings", "Social media management", "Google Ads", "90-Day Google Growth Plan", "Website design", "Chatbot & AI integration", "Everything / not sure yet"]
    opts = "".join(f'<option{" selected" if o == preselect else ""}>{html.escape(o)}</option>' for o in options)
    return f"""<section class="contact section" id="contact">
        <div class="container contact-grid">
          <div>
            <p class="eyebrow">{eyebrow}</p>
            <h2>{title}</h2>
            <p>{intro}</p>
            <div class="contact-links">
              <a class="whatsapp-link" href="{WA}" target="_blank" rel="noopener">☏ WhatsApp {PHONE_DISPLAY}</a>
              <a href="tel:{PHONE_TEL}">☎ Call {PHONE_DISPLAY}</a>
              <a href="mailto:{EMAIL}">✉ {EMAIL}</a>
            </div>
          </div>
          <form class="contact-form" action="https://formsubmit.co/{FORM_EMAIL}" method="POST" novalidate>
            <input type="hidden" name="_next" value="{BASE}/thank-you.html" />
            <input type="hidden" name="_subject" value="New ZM Results audit request" />
            <input type="hidden" name="_captcha" value="false" />
            <label class="hp" aria-hidden="true">Leave this empty<input name="company_url" type="text" tabindex="-1" autocomplete="off" /></label>
            <label>Your name<input name="name" type="text" autocomplete="name" required maxlength="100" /></label>
            <label>Business name<input name="business_name" type="text" autocomplete="organization" required maxlength="120" /></label>
            <label>Phone number<input name="phone" type="tel" autocomplete="tel" required maxlength="30" inputmode="tel" /></label>
            <label><span>Email <span class="optional">(optional)</span></span><input name="email" type="email" autocomplete="email" maxlength="160" /></label>
            <label class="full">What do you need help with?<select name="service">{opts}</select></label>
            <label class="full"><span>Your website or anything we should know <span class="optional">(optional)</span></span><textarea name="message" maxlength="2000"></textarea></label>
            {HEARD_FIELD}
            <p class="form-status" role="alert"></p>
            <button class="button button-dark" type="submit">Request my free audit <span>→</span></button>
            <p class="form-note">No obligation. We only use your details to send you your audit.</p>
          </form>
        </div>
      </section>"""


def page(filename, title, description, body, active="", schema=None, noindex=False):
    canonical = clean_urls(f"{BASE}/{filename}")
    graph = [BUSINESS] + (schema or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    robots = '\n    <meta name="robots" content="noindex" />' if noindex else ""
    doc = f"""<!doctype html>
<html lang="en-ZA">
  <head>
    <meta charset="UTF-8" />
    <script async src="https://www.googletagmanager.com/gtm.js?id=GTM-59NXW2K8"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', 'G-KHLVLXD31N');
    </script>
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-KHLVLXD31N"></script>
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{html.escape(title)}</title>
    <meta name="description" content="{html.escape(description)}" />{robots}
    <link rel="canonical" href="{canonical}" />
    <meta name="theme-color" content="#f5f2eb" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="ZM Results" />
    <meta property="og:locale" content="en_ZA" />
    <meta property="og:title" content="{html.escape(title)}" />
    <meta property="og:description" content="{html.escape(description)}" />
    <meta property="og:url" content="{canonical}" />
    <meta property="og:image" content="{BASE}/og-image.png" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="icon" href="favicon.svg" type="image/svg+xml" />
    <link rel="apple-touch-icon" href="apple-touch-icon.png" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,600;0,700;1,600;1,700&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="styles.css" />
    <script type="application/ld+json">
{ld}
    </script>
  </head>
  <body>
    {header(active)}
    <main id="main">
      {body}
    </main>
    {footer()}
  </body>
</html>
"""
    (SITE / filename).write_text(clean_urls(doc), encoding="utf-8")
    return canonical


def faq_html(items):
    return "".join(f'<div class="faq-item"><h3>{html.escape(q)}</h3><p>{a}</p></div>' for q, a in items)


def faq_section(items, title="Quick <em>answers</em>"):
    return f'''<section class="faq section"><div class="container"><div class="section-head centered"><p class="eyebrow">Questions</p><h2>{title}</h2></div><div class="faq-list">{faq_html(items)}</div></div></section>'''


def faq_schema(items):
    import re
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
        for q, a in items]}


def breadcrumb_schema(name, file):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": f"{BASE}/{file}"}]}


def cta_band(eyebrow, title, text, label="Get your free audit"):
    return f"""<section class="service-cta"><div class="container service-cta-inner"><div><p class="eyebrow">{eyebrow}</p><h2>{title}</h2><p>{text}</p></div><a class="button button-dark" href="#contact">{label} <span>→</span></a></div></section>"""


urls = []

# ---------------- CLIENT LOGOS ----------------
CLIENTS = [
    ("client-chiliza-attorneys.jpg", "Chiliza Attorneys"),
    ("client-scm-logistics.jpg", "SCM Logistics"),
    ("client-hustletrack.jpg", "HustleTrack"),
    ("client-ultra-intellects.jpg", "Ultra Intellects"),
    ("client-quick-fix-laptop-repairs.jpg", "Quick Fix Laptop Repairs"),
    ("client-zm-accessories-outdoor.jpg", "ZM Accessories Outdoor"),
    ("client-roof-rackers.jpg", "Roof Rackers"),
    ("client-amadoda-security-trading.jpg", "Amadoda Security Trading (our own company)"),
    ("client-bila-tiling.jpg", "Bila Tiling"),
]
CLIENT_TILES = "".join(
    f'<li><img src="{f}" alt="{html.escape(n.split(" (")[0]) + " logo" if n else "Client logo"}" width="480" height="480" loading="lazy" decoding="async" />'
    + (f"<span>{html.escape(n)}</span>" if n else "") + "</li>"
    for f, n in CLIENTS)

# ---------------- TESTIMONIALS ----------------
# Real Google reviews of ZM Results, supplied by the owner. Names shortened to first name + initial.
TESTIMONIALS = [
    ("It was a pleasure working with you guys, appreciate the transparency. The marketing was perfectly executed. Looking forward to working together in the future.", "Masande N.", 4),
    ("It was a pleasure working with you, you were very professional and did the marketing perfectly. Your service is exceptional.", "Nondumiso M.", 5),
    ("It was a pleasure working with you. Everything was very professional, and the marketing was done perfectly.", "Slindile G.", 5),
    ("Very great service, quick TAT and excellent quality. Highly recommended ZM Results.", "Lindokuhle L.", 5),
]
TESTIMONIAL_CARDS = "".join(
    f'''<figure class="review-card"><div class="review-stars" role="img" aria-label="{s} out of 5 stars">{"★" * s}<span>{"★" * (5 - s)}</span></div><blockquote>“{html.escape(q)}”</blockquote><figcaption><b>{html.escape(n)}</b><span>Google review</span></figcaption></figure>'''
    for q, n, s in TESTIMONIALS)

# ---------------- HOME ----------------
home_faq = [
    ("What's included in the 90-Day Google Growth Plan?",
     "A complete SEO audit and strategy, local SEO and Google Business Profile optimisation, website optimisation, a content and keyword strategy, and monthly reporting and support, all for a one-time investment of R15 000."),
    ("Is the R15 000 a monthly fee?",
     "No. The 90-Day Google Growth Plan is a one-time investment, not a monthly retainer."),
    ("Do I have to sign a long-term contract?",
     "No. We don't lock you into long-term contracts. We'd rather keep your business by getting you results."),
    ("How long does SEO take to work?",
     "SEO builds over time. The 90-day plan is designed to build real page-one momentum, and most businesses see rankings and enquiries keep improving in the months after the core work is done. We'll give you an honest view of your market in your free audit."),
    ("What happens in the free growth audit?",
     "We look at how your business currently shows up on Google, your website and your competitors, then tell you where the biggest opportunities are. There's no obligation to buy anything."),
    ("Which areas do you work in?",
     "ZM Results is based in Montclair, Durban and works with small businesses across Durban, Umhlanga, Ballito, Pinetown, Pietermaritzburg and the rest of KwaZulu-Natal."),
    ("Can you fix my Google Business Profile?",
     "Yes. We set up or fix your Google Business Profile: the right categories, a full services list, photos, posts and a booking link, so you show up in Google Maps when people nearby search for what you do."),
    ("Do you run Google Ads?",
     "Yes. We set up and manage Google Ads so your ads show to people searching for exactly what you sell, and we track every call and enquiry so you can see what your money brings in."),
    ("Do you build websites?",
     "Yes. We design websites that load fast on a phone, show your name, area and phone number clearly, and are built to rank on Google from day one."),
    ("Who will I deal with?",
     "You deal directly with Zusakhe, the founder and the person doing the work. You get a plain-language report every month, so you always know what we did and why."),
]
home = f"""
      <section class="hero">
        <div class="container hero-grid">
          <div class="hero-copy">
            <p class="eyebrow">SEO · Google Ads · Social media · Websites</p>
            <h1 class="hero-title">Marketing agency in Durban.<br /><span>Not on page one? Your competitors are.</span></h1>
            <p class="hero-lead">Right now someone in Durban is searching Google for what you sell, and calling whoever shows up first. ZM Results gets your business onto page one and into Google Maps with SEO, Google Ads, social media and websites. No long-term contracts.</p>
            <div class="hero-actions"><a class="button button-accent" href="#contact">See where you rank, free <span>→</span></a><a class="text-link" href="#process">How it works <span>→</span></a></div>
            <p class="hero-note"><span class="spark">✦</span> Free audit of where you rank, yours to keep</p>
          </div>
        </div>
      </section>

      <section class="trust-bar"><div class="container trust-inner"><span>WHAT YOU GET</span><div class="trust-items"><strong>No long-term contracts</strong><strong>A report every month</strong><strong>You deal with the person doing the work</strong></div></div></section>

      <section class="reviews section" id="reviews"><div class="container">
        <div class="section-head centered"><p class="eyebrow">Client reviews</p><h2>What our clients<br /><em>say about us.</em></h2></div>
        <div class="review-grid">{TESTIMONIAL_CARDS}</div>
        <div class="reviews-actions"><a class="button button-dark" href="#contact">Get your free audit <span>→</span></a><a class="text-link" href="{MAPS_URL}" target="_blank" rel="noopener">Read all our Google reviews <span>→</span></a></div>
      </div></section>

      <section class="clients section" id="clients"><div class="container">
        <div class="section-head centered"><p class="eyebrow">Our clients</p><h2>Businesses we've<br /><em>worked with.</em></h2><p class="section-intro">Attorneys, logistics companies, contractors and repair shops in KZN and the Western Cape.</p></div>
        <ul class="client-grid">{CLIENT_TILES}</ul>
      </div></section>

      <section class="services section" id="services"><div class="container"><div class="section-head"><div><p class="eyebrow">What we do</p><h2>SEO, Google Ads, social media<br /><em>and website design.</em></h2></div><p class="section-intro">We're the internet marketing team that gets people searching for you to find you, trust you and pick up the phone.</p></div><div class="service-grid">
        <article class="service-card featured"><span class="service-number">01</span><span class="service-icon">⌕</span><h3>SEO that gets you<br />on page one</h3><p>We fix your website and Google profile so you rank higher and get calls from people ready to buy.</p><a href="seo-durban.html">Explore SEO <span>→</span></a></article>
        <article class="service-card"><span class="service-number">02</span><span class="service-icon">◎</span><h3>Social media that<br />keeps you top of mind</h3><p>We make and post your content, so people who check you out before they call see a busy, real business.</p><a href="social-media-management-durban.html">Explore social media <span>→</span></a></article>
        <article class="service-card"><span class="service-number">03</span><span class="service-icon">↗</span><h3>Google Ads that<br />drive real leads</h3><p>The advertising agency for owners who hate wasting money. Your ads show to people searching for exactly what you do, and every enquiry gets tracked.</p><a href="google-ads-durban.html">Explore Google Ads <span>→</span></a></article>
        <article class="service-card"><span class="service-number">04</span><span class="service-icon">▭</span><h3>Websites that turn<br />visitors into calls</h3><p>Website designer and SEO team in one. Your site loads fast on a phone and is built to rank from day one.</p><a href="website-design-durban.html">Explore website design <span>→</span></a></article>
        <article class="service-card"><span class="service-number">05</span><span class="service-icon">✓</span><h3>A marketing consultant<br />in your corner</h3><p>Not sure where your marketing money should go? We look at your area, your budget and what people search, then give you a plan you can act on.</p><a href="contact.html">Get a free growth audit <span>→</span></a></article>
        <article class="service-card"><span class="service-number">06</span><span class="service-icon">✆</span><h3>Chatbots that answer<br />after hours</h3><p>A chatbot on your website or WhatsApp that answers the usual questions and takes the enquiry while you're on a job.</p><a href="chatbot-ai-integration-durban.html">Explore chatbots <span>→</span></a></article>
      </div></div></section>

      <section class="promise section"><div class="container promise-grid"><div><p class="eyebrow">Our promise</p><h2>Local SEO and Google Maps,<br /><em>so people find you first.</em></h2><p class="promise-copy">People call one of the first few businesses Google Maps shows them. If you're not there, they call someone who is. We fix your Google profile, reviews and website so those calls come to you.</p><a class="button button-dark" href="#contact">See where you rank, free <span>→</span></a></div><div class="promise-stats"><div class="big-stat"><strong>90</strong><span>days to page-one<br />momentum</span></div><div class="stat-row"><div><strong>R15k</strong><span>all-in SEO<br />investment</span></div><div><strong>1</strong><span>person to deal with,<br />the one doing the work</span></div></div></div></div></section>

      <section class="process section" id="process"><div class="container"><div class="section-head centered"><p class="eyebrow">How it works</p><h2>Four steps.<br /><em>You always know what's next.</em></h2><p class="section-intro">Plain words, a report every month, and you can ask us anything.</p></div><div class="steps"><article><span>01</span><h3>We audit</h3><p>We look at where you are now and find the biggest opportunities.</p></article><article><span>02</span><h3>We plan</h3><p>We build a strategy around your goals, your market and your budget.</p></article><article><span>03</span><h3>We do the work</h3><p>SEO, your Google profile, content, social and ads, done for you.</p></article><article><span>04</span><h3>You get the calls</h3><p>More people find you on Google, and more of them get in touch.</p></article></div></div></section>

      <section class="pricing section" id="pricing"><div class="container pricing-grid"><div><p class="eyebrow">Our flagship offer</p><h2>The 90-Day Google<br /><em>Growth Plan.</em></h2><p>Our most popular package for businesses ready to be seen and chosen more often.</p><ul class="check-list"><li>Complete SEO audit &amp; strategy</li><li>Local SEO &amp; Google Business Profile</li><li>Website optimisation</li><li>Content &amp; keyword strategy</li><li>Monthly reporting &amp; support</li></ul></div><div class="price-box"><p class="price-label">90-Day Google Growth Plan</p><div class="price">R15 000</div><span class="once">one-time investment · no monthly retainer</span><div class="price-divider"></div><p>Pay once for 90 days of work. No monthly retainer.</p><a class="button button-accent" href="#contact" data-service="90-Day Google Growth Plan">Claim your growth plan <span>→</span></a><small>Start with the free audit, so you know it fits before you pay.</small></div></div></section>

      <section class="section map-section"><div class="container"><div class="section-head centered"><p class="eyebrow">Find us</p><h2>ZM Results on<br /><em>Google Maps.</em></h2><p class="section-intro">See our reviews, opening hours and directions on our Google Business Profile.</p></div><div class="map-embed"><iframe src="{MAP_EMBED}" title="ZM Results Marketing Agency on Google Maps" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>

      <section class="faq section" id="faq"><div class="container"><div class="section-head centered"><p class="eyebrow">Questions</p><h2>Questions about our<br /><em>marketing agency.</em></h2></div><div class="faq-list">{faq_html(home_faq)}</div></div></section>

      {contact()}"""
urls.append(page("index.html", "BEST Marketing Agency Durban | Looking for SEO, Local SEO, Google Ads, Social Media Management or Website Design near me? ZM Results Marketing Agency gets Durban and KZN businesses found on Google",
                 "ZM Results helps Durban businesses get found, trusted and chosen with SEO, social media management and Google Ads. Get a free growth audit.",
                 home, schema=[
                     {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "ZM Results", "publisher": {"@id": BASE + "/#business"}},
                     {"@type": "Offer", "name": "90-Day Google Growth Plan", "price": "15000", "priceCurrency": "ZAR", "seller": {"@id": BASE + "/#business"}},
                     faq_schema(home_faq)]))


# ---------------- SERVICE PAGE BUILDER ----------------
def service_page(file, crumb, title, desc, eyebrow, h1, lead, intro_lead, intro_body, fit, features, steps, faq, cta, preselect, service_name, active, extra=""):
    feats = "".join(f'<article><span class="service-icon">{i}</span><h3>{h}</h3><p>{p}</p></article>' for i, h, p in features)
    step_html = "".join(f"<article><span>{n:02d}</span><h3>{h}</h3><p>{p}</p></article>" for n, (h, p) in enumerate(steps, 1))
    fit_html = "".join(f"<li>{x}</li>" for x in fit)
    body = f"""
      <section class="page-hero"><div class="container">
        <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="services.html">Services</a> / <span>{crumb}</span></nav>
        <p class="eyebrow">{eyebrow}</p>
        <h1>{h1}</h1>
        <p class="hero-lead">{lead}</p>
        <div class="hero-actions"><a class="button button-accent" href="#contact">Get your free audit <span>→</span></a><a class="text-link" href="#included">What's included <span>→</span></a></div>
      </div></section>

      <section class="section"><div class="container split">
        <div class="prose"><p class="lead">{intro_lead}</p>{intro_body}<p>We work with businesses across Durban and nearby, including <a href="marketing-agency-umhlanga.html">Umhlanga</a>, <a href="marketing-agency-ballito.html">Ballito</a>, <a href="marketing-agency-pinetown.html">Pinetown</a> and <a href="marketing-agency-pietermaritzburg.html">Pietermaritzburg</a>.</p></div>
        <div class="fit-box"><h3>A good fit if you…</h3><ul class="check-list">{fit_html}</ul></div>
      </div></section>

      <section class="section" id="included" style="padding-top:0"><div class="container">
        <div class="section-head"><div><p class="eyebrow">What's included</p><h2>Everything you need,<br /><em>nothing you don't.</em></h2></div><p class="section-intro">Clear deliverables, plain-language reporting and a direct line to the person doing the work.</p></div>
        <div class="feature-grid">{feats}</div>
      </div></section>

      <section class="process section" style="background:var(--paper-dark)"><div class="container">
        <div class="section-head centered"><p class="eyebrow">How it works</p><h2>From audit to <em>results.</em></h2></div>
        <div class="steps">{step_html}</div>
      </div></section>

      {extra}{cta_band(*cta)}

      <section class="faq section"><div class="container"><div class="section-head centered"><p class="eyebrow">Questions</p><h2>{crumb} <em>FAQs</em></h2></div><div class="faq-list">{faq_html(faq)}</div></div></section>

      {contact(eyebrow="Free growth audit", title="Let's see where<br /><em>you stand.</em>", preselect=preselect)}"""
    schema = [
        {"@type": "Service", "name": service_name, "serviceType": service_name, "provider": {"@id": BASE + "/#business"},
         "areaServed": {"@type": "City", "name": "Durban"}, "url": f"{BASE}/{file}", "description": desc},
        breadcrumb_schema(crumb, file), faq_schema(faq)]
    urls.append(page(file, title, desc, body, active=active, schema=schema))


service_page(
    "seo-durban.html", "SEO",
    "SEO Durban | Get Your Business on Page One of Google | ZM Results",
    "SEO services for Durban businesses. We fix and grow your website so ready-to-buy customers find you first on Google. 90-day plan: R15 000.",
    "Search engine optimisation", "SEO in Durban.<br /><span>Get on page one. Stay there.</span>",
    "SEO for Durban businesses that want more calls, enquiries and walk-ins from people already searching for what they sell.",
    "Most people never scroll past the first page of Google. If you're not there, your competitors get the call.",
    "<p>We make your business easier for Google to understand and easier for customers to choose: a faster, clearer website, a strong Google Business Profile, content that matches what Durban customers actually search for, and steady reputation building.</p><p>Our flagship <a href='/#pricing'>90-Day Google Growth Plan</a> packages all of this for a one-time R15 000. Comparing quotes? Our guide on <a href='how-much-does-seo-cost-south-africa.html'>what SEO costs in South Africa</a> explains what drives the price.</p><p>Do most of your customers find you on Google Maps? Start with <a href='local-seo-durban.html'>local SEO in Durban</a>.</p>",
    ["Serve customers in Durban or greater eThekwini", "Get most of your work from calls, WhatsApps or walk-ins", "Have a website that isn't bringing in enquiries", "Want growth you own, not just paid clicks"],
    [("⌕", "SEO audit & roadmap", "A full review of your site, rankings and competitors, turned into a prioritised plan."),
     ("◉", "Google Business Profile", "Set up, optimised and kept active so you show up in the map pack and \"near me\" searches."),
     ("⚙", "Website optimisation", "Speed, mobile experience, page titles, structure and technical fixes Google rewards."),
     ("✎", "Keyword & content strategy", "Pages and content built around what your customers actually type into Google."),
     ("★", "Reviews & local trust", "A simple system to earn more Google reviews and consistent local listings."),
     ("↗", "Monthly reporting", "Plain-language reports on rankings, traffic and enquiries — and what we're doing next.")],
    [("Audit", "We benchmark your rankings, site health and competitors."), ("Fix", "We sort out the technical and on-page issues holding you back."),
     ("Build", "We grow your content, profile and local authority."), ("Report", "Monthly updates so you always see progress.")],
    [("How much does SEO cost?", "Our 90-Day Google Growth Plan is a one-time R15 000 and covers the audit, strategy, local SEO, website optimisation, content strategy and monthly reporting. We'll confirm the right scope after your free audit."),
     ("How long until I see results?", "SEO builds momentum over time. Within 90 days we aim to have the foundations in place and rankings moving; competitive industries can take longer. Your free audit will give you an honest picture of your market."),
     ("Can you guarantee the number one spot?", "No honest agency can guarantee a specific Google position, because Google controls the rankings. What we do commit to is doing the work that moves rankings and showing you clearly what's changing."),
     ("Do I need a new website?", "Not usually. Most sites can be improved. If something is seriously holding you back, we'll tell you in the audit.")],
    ("Start with clarity", "Find out what's stopping you ranking.", "Your free audit shows exactly where you stand on Google and the quickest wins available."),
    "SEO & Google rankings", "Search engine optimisation (SEO)", "seo")

LOCAL_SEO_EXTRA = """<section class="section"><div class="container">
        <div class="section-head"><div><p class="eyebrow">How the map works</p><h2>How Google picks <em>the three.</em></h2></div><p class="section-intro">Google says local results come down to relevance, distance and prominence. You control two of them.</p></div>
        <div class="split">
          <div class="prose">
            <h3>Relevance</h3>
            <p>Does your profile match what the person typed? If you fix geysers but your profile only says "plumber", Google has to guess. We make sure it doesn't.</p>
            <h3>Distance</h3>
            <p>How far are you from the person searching? Nobody can change this one. A business in Pinetown has a harder time showing up for someone standing in Umhlanga.</p>
            <p>So if an agency promises you the top spot on the map across all of Durban, walk away.</p>
            <h3>Prominence</h3>
            <p>How well known and trusted are you? Reviews count here. So do links and mentions on other websites. This is where a small business can beat a bigger one that got lazy.</p>
          </div>
          <div class="prose">
            <h3>Local SEO or SEO: which one first?</h3>
            <p><strong>Start with local SEO</strong> if people search for you when they're nearby or need someone to come out: plumbers, salons, dentists, attorneys, mechanics, takeaways.</p>
            <p><strong>Start with <a href="seo-durban.html">SEO for your website</a></strong> if customers compare options and read up before they buy, or if you sell all over South Africa.</p>
            <p>Plenty of businesses need both. They feed each other, because Google also looks at your website when it ranks your profile. If yours is slow or thin, a <a href="website-design-durban.html">website upgrade</a> may come first.</p>
            <h3>Where we work</h3>
            <p>We're based in Montclair, so the south and west of the city are on our doorstep: <a href="marketing-agency-bluff.html">Bluff</a>, <a href="marketing-agency-queensburgh.html">Queensburgh</a>, <a href="marketing-agency-chatsworth.html">Chatsworth</a> and <a href="marketing-agency-umlazi.html">Umlazi</a>. We can meet you at your business.</p>
          </div>
        </div>
      </div></section>

      """

service_page(
    "local-seo-durban.html", "Local SEO",
    "BEST Local SEO Durban | Google Maps, Google Business Profile & Reviews near me | ZM Results Marketing Agency",
    "Local SEO for Durban businesses. Show up on Google Maps when nearby customers search, and get more calls. Free audit, no long-term contract.",
    "Google Maps & local search", "Local SEO in Durban.<br /><span>Get found on the map.</span>",
    "ZM Results provides local SEO for small businesses across Durban and KZN. We work on your Google Business Profile, your reviews and your website so nearby customers find you and call.",
    "Someone in Durban North has a burst pipe. They grab their phone, search for a plumber, and Google shows a map with three names. One of them gets the call.",
    "<p>Local SEO is the work of getting your business into those three spots. The customer is close by, they need help now, and most of them won't scroll any further.</p><p>You can be the best at what you do and still not be on that map. It's usually small things: the wrong category, no recent photos, an old phone number on some directory. Small things cost you calls.</p><p>We started ZM Results to give the local guy a fighting chance, just like the big major companies. The map is where that chance is best.</p>",
    ["Serve customers in and around Durban", "Get your work from calls, WhatsApps or walk-ins", "Can't find your own business on Google Maps", "Have happy customers but only a few reviews"],
    [("◉", "Google Business Profile", "Categories, services, photos, hours and description, set up properly and kept up to date."),
     ("★", "Google reviews", "A simple way to ask every customer, so reviews keep coming in. Real ones only."),
     ("⚑", "Business listings", "The same name, address and phone number everywhere, so Google trusts your details."),
     ("⌕", "Local pages", "Pages on your website for the services you offer and the areas you cover."),
     ("✎", "Profile updates", "Posts and photos from your real jobs, so your profile never looks abandoned."),
     ("↗", "Monthly reporting", "Where you show up on the map, how you moved, and what we do next. In plain words.")],
    [("Check", "We search the way your customers do and see where you show up."), ("Fix", "We correct your profile, listings and website."),
     ("Build", "We grow your reviews, photos and local pages."), ("Report", "You see what changed, every month.")],
    [("What is local SEO?", "It's the work that helps your business show up when people nearby search on Google and Google Maps. It covers your Google Business Profile, your reviews, your listings on other sites and your website."),
     ("How much does local SEO cost in Durban?", "Local SEO is part of our 90-Day Google Growth Plan, a once-off R15 000. It also covers your SEO audit, website optimisation, content strategy and monthly reporting. See <a href='how-much-does-seo-cost-south-africa.html'>what SEO costs in South Africa</a> before you compare quotes."),
     ("How long does local SEO take?", "Fixes to your profile can show within weeks. Reviews and trust take longer, and a busy trade takes longer than a quiet one. After your free audit we'll tell you what to expect in your area."),
     ("Can you guarantee a top 3 spot on Google Maps?", "No, and nobody honest can. Google decides, and how close the customer is plays a big part. We do the work that moves you up and show you the results."),
     ("I work from home. Can I still show up on Google Maps?", "Yes. If you travel to your customers, Google lets you hide your address and list the areas you serve instead."),
     ("Do I need a website for local SEO?", "You can show up without one, but a good website helps you rank and gives people a reason to choose you. If you have one already, we work with it."),
     ("Can I do some of this myself?", "Yes. Start with our free <a href='google-business-profile-guide.html'>Google Business Profile guide</a> and our tips on <a href='how-to-get-more-google-reviews.html'>getting more Google reviews</a>. When you'd rather be on the job than on your profile, call us.")],
    ("See where you stand", "Are you on the map?", "We'll check where your business shows up on Google Maps and tell you what to fix first. It's free."),
    "SEO & Google rankings", "Local SEO", "seo", extra=LOCAL_SEO_EXTRA)

service_page(
    "social-media-management-durban.html", "Social media",
    "Social Media Management Durban | Content & Posting | ZM Results",
    "Social media management for Durban businesses: content planning, design, captions, posting and engagement on Facebook, Instagram and more.",
    "Content & posting", "Social media management in Durban.<br /><span>Stay top of mind.</span>",
    "Consistent, on-brand social media that keeps your business in front of local customers — without you having to think about what to post.",
    "Customers check your socials before they call. An empty or outdated page costs you trust.",
    "<p>We plan, create and publish content that shows off your work, answers customer questions and gives people a reason to choose you. You approve the plan; we handle the rest.</p><p>Social works best alongside <a href='seo-durban.html'>SEO</a>: Google brings people to you, and your socials help convince them.</p>",
    ["Know you should post more but never have time", "Have great work that nobody is seeing", "Want a consistent, professional look", "Get enquiries through Facebook, Instagram or WhatsApp"],
    [("◎", "Content plan", "A monthly content calendar built around your services, seasons and promotions."),
     ("✎", "Design & captions", "On-brand graphics and captions written to get people engaging and enquiring."),
     ("⏱", "Scheduling & posting", "Posts go out consistently on the platforms that matter for your business."),
     ("☺", "Community support", "Help staying on top of comments and messages so no enquiry goes cold."),
     ("✦", "Profile clean-up", "Bios, links, contact buttons and highlights set up to convert visitors."),
     ("↗", "Monthly review", "What performed, what didn't, and what we'll do next month.")],
    [("Discover", "We learn your brand, customers and goals."), ("Plan", "You get a monthly content calendar to approve."),
     ("Create & post", "We design, write and publish on schedule."), ("Review", "Monthly results and improvements.")],
    [("Which platforms do you manage?", "Usually Facebook and Instagram, and others like LinkedIn or TikTok where your customers are. We'll recommend the right mix in your audit."),
     ("How much does social media management cost?", "It depends on how many platforms and posts you need. We'll give you a clear monthly quote after your free audit — no long-term contract."),
     ("Do I need to supply photos?", "Photos of your real work, team and premises perform best, so we'll guide you on what to capture. We can also create graphics and use quality stock where it fits."),
     ("Will I approve posts before they go out?", "Yes. You'll see and approve the content plan before anything is published.")],
    ("Start with clarity", "Not sure what to post?", "We'll review your current pages and show you what a consistent, effective month of content looks like."),
    "Social media management", "Social media management", "social")

service_page(
    "google-ads-durban.html", "Google Ads",
    "Google Ads Management Durban | Leads From Paid Search | ZM Results",
    "Google Ads management for Durban businesses. Campaigns built to reach people searching for your services, with conversion tracking and ongoing optimisation.",
    "Paid search", "Google Ads in Durban.<br /><span>Get leads this week.</span>",
    "Google Ads put your business at the top of search results right now — in front of Durban customers already looking for what you offer.",
    "SEO takes time. Google Ads can start bringing enquiries as soon as your campaign is live.",
    "<p>We build tightly targeted campaigns around high-intent searches, write ads that earn the click, and track every call and form so you know exactly what you're getting for your budget.</p><p>Many clients use ads for fast leads while <a href='seo-durban.html'>SEO</a> builds long-term visibility. Not sure what to spend? Read <a href='how-much-to-spend-on-google-ads.html'>how to set a starting Google Ads budget</a>.</p>",
    ["Need enquiries quickly", "Have tried Google Ads and wasted budget", "Want to know exactly which ads bring in leads", "Serve a clear local area"],
    [("↗", "Campaign setup", "Account structure, keywords, locations and schedules built around your best customers."),
     ("✎", "Ad copy", "Clear, compelling ads with the right extensions — call, location and more."),
     ("◎", "Conversion tracking", "Calls, WhatsApps and form submissions tracked so results are measurable."),
     ("⌕", "Negative keywords", "Ongoing filtering so you stop paying for irrelevant clicks."),
     ("⚙", "Landing page guidance", "Recommendations to turn more clicks into enquiries."),
     ("★", "Optimisation & reporting", "Regular bid and budget tuning, with a simple monthly report.")],
    [("Audit", "We review your market, competitors and any past campaigns."), ("Build", "Keywords, ads and tracking set up properly."),
     ("Launch", "Campaigns go live, watched closely from day one."), ("Optimise", "We cut waste and scale what works.")],
    [("How much should I spend on Google Ads?", "It depends on your industry and area. We'll recommend a starting budget in your free audit. Your ad spend is paid directly to Google, separately from our management fee."),
     ("How quickly will I get leads?", "Ads can start showing as soon as the campaign is approved and live. The first few weeks are about learning what converts, then we optimise."),
     ("I tried Google Ads before and it didn't work. Why would this be different?", "The most common causes are broad targeting, missing negative keywords and no conversion tracking. We fix those first, so every rand is accounted for."),
     ("Do you lock me into a contract?", "No long-term contracts. You stay because it's working.")],
    ("Start with clarity", "Stop guessing with your ad budget.", "We'll review your market and show you what a focused Durban campaign could look like."),
    "Google Ads", "Google Ads management", "ads")


service_page(
    "website-design-durban.html", "Website design",
    "Website Design Durban | New Sites & Upgrades | ZM Results",
    "Website design and upgrades for Durban businesses: fast, mobile-friendly sites built to rank on Google and turn visitors into calls and enquiries.",
    "New sites & upgrades", "Website design in Durban.<br /><span>A site that works for you.</span>",
    "New websites and upgrades for Durban businesses: fast, mobile-friendly and built from day one to show up on Google and turn visitors into enquiries.",
    "Most visitors decide within seconds whether to stay, call or leave. Your website should make that decision easy.",
    "<p>We design clear, fast websites that work properly on phones, explain what you do in plain language and make it effortless to call, WhatsApp or send an enquiry. Every site is built with <a href='seo-durban.html'>SEO</a> in mind from the start, so it's ready to rank instead of needing to be fixed later.</p><p>Already have a website? We can upgrade it, improving speed, design, mobile layout and the path to an enquiry, without starting from scratch. Budgeting for a new site? See <a href='how-much-does-a-website-cost-south-africa.html'>what a website costs in South Africa</a>.</p>",
    ["Don't have a website yet, or aren't proud of your current one", "Get visitors but very few enquiries", "Have a site that's slow or hard to use on a phone", "Want a site you can grow with SEO and Google Ads"],
    [("✎", "Custom design", "A clean, professional design built around your brand, logo and colours, not a generic template."),
     ("☎", "Built to convert", "Clear calls to action, click-to-call and WhatsApp buttons, and enquiry forms that land in your inbox."),
     ("⚙", "Fast & mobile-first", "Lightweight pages that load quickly and work properly on every phone and screen size."),
     ("⌕", "SEO-ready", "Page titles, descriptions, structure and Google Search Console set up correctly from launch."),
     ("◎", "Upgrades & redesigns", "Refresh an existing site with new pages, better speed, a modern design and clearer messaging."),
     ("★", "Ongoing support", "Changes, new pages and updates when you need them, so your site keeps up with your business.")],
    [("Discover", "We learn about your business, customers and goals."), ("Design", "You see and approve the layout and content."),
     ("Build", "We build, test on every device and set up tracking."), ("Launch", "Your site goes live, connected to Google and ready to grow.")],
    [("How long does a new website take?", "It depends on the size of the site and how quickly the content is ready. We'll give you a clear timeline after your free consultation."),
     ("How much does a website cost?", "It depends on how many pages and features you need. We'll give you a clear, fixed quote before any work starts."),
     ("Can you improve my existing website instead of building a new one?", "Yes. Often an upgrade, with better speed, mobile layout, clearer content and stronger calls to action, gets you most of the benefit at a lower cost."),
     ("Will my new website show up on Google?", "We build every site to be search-friendly and connect it to Google Search Console. To rank for competitive searches, most businesses pair their website with our SEO service.")],
    ("Start with clarity", "Is your website costing you customers?", "We'll review your current site, or your plans for one, and show you what to fix first."),
    "Website design", "Website design", "services")

service_page(
    "chatbot-ai-integration-durban.html", "Chatbots & AI",
    "Chatbot & AI Integration Durban | ZM Results",
    "Chatbots and AI assistants for Durban businesses: answer customer questions on your website or WhatsApp and capture leads, even after hours.",
    "Website & WhatsApp chatbots", "Chatbots & AI in Durban.<br /><span>Answer every enquiry, even after hours.</span>",
    "We add chatbots and AI assistants to your website and WhatsApp, so customers get quick answers and you don't miss leads while you're busy or closed.",
    "When a customer can't get a quick answer, many simply move on to the next business.",
    "<p>A well-built chatbot answers common questions straight away (services, hours, areas you cover, how to book) and then collects the customer's details so you can follow up. It doesn't replace you. It makes sure nobody slips through the cracks while you're on a job, in a meeting or asleep.</p><p>We set it up around your real business information, test it carefully, and make it easy for customers to reach a real person. Chatbots work best alongside a strong <a href='website-design-durban.html'>website</a> and <a href='seo-durban.html'>SEO</a> that bring visitors in.</p>",
    ["Get the same customer questions over and over", "Miss enquiries after hours or while you're busy", "Get more WhatsApp messages than you can answer quickly", "Want to capture more leads from the visitors you already get"],
    [("◎", "Website chatbot", "A chat assistant on your website that answers questions and guides visitors to book or enquire."),
     ("☏", "WhatsApp automation", "Instant replies and FAQs for WhatsApp Business, with an easy handover to you."),
     ("✎", "Set up for your business", "Built around your services, hours and policies, so answers are accurate and sound like you."),
     ("☎", "Lead capture", "Collects names, numbers and what the customer needs, and sends them straight to you."),
     ("⚙", "Connected to your tools", "Links with your email, forms or booking system where possible, so leads land where you work."),
     ("★", "Monitoring & improvements", "We review conversations and improve the answers over time.")],
    [("Map", "We list the questions customers ask and what a good answer looks like."), ("Build", "We set up the assistant using information you approve."),
     ("Test", "We test it thoroughly before customers ever see it."), ("Launch & refine", "It goes live, and we keep improving it based on real conversations.")],
    [("Will a chatbot give customers wrong answers?", "We set it up only around information you approve, test it before launch, and configure it to hand over to you when it isn't sure instead of guessing."),
     ("Can it work on WhatsApp?", "Yes. We can set up automated replies and FAQs for WhatsApp Business, with an easy way for customers to reach you directly."),
     ("What about customers' personal information?", "We set chatbots up to collect only what you need to follow up, and help you handle that information in line with POPIA."),
     ("How much does it cost?", "It depends on where it runs (website, WhatsApp or both) and how much it needs to do. We'll give you a clear quote after a free consultation.")],
    ("Start with clarity", "How many enquiries are you missing?", "We'll look at how customers contact you now and show you where a chatbot could help."),
    "Chatbot & AI integration", "Chatbot and AI integration", "services")


# ---------------- SERVICES HUB ----------------
services_faq = [
    ("Which service should I start with?",
     "It depends on how your customers find you. If they search nearby, like they do for a plumber or an attorney, start with <a href='local-seo-durban.html'>your Google profile and local SEO</a>. If you need enquiries this month, start with <a href='google-ads-durban.html'>Google Ads</a>. Not sure? The free audit will tell you."),
    ("What do your services cost?",
     "Our 90-Day Google Growth Plan is R15 000, once off. Websites get a fixed quote and social media gets a monthly quote. For Google Ads, your ad budget goes straight to Google and our fee is separate. You always know the price before we start."),
    ("Will I really get more customers?",
     "Nobody honest can promise you a number. We get you in front of people already searching for what you sell. Then we send you a plain report every month, so you can see what it brings in."),
    ("Do I have to sign a long contract?",
     "No. We don't lock you in, and you own everything we set up for you."),
    ("Who will do the work?",
     "Zusakhe, the founder. You deal directly with him from the first call. <a href='about.html'>Read more about him here</a>."),
]
hub = f"""
      <section class="page-hero"><div class="container">
        <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <span>Services</span></nav>
        <p class="eyebrow">Services</p>
        <h1>Marketing services in Durban.<br /><span>Marketing that moves business.</span></h1>
        <p class="hero-lead">From page-one SEO and high-intent Google Ads to websites that convert and chatbots that answer after hours, we help Durban businesses get seen and chosen by the right customers.</p>
      </div></section>
      <section class="section"><div class="container"><div class="service-detail-grid">
        <article><span class="service-icon">⌕</span><p class="eyebrow">01 · Search</p><h2>SEO &amp; Google rankings</h2><p>Keyword research, technical improvements, local SEO, Google Business Profile optimisation and conversion-focused content.</p><ul class="check-list"><li>SEO audit and roadmap</li><li><a href="local-seo-durban.html">Local SEO and Google Maps</a></li><li>Google Business Profile growth</li><li>Monthly progress reporting</li></ul><a class="button button-dark" href="seo-durban.html">Explore SEO <span>→</span></a></article>
        <article><span class="service-icon">◎</span><p class="eyebrow">02 · Social</p><h2>Social media management</h2><p>A consistent social presence designed around your brand, audience and business goals.</p><ul class="check-list"><li>Content planning and captions</li><li>Design and posting</li><li>Community engagement support</li><li>Monthly performance review</li></ul><a class="button button-dark" href="social-media-management-durban.html">Explore social media <span>→</span></a></article>
        <article><span class="service-icon">↗</span><p class="eyebrow">03 · Paid growth</p><h2>Google Ads</h2><p>Reach people already searching for your services with structured campaigns, clear targeting and ongoing optimisation.</p><ul class="check-list"><li>Campaign setup and targeting</li><li>Ad copy and landing page guidance</li><li>Conversion tracking</li><li>Budget optimisation</li></ul><a class="button button-dark" href="google-ads-durban.html">Explore Google Ads <span>→</span></a></article>
        <article><span class="service-icon">✎</span><p class="eyebrow">04 · Websites</p><h2>Website design</h2><p>Fast, mobile-friendly websites and upgrades, built to rank on Google and turn visitors into enquiries.</p><ul class="check-list"><li>Custom design for your brand</li><li>Click-to-call, WhatsApp and enquiry forms</li><li>SEO-ready from launch</li><li>Upgrades for existing sites</li></ul><a class="button button-dark" href="website-design-durban.html">Explore website design <span>→</span></a></article>
        <article><span class="service-icon">◎</span><p class="eyebrow">05 · Automation</p><h2>Chatbots &amp; AI</h2><p>Chat assistants for your website and WhatsApp that answer common questions and capture leads, even after hours.</p><ul class="check-list"><li>Website chatbot</li><li>WhatsApp automation</li><li>Lead capture to your inbox</li><li>Ongoing improvements</li></ul><a class="button button-dark" href="chatbot-ai-integration-durban.html">Explore chatbots &amp; AI <span>→</span></a></article>
      </div></div></section>
      {faq_section(services_faq, "Services <em>FAQs</em>")}
      {cta_band("Start with clarity", "Not sure what your business needs?", "Book a free growth audit and we'll identify the best opportunities for your business.")}
      {contact(preselect="Everything / not sure yet")}"""
urls.append(page("services.html", "Marketing Services Durban | SEO, Google Ads, Social Media & Websites | ZM Results",
                 "Explore ZM Results services in Durban: SEO and Google rankings, social media management and Google Ads management.",
                 hub, active="services", schema=[breadcrumb_schema("Services", "services.html"), faq_schema(services_faq)]))

# ---------------- ABOUT ----------------
about_faq = [
    ("Who runs ZM Results?", "ZM Results was founded by Zusakhe Mazibu, who leads the work for every client. You deal directly with the person doing the work."),
    ("When was ZM Results started?", "ZM Results was started in 2023 in Durban."),
    ("Where is ZM Results based, and which areas do you cover?", "We're based in Durban and work with businesses across KwaZulu-Natal, including Umhlanga, Ballito, Pinetown and Pietermaritzburg."),
    ("Do I have to sign a long-term contract?", "No. There are no long-term contracts. Our flagship 90-Day Google Growth Plan is a once-off R15 000, with no monthly retainer."),
    ("How do I start?", "Ask for a free growth audit. We look at how your business shows up on Google today and tell you where the biggest opportunities are, with no obligation to buy."),
]
about = f"""
      <section class="page-hero"><div class="container">
        <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <span>About</span></nav>
        <p class="eyebrow">About ZM Results</p>
        <h1>Giving local businesses<br /><span>a fighting chance.</span></h1>
        <p class="hero-lead">{ONE_LINER} We were founded in Durban in 2023 by Zusakhe Mazibu, and we do the marketing work for you.</p>
        <div class="hero-actions"><a class="button button-accent" href="#contact">Get your free audit <span>→</span></a><a class="text-link" href="#story">Our story <span>→</span></a></div>
      </div></section>

      <section class="section" id="story"><div class="container split">
        <div class="prose">
          <p class="lead">Big companies have whole marketing teams. The local business down the road usually has the owner, after hours.</p>
          <p>Zusakhe Mazibu started ZM Results in 2023 to change that. In his words: “I wanted to give the local guy a fighting chance, so that he can have more customers, just like the big major companies.”</p>
          <p>That is still the whole idea. When someone in Durban searches Google for what you sell, your business should be one of the first they find, trust and call, not only the big names with big budgets.</p>
          <p>We do the work for you: <a href="seo-durban.html">SEO</a>, <a href="local-seo-durban.html">local SEO</a> and your Google Business Profile, <a href="google-ads-durban.html">Google Ads</a>, <a href="social-media-management-durban.html">social media management</a>, <a href="website-design-durban.html">website design</a>, and <a href="chatbot-ai-integration-durban.html">chatbots for your website and WhatsApp</a>.</p>
        </div>
        <div class="fit-box" id="zusakhe"><h3>ZM Results at a glance</h3><ul class="check-list">
          <li>Founded in 2023 by Zusakhe Mazibu</li>
          <li>Based in Durban, KwaZulu-Natal</li>
          <li><span>Serving Durban, <a href="marketing-agency-umhlanga.html">Umhlanga</a>, <a href="marketing-agency-ballito.html">Ballito</a>, <a href="marketing-agency-pinetown.html">Pinetown</a> and <a href="marketing-agency-pietermaritzburg.html">Pietermaritzburg</a></span></li>
          <li>Done-for-you marketing for small and growing businesses</li>
          <li>No long-term contracts</li>
          <li>Free growth audit for new clients</li>
        </ul><p style="margin-top:18px"><a href="{LINKEDIN_URL}" target="_blank" rel="noopener" style="color:var(--lime)">Connect with Zusakhe on LinkedIn →</a></p></div>
      </div></section>

      <section class="process section" style="background:var(--paper-dark)"><div class="container">
        <div class="section-head centered"><p class="eyebrow">How we work</p><h2>Simple, honest,<br /><em>tied to results.</em></h2></div>
        <div class="steps">
          <article><span>01</span><h3>You deal with the doer</h3><p>You talk directly to the person doing the work, not an account manager passing messages along.</p></article>
          <article><span>02</span><h3>Plain-language reports</h3><p>Every month you see what we did, what moved and what comes next, without the jargon.</p></article>
          <article><span>03</span><h3>No lock-in</h3><p>No long-term contracts. The <a href="/#pricing">90-Day Google Growth Plan</a> is a once-off R15 000.</p></article>
          <article><span>04</span><h3>Audit first</h3><p>We start with a free growth audit, so you know where you stand before you spend anything.</p></article>
        </div>
      </div></section>

      <section class="clients section"><div class="container">
        <div class="section-head centered"><p class="eyebrow">Who we work with</p><h2>Local businesses<br /><em>across industries.</em></h2><p class="section-intro">From attorneys and logistics companies to contractors and repair shops.</p></div>
        <ul class="client-grid">{CLIENT_TILES}</ul>
      </div></section>

      <section class="reviews section"><div class="container">
        <div class="section-head centered"><p class="eyebrow">Client reviews</p><h2>What our clients<br /><em>say about us.</em></h2></div>
        <div class="review-grid">{TESTIMONIAL_CARDS}</div>
        <div class="reviews-actions"><a class="button button-dark" href="{MAPS_URL}" target="_blank" rel="noopener">Read all our Google reviews <span>→</span></a></div>
      </div></section>

      <section class="faq section"><div class="container"><div class="section-head centered"><p class="eyebrow">Questions</p><h2>About <em>ZM Results</em></h2></div><div class="faq-list">{faq_html(about_faq)}</div></div></section>

      {contact(eyebrow="Free growth audit", title="Let's give your business<br /><em>a fighting chance.</em>")}"""
urls.append(page("about.html", "About ZM Results | Durban Digital Marketing Agency, Founded 2023",
                 "ZM Results helps Durban and KZN small businesses get found on Google and win more customers. Founded in 2023 by Zusakhe Mazibu.",
                 about, active="about", schema=[
                     {"@type": "AboutPage", "url": BASE + "/about.html", "name": "About ZM Results", "about": {"@id": BASE + "/#business"}},
                     {"@type": "Person", "@id": BASE + "/about.html#zusakhe", "name": "Zusakhe Mazibu", "jobTitle": "Founder",
                      "worksFor": {"@id": BASE + "/#business"}, "url": BASE + "/about.html", "sameAs": [LINKEDIN_URL]},
                     breadcrumb_schema("About", "about.html"), faq_schema(about_faq)]))

# ---------------- CONTACT / QUERIES ----------------
query_topics = ["General question", "SEO & Google rankings", "Social media management", "Google Ads",
                "90-Day Google Growth Plan", "Pricing / quote", "Existing client support", "Something else"]
topic_opts = "".join(f"<option>{html.escape(t)}</option>" for t in query_topics)
contact_page = f"""
      <section class="page-hero"><div class="container">
        <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <span>Contact</span></nav>
        <p class="eyebrow">Contact us</p>
        <h1>Got a question?<br /><span>We're here to help.</span></h1>
        <p class="hero-lead">Send us your query using the form below and we'll get back to you as soon as possible. Prefer to chat? WhatsApp or call us on {PHONE_DISPLAY}.</p>
      </div></section>

      <section class="contact section" id="contact">
        <div class="container contact-grid">
          <div>
            <p class="eyebrow">Get in touch</p>
            <h2>Send us<br /><em>your query.</em></h2>
            <p>Whether it's a quick question, a quote, or help with an existing project, tell us what you need and we'll be in contact with you soon.</p>
            <div class="contact-links">
              <a class="whatsapp-link" href="{WA}" target="_blank" rel="noopener">☏ WhatsApp {PHONE_DISPLAY}</a>
              <a href="tel:{PHONE_TEL}">☎ Call {PHONE_DISPLAY}</a>
              <a href="mailto:{EMAIL}">✉ {EMAIL}</a>
              <a href="{REVIEW_URL}" target="_blank" rel="noopener">★ Leave us a Google review</a>
            </div>
          </div>
          <form class="contact-form" data-form="query" action="https://formsubmit.co/{FORM_EMAIL}" method="POST" novalidate>
            <input type="hidden" name="_next" value="{BASE}/thank-you.html" />
            <input type="hidden" name="_subject" value="New website query" />
            <input type="hidden" name="_captcha" value="false" />
            <label class="hp" aria-hidden="true">Leave this empty<input name="company_url" type="text" tabindex="-1" autocomplete="off" /></label>
            <label>Your name<input name="name" type="text" autocomplete="name" required maxlength="100" /></label>
            <label><span>Business name <span class="optional">(optional)</span></span><input name="business_name" type="text" autocomplete="organization" maxlength="120" /></label>
            <label>Email<input name="email" type="email" autocomplete="email" required maxlength="160" /></label>
            <label>Phone number<input name="phone" type="tel" autocomplete="tel" required maxlength="30" inputmode="tel" /></label>
            <label class="full">What is your query about?<select name="service">{topic_opts}</select></label>
            <label class="full">Your message<textarea name="message" required maxlength="2000" rows="6" placeholder="Tell us how we can help…"></textarea></label>
            {HEARD_FIELD}
            <p class="form-status" role="alert"></p>
            <button class="button button-dark" type="submit">Send my query <span>→</span></button>
            <p class="form-note">We'll only use your details to respond to your query.</p>
          </form>
        </div>
      </section>"""
urls.append(page("contact.html", "Contact ZM Results | Digital Marketing Agency Durban | Free Growth Audit",
                 "Contact ZM Results in Durban. Send us your question about SEO, social media or Google Ads and we'll be in contact with you soon.",
                 contact_page, active="contact", schema=[breadcrumb_schema("Contact", "contact.html"),
                 {"@type": "ContactPage", "url": BASE + "/contact.html", "about": {"@id": BASE + "/#business"}}]))

# ---------------- PRIVACY POLICY + TERMS ----------------
privacy = f"""
      <section class="page-hero"><div class="container">
        <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <span>Privacy policy</span></nav>
        <p class="eyebrow">Legal</p>
        <h1>Privacy policy.</h1>
        <p class="hero-lead">How ZM Results collects and uses your personal information when you use zmresults.co.za. Last updated 5 December 2026.</p>
      </div></section>
      <section class="section"><div class="container"><article class="post">
<h2>Who we are</h2>
<p>ZM Results is a digital marketing agency in Montclair, Durban, run by Zusakhe Mazibu. We are the responsible party for the personal information described here, as defined in the Protection of Personal Information Act (POPIA). You can contact us at <a href="mailto:{EMAIL}">{EMAIL}</a> or on <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
<h2>What we collect</h2>
<p>When you send us a form on this website, we collect what you type in: your name, business name, phone number, email address, the service you are interested in, your message and how you heard about us. We also record which page you sent it from, the country your connection came from, and a scrambled (hashed) version of your IP address, which we use only to stop spam.</p>
<p>When you browse the site, Google Analytics and Google Tag Manager use cookies to measure visits: which pages are viewed, how people arrived and whether a form was sent. This tells us how the site is used. It does not tell us who you are.</p>
<h2>Why we use it</h2>
<ul>
<li>To answer your enquiry and prepare the free growth audit you asked for</li>
<li>To follow up with you about our services, if you asked us to contact you</li>
<li>To see which pages and marketing work, so we can improve the site</li>
<li>To keep the site and our forms safe from spam and abuse</li>
</ul>
<h2>Where it is kept and who sees it</h2>
<p>Form details are stored in a database hosted by Cloudflare, and a copy is emailed to our inbox through FormSubmit. Analytics data is processed by Google. These services may store data outside South Africa. We do not sell your personal information, and we only share it with the service providers we need to run the site and reply to you.</p>
<h2>How long we keep it</h2>
<p>We keep enquiry details for as long as we need them to deal with your enquiry and any work that follows, and delete them when you ask us to, unless the law requires us to keep them.</p>
<h2>Your rights</h2>
<p>Under POPIA you can ask to see the personal information we hold about you, ask us to correct or delete it, and object to us using it for marketing. Email <a href="mailto:{EMAIL}">{EMAIL}</a> and we will respond. If you are unhappy with how we handled your information, you can complain to the <a href="https://inforegulator.org.za" target="_blank" rel="noopener">Information Regulator</a>.</p>
<h2>Cookies</h2>
<p>You can block or delete cookies in your browser settings. The site still works without them, but we will not be able to count your visit.</p>
<h2>Changes</h2>
<p>If we change this policy, we will update the date at the top of this page.</p>
      </article></div></section>"""
urls.append(page("privacy-policy.html", "Privacy Policy | ZM Results",
                 "How ZM Results collects, uses and protects your personal information when you use zmresults.co.za, in line with POPIA.",
                 privacy, schema=[breadcrumb_schema("Privacy policy", "privacy-policy.html")]))

terms = f"""
      <section class="page-hero"><div class="container">
        <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <span>Terms of use</span></nav>
        <p class="eyebrow">Legal</p>
        <h1>Terms of use.</h1>
        <p class="hero-lead">The terms for using zmresults.co.za. Last updated 5 December 2026.</p>
      </div></section>
      <section class="section"><div class="container"><article class="post">
<h2>About these terms</h2>
<p>This website is run by ZM Results, a digital marketing agency in Montclair, Durban. By using the site you agree to these terms. If you don't agree, please don't use the site.</p>
<h2>Information on this site</h2>
<p>The articles, guides and other content on this site are general information about marketing. They are not advice for your specific business, and you use them at your own risk. We work to keep the content accurate and up to date, but we don't promise that it always is.</p>
<h2>Our services and prices</h2>
<p>Services and prices shown on the site, including the 90-Day Google Growth Plan, describe what we offer. The exact work, price and timing for your business are set out in a written quote or agreement, which applies over anything on this site. Nobody can guarantee a specific position on Google, and we don't.</p>
<h2>Free growth audit</h2>
<p>The free growth audit is free and comes with no obligation to buy anything.</p>
<h2>Content and trademarks</h2>
<p>The text, design, graphics and logo on this site belong to ZM Results unless stated otherwise. Client names and logos belong to those businesses. Please don't copy or reuse the site's content without our written permission.</p>
<h2>Links to other sites</h2>
<p>The site links to other websites, such as Google, Facebook and Instagram. We are not responsible for their content or how they use your information.</p>
<h2>Liability</h2>
<p>To the extent the law allows, ZM Results is not liable for any loss that comes from using this website or relying on its content.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of the Republic of South Africa.</p>
<h2>Contact</h2>
<p>Questions about these terms: <a href="mailto:{EMAIL}">{EMAIL}</a> or <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>. See also our <a href="privacy-policy.html">privacy policy</a>.</p>
      </article></div></section>"""
urls.append(page("terms.html", "Terms of Use | ZM Results",
                 "The terms for using the ZM Results website, including how our services, prices and free growth audit work.",
                 terms, schema=[breadcrumb_schema("Terms of use", "terms.html")]))

# ---------------- THANK YOU ----------------
thanks = f"""
      <section class="thanks"><div class="container">
        <div class="badge">✓</div>
        <p class="eyebrow" style="justify-content:center">Message received</p>
        <h1>Thank you!</h1>
        <p>We have received your message and we will be in contact with you soon. Need an answer faster? Send us a quick WhatsApp.</p>
        <div class="hero-actions"><a class="button button-accent" href="{WA}" target="_blank" rel="noopener">WhatsApp {PHONE_DISPLAY} <span>→</span></a><a class="text-link" href="/">Back to home <span>→</span></a></div>
      </div></section>"""
page("thank-you.html", "Thank you | ZM Results", "Thanks for contacting ZM Results. We will be in contact with you soon.", thanks, noindex=True)
# thank-you page has no contact form, so its header CTA should go home
tp = SITE / "thank-you.html"
tp.write_text(tp.read_text().replace('href="#contact">Get your free audit', 'href="/#contact">Get your free audit'))

# ---------------- AREA PAGES ----------------
AREAS = [
    {
        "slug": "marketing-agency-umhlanga.html", "town": "Umhlanga", "nav": "Umhlanga",
        "title": "Marketing Agency Umhlanga | SEO & Google Ads | ZM Results",
        "desc": "Digital marketing for Umhlanga businesses. SEO, Google Business Profile, social media and Google Ads from ZM Results, just down the road in Durban.",
        "h1": "Marketing agency<br /><span>for Umhlanga.</span>",
        "lead": "Umhlanga is one of the most competitive places in KwaZulu-Natal to win customers online. We help Umhlanga businesses stand out on Google and social media.",
        "intro_lead": "In Umhlanga, your customers have plenty of choice, and they make it on their phones.",
        "intro": [
            "Between Umhlanga Ridge's office parks, the restaurants and shops around Gateway and the Village, and the holiday apartments along the beachfront, Umhlanga is packed with businesses chasing the same customers. Many of those customers are visitors, new residents or professionals working in the area who don't yet know who to trust, so they search Google, compare reviews and pick from the first few results.",
            "That's why visibility matters more here than almost anywhere else in Durban. We focus on getting your business into Google's map results for Umhlanga searches, making your website convert busy, mobile-first visitors, and keeping your social media looking as polished as your competitors'.",
            "We've worked with a roofing company in Umhlanga on their Google profile, social media and ads. Think about how people find a roofer. Water comes through the ceiling, they grab their phone and they search. The roofer with good reviews and a number they can tap gets the call. The others never even know there was a job.",
        ],
        "who": ["Professional services in Umhlanga Ridge: attorneys, accountants, financial advisors, consultants",
                "Restaurants, cafés, salons and wellness studios competing for foot traffic",
                "Roofers and other home services working in the suburbs and complexes",
                "Property, short-stay and hospitality businesses that rely on visitors finding them",
                "Medical and dental practices that need patients to choose them online"],
        "cards": [
            ("◉", "Win the Umhlanga map pack", "We optimise your Google Business Profile so you show up when people search for your service in Umhlanga, on Google Search and Google Maps."),
            ("★", "Stand out on reviews", "In a crowded area, reviews are often the tie-breaker. We help you build a steady flow of genuine Google reviews from happy customers."),
            ("↗", "Reach professionals and visitors", "Targeted Google Ads put you in front of people searching right now, including visitors who are new to the area."),
        ],
        "faq": [
            ("If I work with you, will I really get more customers?", "It's the question we hear most. Nobody honest can promise you a number, because Google decides the rankings and you still close the sale. Our part is getting you in front of people already searching for what you sell. We track the calls and enquiries, so you can see if it's working. If it isn't, you'll see that too."),
            ("Do you have an office in Umhlanga?", "We're based in Durban and work with Umhlanga businesses remotely and in person. Umhlanga is a short drive away, so we can meet you at your business when it helps."),
            ("Umhlanga is very competitive online. Can a small business still rank?", "Yes. Google's map results for local searches favour businesses that are relevant, close to the searcher and well reviewed. A complete, active Google Business Profile with genuine reviews can compete with much bigger brands for local searches."),
            ("Should an Umhlanga business focus on SEO or Google Ads?", "Often both. Ads bring enquiries quickly in a competitive area, while SEO builds visibility you don't pay for per click. We'll recommend the right mix for your budget in your free audit."),
        ],
    },
    {
        "slug": "marketing-agency-ballito.html", "town": "Ballito", "nav": "Ballito",
        "title": "Marketing Agency Ballito | SEO & Google Ads | ZM Results",
        "desc": "Digital marketing for Ballito and Dolphin Coast businesses: local SEO, Google Business Profile, social media management and Google Ads from ZM Results.",
        "h1": "Marketing agency<br /><span>for Ballito.</span>",
        "lead": "From holiday-season peaks to a fast-growing year-round community, Ballito businesses need to be found by both locals and visitors. We help you do both.",
        "intro_lead": "Ballito has two audiences: the people who live here, and the people who visit.",
        "intro": [
            "Ballito and the wider Dolphin Coast have grown quickly, with new residential estates, shopping centres and businesses opening every year, while still welcoming thousands of holidaymakers in peak season. That means your marketing has to work for a resident looking for a reliable local service and for a visitor who has just arrived and searches \"near me\".",
            "We help Ballito businesses show up in Google Maps for both groups, plan social media around the season so you're visible before the holiday rush, and run Google Ads that can be scaled up when visitor numbers peak and scaled back when they drop.",
            "We've looked after the Google profile, social media and ads for a law firm in Ballito. Nobody picks an attorney on a whim. People search, read the reviews, look at the website and only then pick up the phone. If your Google profile is half empty, they call the next firm.",
        ],
        "who": ["Restaurants, coffee shops and beach-side businesses that depend on visitors",
                "Holiday rentals, guesthouses and tourism and activity operators",
                "Home services serving the estates: builders, electricians, pool and garden services",
                "Attorneys and other professional practices",
                "Retailers, gyms, salons and practices serving the growing local community"],
        "cards": [
            ("◉", "Be found by visitors", "People on holiday search \"near me\" on their phones. We make sure your Google Business Profile, photos and hours are ready for them."),
            ("◎", "Seasonal social media", "We plan your content around school holidays and the festive season so you're top of mind before the rush starts."),
            ("↗", "Ads that flex with the season", "Google Ads budgets can rise in peak season and drop in quiet months, so you only spend when the customers are there."),
        ],
        "faq": [
            ("Can you really get my Ballito business more customers?", "We can get you in front of more of them. We won't promise you a number, and be careful of anyone who does. Start with the free audit. It shows how you appear on Google next to your competitors, so you can see what you're missing before you spend a rand."),
            ("Do you work with businesses outside Ballito on the North Coast?", "Yes. We work with businesses across the Dolphin Coast and north of Durban, including Salt Rock, Shaka's Rock and Zimbali, as well as greater Durban."),
            ("How do I get more visitors to find my Ballito business on Google?", "Start with a complete, verified Google Business Profile: the right category, accurate hours (including holiday hours), good photos and genuine reviews. Visitors rely heavily on Google Maps when they're somewhere new."),
            ("When should a Ballito business start marketing for the holiday season?", "Ideally several weeks before. SEO and reviews take time to build, and social media works best when people already recognise you by the time they arrive."),
        ],
    },
    {
        "slug": "marketing-agency-pinetown.html", "town": "Pinetown", "nav": "Pinetown",
        "title": "Marketing Agency Pinetown | SEO & Google Ads | ZM Results",
        "desc": "Digital marketing for Pinetown businesses, from trades and manufacturers to retailers. Local SEO, Google Ads and social media from ZM Results in Durban.",
        "h1": "Marketing agency<br /><span>for Pinetown.</span>",
        "lead": "Pinetown runs on practical businesses: trades, manufacturers, suppliers and family-run shops. We help them get more calls and quotes from Google.",
        "intro_lead": "When a Pinetown customer needs a supplier or a tradesperson, they search Google and call the first business that looks reliable.",
        "intro": [
            "Pinetown and the surrounding areas, including Westmead and New Germany, are home to a large mix of industrial, trade and service businesses, alongside a busy retail centre serving the Upper Highway and outer-west suburbs. For many of these businesses, a single new contract or regular customer from Google is worth far more than the cost of marketing.",
            "Our approach for Pinetown is straightforward: make sure you appear when people search for your service in the area, make it easy for them to call or WhatsApp you, and track which enquiries actually came from your marketing.",
            "We've done the Google profile, social media and ads for a roofing company in Pinetown. Roofing runs on quotes. A customer calls two or three companies and picks one, and you can't win a quote nobody asked you for. So the first job is getting your name onto that short list.",
        ],
        "who": ["Trades and home services: roofers, plumbers, electricians, builders, solar and security installers",
                "Manufacturers, engineering firms and industrial suppliers looking for B2B leads",
                "Auto services: panel beaters, mechanics, tyre and parts suppliers",
                "Retailers and family businesses serving Pinetown and the outer-west suburbs"],
        "cards": [
            ("☎", "More calls, not just clicks", "We set up your website and Google profile so the most important action, calling or WhatsApping you, is one tap away."),
            ("⌕", "Rank for what you actually do", "We target the specific searches your customers use, like your service plus \"Pinetown\", instead of vague keywords that never convert."),
            ("◎", "Track every lead", "Call and form tracking show you which marketing brings in real enquiries, so you know your money is working."),
        ],
        "faq": [
            ("Will I really get more work if I use you?", "If people in Pinetown search for what you do and you don't show up, that work is going to someone else. We fix that part. Answering the phone and sending a good quote is still up to you. You get a plain report every month, so you always know what the work is bringing in."),
            ("Can SEO work for industrial and B2B businesses in Pinetown?", "Yes. Buyers and procurement teams search Google for suppliers too. Clear service pages, a complete Google Business Profile and listings on relevant directories help them find you."),
            ("I'm a tradesperson without a proper website. Can you still help?", "Absolutely. A well-run Google Business Profile can bring in calls on its own, and we can advise on a simple website when you're ready."),
            ("Do you cover areas around Pinetown?", "Yes, including Westmead, New Germany, Kloof, Hillcrest, Queensburgh and the rest of greater Durban."),
        ],
    },
    {
        "slug": "marketing-agency-pietermaritzburg.html", "town": "Pietermaritzburg", "nav": "Pietermaritzburg",
        "title": "Marketing Agency Pietermaritzburg | SEO & Google Ads | ZM Results",
        "desc": "Digital marketing for Pietermaritzburg and Midlands businesses: local SEO, Google Business Profile, social media management and Google Ads from ZM Results.",
        "h1": "Marketing agency<br /><span>for Pietermaritzburg.</span>",
        "lead": "We help Pietermaritzburg and Midlands businesses get found on Google, build trust on social media and turn searches into customers.",
        "intro_lead": "Pietermaritzburg customers are loyal once they find a business they trust. The challenge is being found first.",
        "intro": [
            "As the capital of KwaZulu-Natal and a university city, Pietermaritzburg has a steady mix of government employees, students, families and professionals, plus businesses serving the wider Midlands. Many local businesses still rely mainly on word of mouth, which means a strong Google presence can quickly set you apart.",
            "We help Pietermaritzburg businesses show up for local searches, keep their Google Business Profile and social media active, and use Google Ads to reach people across the city and Midlands without paying for clicks from people too far away to become customers.",
            "We've helped a mechanic in Pietermaritzburg with their Google profile, social media and ads. When your car won't start, you don't compare ten websites. You search for a mechanic nearby, look at the stars and call. A good mechanic with no recent reviews loses that call to a worse one who has them.",
        ],
        "who": ["Practices and professional services: medical, dental, legal and accounting",
                "Mechanics and auto workshops",
                "Schools, tutors, training providers and businesses serving students",
                "Restaurants, retail and services in the city and surrounding suburbs",
                "Midlands tourism, hospitality and venue businesses"],
        "cards": [
            ("◉", "Own your local listing", "A complete, verified Google Business Profile makes you the obvious choice when someone in Pietermaritzburg searches for your service."),
            ("✎", "Content that builds trust", "Helpful posts and social content show local customers who you are before they ever call."),
            ("↗", "Targeted Google Ads", "Ads targeted to Pietermaritzburg and the Midlands so your budget is spent on people who can actually become customers."),
        ],
        "faq": [
            ("How do I know this will really bring me customers?", "You don't, until you see the numbers. So we show you. We check where you stand on Google before we start, then send you a plain report every month. There's no long-term contract, so you're never stuck with us."),
            ("Can a Durban-based agency help a Pietermaritzburg business?", "Yes. Most local SEO and digital marketing work is done online, and Pietermaritzburg is close enough for in-person meetings when they're useful."),
            ("Do you work with businesses in the Midlands as well?", "Yes, including Howick, Hilton and the Midlands Meander area. Google Ads and your Google Business Profile service area can be set up to cover exactly where your customers are."),
            ("My business relies on word of mouth. Do I still need Google?", "Even referred customers usually look you up before they call. A strong Google profile with good reviews turns those referrals into confident customers, and brings in new ones too."),
        ],
    },

    {
        "slug": "marketing-agency-chatsworth.html", "town": "Chatsworth", "nav": "Chatsworth",
        "title": "Marketing Agency Chatsworth | SEO & Google Ads | ZM Results",
        "desc": "Digital marketing for Chatsworth businesses: Google Business Profile, local SEO, social media and Google Ads from ZM Results, based nearby in Montclair.",
        "h1": "Marketing agency<br /><span>for Chatsworth.</span>",
        "lead": "Chatsworth is full of family businesses that people already trust. We help them get found by the customers who don't know them yet.",
        "intro_lead": "In Chatsworth, word of mouth built your business. Google decides who finds you next.",
        "intro": [
            "From the shops around Chatsworth Centre to the family businesses in Westcliff, Croftdene, Montford and Havenside, Chatsworth has a lot of businesses that have served the same customers for years. The problem is the new customer. A young family that just moved into the area, or someone driving in from Bayview, searches Google first and calls whoever shows up looking busy and well reviewed.",
            "We're based in Montclair, a short drive away, so we know the area. We get your Google Business Profile ranking for Chatsworth searches, turn your happy regulars into Google reviews, and keep your Facebook page alive, because a lot of Chatsworth still finds businesses there first.",
        ],
        "who": ["Family run shops, bakeries, caterers and takeaways",
                "Trades and home services: plumbers, electricians, builders and painters",
                "Salons, tailors, photographers and event and decor businesses",
                "Doctors, dentists, pharmacies and other practices"],
        "cards": [
            ("◉", "Show up in Chatsworth searches", "We set up and run your Google Business Profile so you appear when people search for your service in Chatsworth and the units around it."),
            ("★", "Turn regulars into reviews", "Your loyal customers already love you. We give you a simple way to ask them for Google reviews, so new customers can see it too."),
            ("◎", "Facebook that keeps working", "Regular posts and quick replies on your Facebook page, so it looks open and busy when someone checks you out."),
        ],
        "faq": [
            ("Are you close to Chatsworth?", "Yes. ZM Results is based in Montclair, Durban, a short drive from Chatsworth. We can meet you at your business when that helps."),
            ("My business is mostly word of mouth. Why do I need Google?", "Even people who were referred to you look you up before they call. If your profile has no photos or reviews, some of them go to the next business instead."),
            ("Is Facebook or Google more important for a Chatsworth business?", "Most businesses need both. Google brings people who are searching right now. Facebook keeps you in front of the people who already know you. We'll tell you where to start in your free audit."),
        ],
    },
    {
        "slug": "marketing-agency-hillcrest.html", "town": "Hillcrest", "nav": "Hillcrest",
        "title": "Marketing Agency Hillcrest | SEO & Google Ads | ZM Results",
        "desc": "Digital marketing for Hillcrest and Upper Highway businesses: local SEO, Google Business Profile, Google Ads and social media from ZM Results in Durban.",
        "h1": "Marketing agency<br /><span>for Hillcrest.</span>",
        "lead": "Hillcrest and the Upper Highway have customers who pay for quality and check you on Google first. We make sure you look like the obvious choice.",
        "intro_lead": "Upper Highway customers do their homework before they pick up the phone.",
        "intro": [
            "Hillcrest sits at the centre of the Upper Highway, with Kloof, Gillitts, Botha's Hill, Waterfall and Assagay around it. Between the shops and restaurants along Old Main Road and the homes in the estates, there is steady demand for good local services. These customers read reviews, look at photos and compare two or three businesses before they decide.",
            "So that is where we focus. We get your Google Business Profile complete and ranking for Hillcrest and Upper Highway searches, build a steady flow of reviews that mention the work you did, and make your website look as good as the work you do.",
        ],
        "who": ["Home services for the estates: builders, landscapers, pool, solar and security installers",
                "Restaurants, coffee shops, venues and wedding businesses",
                "Practices: medical, dental, physio, vets and therapists",
                "Schools, aftercare, tutors and kids' activities"],
        "cards": [
            ("◉", "Rank across the Upper Highway", "We set your service area and profile so you show up in Hillcrest, Kloof, Gillitts, Botha's Hill and Waterfall searches."),
            ("★", "Reviews that sell for you", "Reviews that name the job and the area win the comparison. We help you collect them steadily, not in one burst."),
            ("✎", "A website that matches your work", "A fast, mobile friendly site with real photos of your work, so you look as good online as you do on the job."),
        ],
        "faq": [
            ("Do you work with businesses in Kloof and Gillitts too?", "Yes. We work across the Upper Highway, including Kloof, Gillitts, Botha's Hill, Waterfall and Assagay, as well as Pinetown and greater Durban."),
            ("Upper Highway customers are fussy. What makes them choose a business online?", "Reviews, real photos and quick replies. A complete Google Business Profile with recent reviews that describe real jobs usually beats a bigger competitor with an empty profile."),
            ("Should I run Google Ads in Hillcrest?", "If you need enquiries quickly, yes, with a tight area and a set budget so you only pay for clicks from people close enough to become customers. We'll show you what it would cost in your free audit."),
        ],
    },
    {
        "slug": "marketing-agency-queensburgh.html", "town": "Queensburgh", "nav": "Queensburgh",
        "title": "Marketing Agency Queensburgh | SEO & Google Ads | ZM Results",
        "desc": "Digital marketing for Queensburgh businesses in Malvern, Northdene, Escombe and Moseley: local SEO, Google Business Profile and Google Ads from ZM Results.",
        "h1": "Marketing agency<br /><span>for Queensburgh.</span>",
        "lead": "Queensburgh sits between Durban and Pinetown, so your customers have choices both ways. We help them choose you.",
        "intro_lead": "When you're between two big areas, you compete with both of them.",
        "intro": [
            "Queensburgh, with Malvern, Northdene, Escombe and Moseley, is a family suburb right between Durban and Pinetown. That is good for business, because you are close to a lot of people. It also means someone searching for a plumber, a mechanic or a hair salon sees businesses from Pinetown, Bellair and Durban in the same results as you.",
            "We're based in Montclair, just down the road. We make your Google Business Profile the strongest one in the area for your service, so Queensburgh people find the business closest to them, and we make it one tap to call or WhatsApp you.",
        ],
        "who": ["Trades and home services: plumbers, electricians, roofers and handymen",
                "Mechanics, tyre fitters, panel beaters and auto spares",
                "Salons, barbers, beauty and nail studios",
                "Small shops, takeaways and home bakers"],
        "cards": [
            ("◉", "Be the closest choice", "Google favours businesses near the searcher. We make sure your profile, service area and categories tell Google exactly where you work."),
            ("☎", "One tap to call", "Call, WhatsApp and directions set up properly on your profile and website, so a search turns into a call."),
            ("↗", "Ads with a tight radius", "Google Ads aimed at Queensburgh and the suburbs around it, so your money is not spent on people across the city."),
        ],
        "faq": [
            ("Are you near Queensburgh?", "Yes. ZM Results is based in Montclair, Durban, a few minutes from Queensburgh. We can meet you in person when that helps."),
            ("How do I beat bigger businesses from Pinetown and Durban on Google?", "Google shows nearby businesses first for local searches. A complete profile, the right categories and steady reviews from Queensburgh customers give you a real chance against bigger names."),
            ("I work from home. Can I still show up on Google Maps?", "Yes. You can set up your Google Business Profile as a service area business and hide your home address, and still show up for searches in the areas you serve."),
        ],
    },
    {
        "slug": "marketing-agency-umlazi.html", "town": "Umlazi", "nav": "Umlazi",
        "title": "Marketing Agency Umlazi | Google, WhatsApp & Social Media | ZM Results",
        "desc": "Digital marketing for Umlazi businesses: Google Business Profile, Facebook, WhatsApp and Google Ads that bring real customers. From ZM Results in Durban.",
        "h1": "Marketing agency<br /><span>for Umlazi.</span>",
        "lead": "Umlazi is one of the biggest communities in KwaZulu-Natal, with thousands of small businesses. We help yours get found on the phone in everyone's pocket.",
        "intro_lead": "In Umlazi, business happens on WhatsApp and Facebook. Google decides who gets the new customers.",
        "intro": [
            "Umlazi has a huge number of small businesses: salons and barbers, car washes, caterers, tailors, builders, funeral services and shops, plus students at Mangosuthu University of Technology and the shoppers at Umlazi Mega City. Most owners already sell through WhatsApp and Facebook. Very few have set up a Google Business Profile, which means the ones who do stand out fast.",
            "That's the gap we help you close. ZM Results started in 2023 to give the local business a fighting chance against the big companies, and Umlazi is exactly that. We put your business on Google Maps, link it to your WhatsApp, and keep your Facebook page busy, at a size that makes sense for a small business.",
        ],
        "who": ["Salons, barbers, nail and beauty businesses",
                "Caterers, bakers, takeaways and event and decor businesses",
                "Builders, plumbers, electricians and car washes",
                "Tutors, driving schools and businesses serving students"],
        "cards": [
            ("◉", "Get on Google Maps", "We set up and verify your Google Business Profile so people searching in Umlazi can find you, see your work and call you."),
            ("◎", "WhatsApp and Facebook working together", "Your WhatsApp linked to Google and your page, so a search turns straight into a chat with you."),
            ("★", "Reviews from your customers", "A simple way to ask happy customers for Google reviews, so new people trust you before they visit."),
        ],
        "faq": [
            ("I only use WhatsApp and Facebook. Do I really need Google?", "Yes. When someone in Umlazi searches for a salon, caterer or plumber, Google shows a map with a few businesses. If you're not on it, those customers go to someone else."),
            ("Can a small Umlazi business afford digital marketing?", "Many of the first steps cost nothing but time, like a Google Business Profile and asking for reviews. We'll show you what to do first in a free audit, and you decide what to pay for."),
            ("Do you work with businesses in other townships too?", "Yes. We work across greater Durban, including KwaMashu, Ntuzuma, KwaDabeka, Clermont and Lamontville."),
        ],
    },
    {
        "slug": "marketing-agency-new-germany.html", "town": "New Germany", "nav": "New Germany",
        "title": "Marketing Agency New Germany | SEO & Google Ads | ZM Results",
        "desc": "Digital marketing for New Germany factories, suppliers and service businesses: SEO, Google Business Profile and Google Ads that bring B2B leads.",
        "h1": "Marketing agency<br /><span>for New Germany.</span>",
        "lead": "New Germany is full of factories, suppliers and workshops that sell to other businesses. We help buyers find you on Google.",
        "intro_lead": "Procurement teams search Google too. Most New Germany suppliers are invisible when they do.",
        "intro": [
            "New Germany, next to Pinetown and close to Clermont and KwaDabeka, is one of the busiest industrial areas in outer west Durban. Engineering works, manufacturers, printers, packaging suppliers and workshops are packed into it. Many of them get most of their work from old relationships, and their website has not changed in years.",
            "When a buyer needs a new supplier, they search for the product and the area, like \"steel fabrication New Germany\". We build service pages that match those searches, set up your Google Business Profile with the right categories, and track the calls and quote requests that come in.",
        ],
        "who": ["Engineering, fabrication and machining workshops",
                "Manufacturers, packaging and printing suppliers",
                "Industrial services: electrical, maintenance, cleaning and security",
                "Trade counters and wholesale suppliers"],
        "cards": [
            ("⌕", "Rank for what buyers search", "Pages built around your products and services plus the area, so procurement teams find you, not just your name."),
            ("◉", "A profile that looks established", "The right categories, real photos of your workshop and a full services list, so a first time buyer trusts you."),
            ("◎", "Track every quote request", "Call and form tracking, so you can see which enquiries came from Google and what they were worth."),
        ],
        "faq": [
            ("Does SEO work for B2B businesses in New Germany?", "Yes. Buyers search for products and services with the area name. A clear page for each service and a complete Google profile put you in those results."),
            ("Our website is old. Do we need a new one first?", "Not always. Sometimes new service pages and a few fixes are enough. We'll tell you honestly in your free audit."),
            ("Do you cover Pinetown and Westmead too?", "Yes. We work across Pinetown, Westmead, New Germany, Clermont and greater Durban."),
        ],
    },
    {
        "slug": "marketing-agency-bluff.html", "town": "Bluff", "nav": "Bluff",
        "title": "Marketing Agency Bluff Durban | SEO & Google Ads | ZM Results",
        "desc": "Digital marketing for Bluff businesses in Brighton Beach, Fynnlands and Wentworth: local SEO, Google Business Profile and Google Ads from ZM Results.",
        "h1": "Marketing agency<br /><span>for the Bluff.</span>",
        "lead": "The Bluff is a tight community next to Durban's port and the south Durban industrial area. We help Bluff businesses win the customers searching nearby.",
        "intro_lead": "Bluff people support local. They just need to find you first.",
        "intro": [
            "From Brighton Beach and Fynnlands to Wentworth and the roads down to the port, the Bluff has its own mix of businesses: trades, auto workshops, surf and fishing shops, takeaways and services for the people who work at the harbour and in Jacobs, Clairwood and Mobeni. Customers here like to use someone close by, but they still check Google first.",
            "We're based in Montclair, just inland from the Bluff, so we know the area. We make sure your Google Business Profile shows up for Bluff searches, collect reviews that mention the Bluff, and set up Google Ads that also reach the industrial area next door.",
        ],
        "who": ["Trades and home services: plumbers, electricians, builders and painters",
                "Auto workshops, panel beaters and boat and marine services",
                "Takeaways, coffee shops and surf, fishing and outdoor shops",
                "Businesses selling to the port and the south Durban industrial area"],
        "cards": [
            ("◉", "Show up for Bluff searches", "Your profile, service area and categories set so Google shows you to people searching on the Bluff and nearby."),
            ("★", "Local reviews", "Reviews that say \"Bluff\" and describe real jobs help new customers trust you and help Google place you."),
            ("↗", "Reach the industrial area too", "Google Ads that cover Jacobs, Clairwood and Mobeni as well, if you sell to businesses there."),
        ],
        "faq": [
            ("Are you based near the Bluff?", "Yes. ZM Results is based in Montclair, Durban, close to the Bluff. We can meet you at your business."),
            ("Can you help me get work from businesses in Jacobs and Mobeni?", "Yes. If you sell to businesses, we set up Google Ads and pages that reach buyers in the south Durban industrial area."),
            ("Do you cover Wentworth and Merebank?", "Yes. We work across the Bluff, Wentworth, Merebank, Montclair, Chatsworth and greater Durban."),
        ],
    },
]


def area_page(a):
    others = [x for x in AREAS if x is not a]
    who = "".join(f"<li>{w}</li>" for w in a["who"])
    cards = "".join(f'<article><span class="service-icon">{i}</span><h3>{h}</h3><p>{p}</p></article>' for i, h, p in a["cards"])
    intro = "".join(f"<p>{p}</p>" for p in a["intro"])
    other_links = " · ".join(f'<a href="{o["slug"]}">{o["town"]}</a>' for o in others)
    body = f"""
      <section class="page-hero"><div class="container">
        <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <span>Areas</span> / <span>{a["town"]}</span></nav>
        <p class="eyebrow">Digital marketing in {a["town"]}</p>
        <h1>{a["h1"]}</h1>
        <p class="hero-lead">{a["lead"]}</p>
        <div class="hero-actions"><a class="button button-accent" href="#contact">Get your free audit <span>→</span></a><a class="text-link" href="#how">How we help <span>→</span></a></div>
      </div></section>

      <section class="section"><div class="container split">
        <div class="prose"><p class="lead">{a["intro_lead"]}</p>{intro}</div>
        <div class="fit-box"><h3>Who we help in {a["town"]}</h3><ul class="check-list">{who}</ul></div>
      </div></section>

      <section class="section" id="how" style="padding-top:0"><div class="container">
        <div class="section-head"><div><p class="eyebrow">How we help</p><h2>Get found in<br /><em>{a["town"]}.</em></h2></div><p class="section-intro">The same proven services we offer across Durban, focused on the customers in your area.</p></div>
        <div class="feature-grid">{cards}</div>
      </div></section>

      <section class="section" style="background:var(--paper-dark)"><div class="container">
        <div class="section-head centered"><p class="eyebrow">Our services</p><h2>Everything you need<br /><em>to grow locally.</em></h2></div>
        <div class="service-grid">
          <article class="service-card featured"><span class="service-icon">⌕</span><h3>SEO &amp; Google Maps</h3><p>Rank higher in Google search and the map results for {a["town"]} searches.</p><a href="seo-durban.html">Explore SEO <span>→</span></a></article>
          <article class="service-card"><span class="service-icon">◎</span><h3>Social media</h3><p>Consistent, on-brand content that keeps local customers engaged.</p><a href="social-media-management-durban.html">Explore social media <span>→</span></a></article>
          <article class="service-card"><span class="service-icon">↗</span><h3>Google Ads</h3><p>Campaigns targeted to {a["town"]} so your budget reaches real local customers.</p><a href="google-ads-durban.html">Explore Google Ads <span>→</span></a></article>
        </div>
        <p class="note" style="text-align:center;margin-top:34px">Also serving: <a href="/">Durban</a> · {other_links}</p>
      </div></section>

      <section class="faq section"><div class="container"><div class="section-head centered"><p class="eyebrow">Questions</p><h2>{a["town"]} <em>FAQs</em></h2></div><div class="faq-list">{faq_html(a["faq"])}</div></div></section>

      {contact(eyebrow="Free growth audit", title=f"Let's grow your<br /><em>{a['town']} business.</em>", intro=f"Tell us about your business and we'll send you a free audit showing how you currently appear on Google in {a['town']} and where the biggest opportunities are.", preselect="Everything / not sure yet")}"""
    schema = [
        {"@type": "Service", "name": f"Digital marketing in {a['town']}", "serviceType": "Digital marketing agency",
         "provider": {"@id": BASE + "/#business"}, "areaServed": {"@type": "City", "name": a["town"]},
         "url": f"{BASE}/{a['slug']}", "description": a["desc"]},
        breadcrumb_schema(a["town"], a["slug"]), faq_schema(a["faq"])]
    urls.append(page(a["slug"], a["title"], a["desc"], body, schema=schema))


for a in AREAS:
    area_page(a)


# ---------------- BLOG ----------------
PUBLISHED = "2026-11-11"  # date of the first three posts; new posts set their own "date"
POSTS = [
    {
        "slug": "google-business-profile-guide.html",
        "updated": "2026-12-29",
        "faq": [
            ("Why doesn't my business show up on Google Maps?",
             "Check three things first. Is your profile verified? Is your main category the right one? How far away is the person searching? After that, it comes down to your reviews and how active your profile is."),
            ("Is a Google Business Profile really free?",
             "Yes. Google doesn't charge for it, and you can't pay Google for a better spot in the normal map results. If someone calls and wants money to keep your profile live, put the phone down."),
            ("Can I have a profile if I work from home?",
             "Yes, if you meet customers face to face. If you go to them, like most trades do, hide your home address and list the areas you serve."),
        ],
        "title": "How to Set Up and Optimise Your Google Business Profile",
        "seo_title": "Google Business Profile Guide for Durban Businesses | ZM Results",
        "desc": "A step-by-step guide to setting up and optimising your free Google Business Profile so more local customers find you on Google Search and Maps.",
        "excerpt": "Your free Google Business Profile is the single biggest factor in showing up for \"near me\" searches. Here's how to set it up properly.",
        "date": "2026-11-11",
        "read": "6 min read",
        "body": """
<p>When someone searches for a business like yours "near me" or "in Durban", Google usually shows a map with three businesses before any normal website results. Those businesses come from <strong>Google Business Profile</strong>, a free listing that every local business should have. If yours is missing, incomplete or unverified, you're giving those spots to your competitors.</p>
<h2>1. Claim and verify your profile</h2>
<p>Go to <strong>business.google.com</strong> and search for your business name. If a listing already exists, claim it. If not, create one. Google will ask you to verify that you own the business. Depending on your business, this can be by video, phone, email or postcard. <strong>Unverified profiles rarely rank well</strong>, so don't skip this step.</p>
<h2>2. Get the basics exactly right</h2>
<ul>
<li><strong>Business name:</strong> use your real-world name only. Adding keywords like "Best Plumber Durban" to your name breaks Google's guidelines and can get your profile suspended.</li>
<li><strong>Primary category:</strong> this matters more than almost anything else. Choose the most specific category that describes your main service, then add a few relevant secondary categories.</li>
<li><strong>Address or service area:</strong> if customers visit you, show your address. If you travel to customers (like most trades), hide your address and set the areas you serve instead.</li>
<li><strong>Phone, website and hours:</strong> make sure they match your website exactly, and remember to update holiday hours.</li>
</ul>
<h2>3. Fill in every section</h2>
<p>Write a clear description of what you do and where. Add your services or products with short descriptions. Answer the common questions customers ask. Profiles that are complete give Google more information to match you with the right searches.</p>
<h2>4. Add real photos, regularly</h2>
<p>Upload your logo, a cover photo, and real photos of your premises, team and work. Customers want to see who they're dealing with. Adding new photos over time also shows Google that your business is active.</p>
<h2>5. Build a steady flow of reviews</h2>
<p>Reviews influence both your ranking and whether people choose you. Ask every happy customer for a review and reply to every review, good or bad. We cover how to do this the right way in <a href="how-to-get-more-google-reviews.html">How to Get More Google Reviews</a>.</p>
<h2>6. Post updates</h2>
<p>Use the Updates feature to share news, offers, tips and recent work. A short post every week or two keeps your profile fresh and gives customers another reason to contact you.</p>
<h2>7. Keep your details consistent everywhere</h2>
<p>Your business name, address and phone number should be identical on your website, Facebook page and directories like Yellow Pages SA, Brabys and Cylex. Inconsistent details confuse Google and can hold your ranking back.</p>
<h2>The bottom line</h2>
<p>A well-run Google Business Profile is free and is often the fastest way for a local business to get more calls. It's also the heart of <a href="local-seo-durban.html">local SEO in Durban</a>. If you'd like us to check yours, <a href="#contact">request a free growth audit</a> and we'll show you exactly what to improve.</p>""",
    },
    {
        "slug": "how-to-get-more-google-reviews.html",
        "updated": "2026-12-29",
        "faq": [
            ("How many Google reviews do I need?",
             "There's no magic number. Search for what you do in your area and look at the first three businesses on the map. Those are the ones you have to beat. A few new reviews every month beats twenty in one week and then nothing."),
            ("Can I get a bad review removed?",
             "Only if it breaks Google's rules, like spam or a fake review. You can report it from your profile. If it's a real customer with a real complaint, it stays. Reply calmly and fix the problem."),
            ("Can I give a customer a discount for a review?",
             "No. Google doesn't allow it, and it can remove those reviews. Ask nicely, send the link and leave the rest to them."),
        ],
        "title": "How to Get More Google Reviews (Without Breaking the Rules)",
        "seo_title": "How to Get More Google Reviews for Your Business | ZM Results",
        "desc": "Practical, rule-friendly ways for South African small businesses to get more genuine Google reviews and use them to win more customers.",
        "excerpt": "Reviews help you rank in Google Maps and help customers choose you. Here's how to get more of them, the right way.",
        "date": "2026-11-11",
        "read": "5 min read",
        "body": """
<p>Google reviews do two jobs at once. They're one of the factors Google uses to decide which local businesses to show, and they're often the deciding factor when a customer compares you with a competitor. Yet most happy customers never leave a review simply because nobody asked them.</p>
<h2>1. Ask at the right moment</h2>
<p>The best time to ask is right after a customer tells you they're happy: when you finish a job, deliver an order or receive a thank-you message. A quick, personal "Would you mind leaving us a Google review? It really helps a small business like ours" works far better than a generic request weeks later.</p>
<h2>2. Make it one tap</h2>
<p>In your Google Business Profile, find the option to <strong>ask for reviews</strong> and copy your review link. Save it somewhere handy and send it on WhatsApp, in your email signature and on your invoices. You can also turn it into a QR code for your counter, vehicle or business card.</p>
<h2>3. Make it part of your routine</h2>
<p>Reviews work best as a steady flow rather than a sudden burst. Build the request into your normal process, for example a WhatsApp message template you send after every completed job.</p>
<h2>4. Reply to every review</h2>
<p>Thank people for positive reviews, ideally mentioning the service they used. For negative reviews, stay calm, acknowledge the issue and offer to resolve it offline. Future customers read your replies, and a professional response to a complaint can build more trust than a perfect score.</p>
<h2>5. What not to do</h2>
<ul>
<li><strong>Don't offer discounts or gifts in exchange for reviews.</strong> Google's policies prohibit incentivised reviews.</li>
<li><strong>Don't write reviews yourself</strong> or ask staff, friends or family to pose as customers.</li>
<li><strong>Don't only ask customers you think will be positive</strong> (sometimes called "review gating"). Google's guidelines prohibit selectively soliciting positive reviews.</li>
<li><strong>Don't buy reviews.</strong> Fake reviews can be removed and can put your profile at risk.</li>
</ul>
<h2>6. Show your reviews off</h2>
<p>Share your best reviews on social media and mention your rating on your website. Social proof works everywhere, not just on Google.</p>
<h2>Need help?</h2>
<p>Building a reliable review system is part of every <a href="local-seo-durban.html">local SEO project</a> we run. <a href="#contact">Get a free growth audit</a> and we'll show you how your reviews compare with your local competitors. You might also like our <a href="google-business-profile-guide.html">Google Business Profile guide</a>.</p>""",
    },
    {
        "slug": "seo-vs-google-ads.html",
        "updated": "2026-12-29",
        "faq": [
            ("Which is cheaper, SEO or Google Ads?",
             "With ads you pay for every click, for as long as you run them. With SEO you pay for the work, and the clicks are free. If you need calls this week, go with ads. If you're thinking about next year, go with SEO."),
            ("Will Google Ads push up my normal Google ranking?",
             "No. Google keeps the two apart, so paying for ads doesn't move you up in the unpaid results. Ads do show you which searches bring real enquiries, and that tells you what to work on with SEO."),
            ("How long does SEO take to work?",
             "Longer than ads. Our plan runs for 90 days, which gives us time to fix your Google profile and website and get things moving. A busy trade takes longer than a quiet one. Be careful of anyone who promises you page one by next week."),
        ],
        "title": "SEO vs Google Ads: Which Should Your Small Business Start With?",
        "seo_title": "SEO vs Google Ads for Small Businesses in South Africa | ZM Results",
        "desc": "SEO or Google Ads? A plain-language comparison of cost, speed and long-term value to help South African small businesses decide where to start.",
        "excerpt": "Both put your business on Google, but they work very differently. Here's how to decide where to spend first.",
        "date": "2026-11-11",
        "read": "5 min read",
        "body": """
<p>"Should I do SEO or Google Ads?" is one of the most common questions we hear from small business owners. Both can put you in front of people searching for what you sell, but they work in very different ways.</p>
<h2>How they differ</h2>
<ul>
<li><strong>Google Ads</strong> are paid listings marked "Sponsored". You pay each time someone clicks. They can start bringing traffic as soon as your campaign is approved, and they stop when you stop paying.</li>
<li><strong>SEO</strong> (search engine optimisation) is about earning the normal, unpaid results and the map listings. You don't pay per click, but it takes time and ongoing work to build.</li>
</ul>
<h2>Choose Google Ads first if…</h2>
<ul>
<li>You need enquiries quickly, for example you've just opened or have a quiet month ahead.</li>
<li>You want to test which services or areas bring in the best customers.</li>
<li>Your service has a high value per customer, so a click can easily pay for itself.</li>
<li>You have a budget for ad spend each month, separate from management fees.</li>
</ul>
<h2>Choose SEO first if…</h2>
<ul>
<li>You want a steady flow of enquiries that doesn't stop the moment you stop paying.</li>
<li>Your customers mostly search locally, for example "plumber near me" or "accountant in Durban". Here, your Google Business Profile and reviews can make a big difference.</li>
<li>You're building a business for the long term and want an asset you own.</li>
</ul>
<h2>Why the best answer is often both</h2>
<p>Many businesses use Google Ads to bring in enquiries now while SEO builds momentum in the background. Over time, as your unpaid rankings improve, you can rely less on ads, or keep them running for your most profitable services.</p>
<h2>Avoid the common mistakes</h2>
<ul>
<li><strong>Ads:</strong> targeting keywords that are too broad, forgetting negative keywords (like "jobs" or "free") and not tracking which clicks turn into calls.</li>
<li><strong>SEO:</strong> ignoring your Google Business Profile, expecting overnight results, and choosing keywords nobody actually searches for.</li>
</ul>
<h2>Not sure where to start?</h2>
<p>We'll look at your market, your competitors and your budget and give you an honest recommendation. <a href="#contact">Request a free growth audit</a>, or read more about our <a href="seo-durban.html">SEO</a> and <a href="google-ads-durban.html">Google Ads</a> services.</p>""",
    },
    {
        "slug": "how-much-does-seo-cost-south-africa.html",
        "updated": "2026-12-29",
        "faq": [
            ("How much does SEO cost at ZM Results?",
             "R15 000, once off. That's our 90-Day Google Growth Plan. It covers the SEO audit, your Google Business Profile, your website, your content plan and a monthly report. It isn't a monthly fee."),
            ("Is cheap SEO worth it?",
             "Ask what you get for the money. If the answer is hundreds of backlinks and a report you can't read, keep your money. Bad links can hurt you, and you'll pay someone else to clean them up."),
            ("Can I do my own SEO?",
             "Yes, some of it. Start with your <a href='google-business-profile-guide.html'>Google Business Profile</a> and ask every customer for a review. It costs you time instead of money. Call someone when you'd rather be on the job."),
        ],
        "title": "How Much Does SEO Cost in South Africa?",
        "seo_title": "How Much Does SEO Cost in South Africa? | ZM Results",
        "desc": "What affects the price of SEO in South Africa, the common pricing models, what you should get for your money, and the red flags to avoid.",
        "excerpt": "There's no single price for SEO, but there are clear things that drive the cost. Here's how to judge a quote before you sign.",
        "date": "2026-11-14",
        "read": "3 min read",
        "body": """
<p>Ask five agencies what SEO costs and you'll probably get five very different answers. That's confusing when you're trying to budget, but it isn't because everyone is making it up. The price depends on what your business needs, how competitive your market is and how much work is actually included. This guide explains what drives the cost, so you can compare quotes properly and spot the ones to avoid.</p>
<h2>Why there's no single price for SEO</h2>
<p>SEO (search engine optimisation) is the work that helps your business show up in Google's normal results and map listings when people search for what you sell. Unlike an advert, it isn't one product with a fixed price. A plumber in one suburb and an online shop selling nationwide need very different amounts of work to reach page one.</p>
<h2>What affects the cost</h2>
<ul>
<li><strong>Competition:</strong> ranking for "dentist Durban" takes more work than ranking for a niche service in a small town, because more businesses are fighting for the same spots.</li>
<li><strong>Where you want to rank:</strong> local SEO for one city is usually more affordable than trying to rank across all of South Africa.</li>
<li><strong>The state of your website:</strong> a slow, outdated or badly built site needs fixing before content and links can do their job.</li>
<li><strong>Your Google Business Profile:</strong> if it's missing, unverified or incomplete, setting it up properly is part of the work.</li>
<li><strong>Content needs:</strong> new service pages, area pages and blog posts take time to research and write well.</li>
<li><strong>How much is done for you:</strong> a report full of recommendations costs less than someone actually carrying them out.</li>
</ul>
<h2>The common ways SEO is priced</h2>
<ul>
<li><strong>Monthly retainer:</strong> you pay every month for ongoing work. Good for competitive markets where you need continuous effort.</li>
<li><strong>Once-off package or project:</strong> a fixed price for a defined scope, such as an audit plus a set period of work. Easier to budget for, and you know exactly what you're getting.</li>
<li><strong>Hourly or consulting:</strong> you pay for advice and do the work yourself or in-house.</li>
</ul>
<p>None of these is automatically better. What matters is that the scope is clear and you can see what was done.</p>
<h2>What you should get for your money</h2>
<p>Whatever the price, a proper SEO service should include:</p>
<ul>
<li>An audit of where you stand now, including your competitors</li>
<li>A clear plan with the keywords and pages that matter for your business</li>
<li>Google Business Profile optimisation, if you serve local customers</li>
<li>Fixes to your website's speed, structure, titles and content</li>
<li>Regular reporting in plain language, showing what was done and what's changing</li>
<li>Your business keeping ownership of its website, Google profile and Search Console</li>
</ul>
<h2>Red flags to watch out for</h2>
<ul>
<li><strong>Guaranteed number one rankings.</strong> Nobody controls Google, so nobody can honestly guarantee a position.</li>
<li><strong>Packages of hundreds or thousands of backlinks.</strong> Cheap bulk links can do more harm than good.</li>
<li><strong>No reporting, or reports you can't understand.</strong> You should always know what you're paying for.</li>
<li><strong>Long lock-in contracts</strong> with no way out if nothing improves.</li>
<li><strong>The agency owning your accounts.</strong> If you leave, you should keep your website and Google profile.</li>
</ul>
<h2>Questions to ask before you sign</h2>
<ul>
<li>What exactly will you do in the first month?</li>
<li>Which searches are you targeting, and why?</li>
<li>How will you report on progress, and how often?</li>
<li>Who owns the website, Google profile and analytics accounts?</li>
<li>What happens if I want to stop?</li>
</ul>
<h2>How we price SEO</h2>
<p>We keep it simple. Our <a href="seo-durban.html">90-Day Google Growth Plan</a> is a <strong>once-off R15 000</strong> package for local businesses. It covers a full SEO audit and strategy, local SEO and Google Business Profile optimisation, website optimisation, a content and keyword strategy, and monthly reporting and support. There's no long-term contract, and you own everything we set up.</p>
<p>If your business needs something different, we'll tell you honestly after a free audit. You might also find our guide on <a href="seo-vs-google-ads.html">SEO vs Google Ads</a> useful when deciding where to start.</p>
<p>Want to know what it would take for your business to reach page one? <a href="#contact">Request a free growth audit</a> and we'll show you where you stand.</p>""",
    },
    {
        "slug": "how-much-does-a-website-cost-south-africa.html",
        "updated": "2026-12-29",
        "faq": [
            ("How much does a website cost at ZM Results?",
             "It depends on how many pages you need and what the site has to do. You get a fixed quote in writing before any work starts, so the price doesn't change halfway."),
            ("Do I need a new website, or can you fix mine?",
             "Most websites can be fixed. A faster site, a proper phone layout and clearer words get you most of the way for less money. If yours really is past saving, we'll tell you."),
            ("Who owns the website when it's done?",
             "You do. Your domain name must be in your business's name too. If a designer won't agree to that, walk away."),
        ],
        "title": "How Much Does a Website Cost in South Africa?",
        "seo_title": "How Much Does a Website Cost in South Africa? | ZM Results",
        "desc": "What affects website prices in South Africa, the ongoing costs people forget, and how to get a site that actually brings in enquiries.",
        "excerpt": "Website quotes can vary hugely. Here's what you're really paying for, the costs people forget, and what every small-business site needs.",
        "date": "2026-11-14",
        "read": "3 min read",
        "body": """
<p>One designer quotes you a small amount, another quotes many times more, and a website builder advert says you can do it yourself for almost nothing. So what should a website actually cost? The honest answer is that it depends on what the site needs to do for your business. This guide explains what you're paying for, the ongoing costs that catch people out, and how to make sure your money buys a website that brings in customers, not just one that looks nice.</p>
<h2>Why website prices vary so much</h2>
<p>A website can be anything from a single page with your phone number to an online shop with hundreds of products and a booking system. Two quotes that look wildly different are often for very different things. Before comparing prices, compare exactly what's included.</p>
<h2>What affects the price</h2>
<ul>
<li><strong>Number of pages:</strong> a home page, services, about and contact page is very different from a site with separate pages for every service and area.</li>
<li><strong>Custom design or template:</strong> a design built around your brand takes more work than adjusting a ready-made template.</li>
<li><strong>Features:</strong> online booking, e-commerce, payment, client logins or a <a href="chatbot-ai-integration-durban.html">chatbot</a> all add work.</li>
<li><strong>Content:</strong> who writes the text and supplies the photos? Professional copywriting and photography add cost but make a big difference.</li>
<li><strong>SEO setup:</strong> a site built properly for Google, with good page titles, structure, speed and Search Console set up, saves you money later.</li>
<li><strong>Training and handover:</strong> whether you'll be able to make simple changes yourself.</li>
</ul>
<h2>The ongoing costs people forget</h2>
<p>The build is only part of the cost. Make sure you know who pays for these, and how much, every year:</p>
<ul>
<li><strong>Domain name</strong> (like yourbusiness.co.za), which needs renewing</li>
<li><strong>Hosting</strong>, where your website lives</li>
<li><strong>Business email</strong>, if it isn't included with your hosting</li>
<li><strong>Maintenance and updates</strong>, to keep the site secure and working</li>
<li><strong>Changes and new pages</strong> as your business grows</li>
</ul>
<p>Always make sure the domain name is registered in <strong>your business's name</strong>, not the designer's. Losing control of your domain is one of the most painful and expensive problems to fix.</p>
<h2>DIY website builders vs a professional</h2>
<p>DIY builders can be a sensible start if you have more time than budget and are comfortable with technology. The trade-off is your time, and the fact that many DIY sites look fine but don't bring in enquiries, because they miss the basics below. A professional site costs more upfront but should be built to generate business from day one.</p>
<h2>What every small-business website needs</h2>
<ul>
<li>Works properly on phones, because most of your visitors will be on one</li>
<li>Loads quickly</li>
<li>Explains clearly what you do, where you work and why to choose you</li>
<li>A separate page for each main service</li>
<li>Click-to-call and WhatsApp buttons, plus a simple enquiry form</li>
<li>Reviews or examples of your work</li>
<li>Google Search Console set up, and a link to your <a href="google-business-profile-guide.html">Google Business Profile</a></li>
</ul>
<h2>Questions to ask before you pay</h2>
<ul>
<li>Exactly which pages and features are included?</li>
<li>Who writes the content and supplies the images?</li>
<li>What are the yearly costs after launch?</li>
<li>Will the domain and website be owned by my business?</li>
<li>Is the site set up for Google from the start?</li>
<li>How do changes work after launch, and what do they cost?</li>
</ul>
<h2>How we price websites</h2>
<p>Every business needs something slightly different, so we give you a clear, <strong>fixed quote</strong> before any work starts, with everything included listed in writing. Our <a href="website-design-durban.html">websites</a> are mobile-first, fast and SEO-ready from launch, and we can also upgrade an existing site if a full rebuild isn't needed.</p>
<p>Thinking about a new website or wondering whether your current one is costing you customers? <a href="#contact">Get in touch for a free review</a> and we'll tell you what we'd fix first.</p>""",
    },
    {
        "slug": "how-much-to-spend-on-google-ads.html",
        "updated": "2026-12-29",
        "faq": [
            ("Why do my Google Ads get clicks but no calls?",
             "Look at what people typed before they clicked. If your ad shows for \"plumbing jobs\", you're paying for job seekers, so add \"jobs\" as a negative keyword today. Next, check that the ad goes to a page about that exact service, with a number people can tap."),
            ("Is your management fee part of my ad budget?",
             "No. Your ad budget goes straight to Google. Our management fee is separate, and you see both before you start."),
            ("Can I stop my ads whenever I want?",
             "Yes. You can pause them any day, and the clicks stop too. That's also the weak spot of ads. When you stop paying, the calls stop, so it's worth building your <a href='seo-durban.html'>SEO</a> at the same time."),
        ],
        "title": "How Much Should a Small Business Spend on Google Ads?",
        "seo_title": "How Much to Spend on Google Ads? | ZM Results",
        "desc": "How Google Ads pricing works, how to work out a sensible starting budget for your small business, and how to make sure every rand is tracked.",
        "excerpt": "You control your Google Ads budget, but how much is enough? Here's a simple way to work out a starting budget that makes sense for your business.",
        "date": "2026-11-14",
        "read": "3 min read",
        "body": """
<p>One of the best things about Google Ads is that you're in control of what you spend. One of the most confusing things is working out how much that should be. Spend too little and you won't get enough data or enquiries to judge it. Spend too much too soon and you can waste money before the campaign is set up properly. Here's how Google Ads pricing works and a simple way to work out a sensible starting budget.</p>
<h2>How you're charged</h2>
<ul>
<li><strong>You pay per click.</strong> In most search campaigns you're only charged when someone clicks your ad, not when it's shown.</li>
<li><strong>You set a daily budget.</strong> Google spreads your spending across the month, so you won't be surprised by a huge bill.</li>
<li><strong>Prices are set by an auction.</strong> The cost of a click depends on how many other businesses want to appear for the same search, and on how relevant and useful Google thinks your ad and website are.</li>
<li><strong>Ad spend and management are separate.</strong> Your ad spend goes directly to Google. If you use an agency, its management fee is a separate cost, so make sure any quote shows both clearly.</li>
</ul>
<h2>What affects the cost of a click</h2>
<ul>
<li><strong>Your industry:</strong> services where one customer is worth a lot, like legal or financial services, usually have more expensive clicks.</li>
<li><strong>Your area:</strong> competition varies between cities and suburbs.</li>
<li><strong>Your keywords:</strong> specific searches like "emergency plumber Pinetown" often cost less and convert better than broad ones like "plumber".</li>
<li><strong>Your ad and landing page:</strong> Google rewards relevant ads and pages that give people what they searched for, which can lower what you pay.</li>
</ul>
<h2>Work out your budget backwards</h2>
<p>Instead of picking a number out of the air, start with the result you want and work backwards. You need three figures:</p>
<ul>
<li><strong>How many enquiries you want each month.</strong></li>
<li><strong>Roughly how many visitors turn into an enquiry</strong> on your website. If you don't know yet, your first month of ads will tell you.</li>
<li><strong>The estimated cost per click</strong> for your keywords. Google's free Keyword Planner tool shows estimates for your area.</li>
</ul>
<p><strong>A simple example</strong> (made-up numbers, just to show the method): say clicks for your service are estimated at R20 each and about 1 in 10 visitors sends an enquiry. Each enquiry would then cost around R200. If you want 15 enquiries a month, you'd need a budget of about R3 000. Your real numbers will be different, but the method stays the same.</p>
<p>Then ask the most important question: <strong>what is a new customer worth to you?</strong> If one job is worth far more than the cost of the enquiries it takes to win it, Google Ads can be very profitable.</p>
<h2>Start small and focused</h2>
<ul>
<li>Start with <strong>one main service</strong> and <strong>one area</strong> rather than everything at once.</li>
<li>Use specific keywords that show someone is ready to buy.</li>
<li>Add <strong>negative keywords</strong> like "jobs", "free", "course" and "DIY" so you don't pay for the wrong clicks.</li>
<li>Show ads during the hours you can actually answer the phone.</li>
<li>Send people to a page about that exact service, not just your home page.</li>
</ul>
<h2>Track every enquiry</h2>
<p>Set up conversion tracking for calls, WhatsApp messages and form submissions before you spend seriously. Without it, you're guessing. With it, you can see exactly which keywords bring in customers, cut the ones that don't, and confidently put more money into the ones that do.</p>
<h2>When to increase your budget</h2>
<p>Once you know what an enquiry costs and that the enquiries are turning into paying customers, increasing your budget becomes a simple business decision. Scale up gradually and keep an eye on whether the cost per enquiry stays sensible.</p>
<h2>Need help?</h2>
<p>We set up and manage <a href="google-ads-durban.html">Google Ads for local businesses</a>, with tracking built in from day one so you know what every rand is doing. If you're still deciding between ads and SEO, read <a href="seo-vs-google-ads.html">SEO vs Google Ads: which should you start with?</a>, or <a href="#contact">request a free growth audit</a> and we'll recommend a starting budget for your business.</p>""",
    },
    {
        "slug": "show-up-in-near-me-searches.html",
        "title": "Why You Don't Show Up When People Search 'Near Me'",
        "seo_title": "Not Showing Up in 'Near Me' Searches? | ZM Results",
        "desc": "Someone nearby types 'plumber near me' and three businesses appear on the map. Here's why yours isn't one of them and what to fix first.",
        "excerpt": "Google shows three local businesses on the map for every 'near me' search, and this is what decides whether yours is one of them.",
        "date": "2026-12-07",
        "read": "5 min read",
        "body": """
<p>Picture someone in Pinetown at 9pm. A pipe has burst under the kitchen sink and there's water all over the floor. They grab their phone and type "plumber near me".</p>
<p>Google shows them a map with three businesses on it. They call the first one that looks decent. The second one if nobody answers.</p>
<p>If you're a plumber in Pinetown and you're not one of those three, that job went to someone else. You never even knew it existed.</p>
<p>That's the "near me" search. For a local service business, it's the most valuable search there is.</p>
<h2>What Google is doing when someone types "near me"</h2>
<p>Google doesn't look for the words "near me" on your website. It takes the location of the phone in that person's hand and picks the local businesses it trusts to do the job.</p>
<p>Google has said publicly what it weighs for local results: relevance, distance and prominence. Relevance means your business clearly does the thing they searched for. Distance is how far you are from the person holding the phone. Prominence is how well known and trusted you look online, from your reviews to your website to other sites that mention you.</p>
<p>You can't move your shop closer to every customer. The other two are yours to fix.</p>
<h2>Stop writing "near me" on your website</h2>
<p>You've probably seen pages like this. "Best electrician near me Durban" in a heading, then again in the footer, then again in tiny text at the bottom.</p>
<p>It does nothing for you. Google already knows where the searcher is standing, and real people reading it think you're a bit strange.</p>
<p>Put the real name of your suburb and the real name of your service on the page. That's what Google matches.</p>
<h2>Fix your Google Business Profile first</h2>
<p>Those three businesses on the map come from Google Business Profiles. No profile, no place on the map. Simple as that.</p>
<p>If you already have one, check these today:</p>
<ul>
<li>Your main category is the exact thing you do. A plumber picks "Plumber". A broad category like "Contractor" puts you up against everybody and makes you the obvious answer for nobody.</li>
<li>Your services are listed one by one, in the words your customers use. "Geyser replacement". "Blocked drain". "Leak detection".</li>
<li>Your hours are right, public holidays included. If you take after-hours calls, your hours must say so. A profile that shows "Closed" at 9pm won't get that burst pipe.</li>
<li>Your service area lists the suburbs you actually drive to. Pinetown, Westville, Hillcrest, Kloof. Be honest.</li>
<li>Your phone number works and somebody answers it.</li>
</ul>
<p>That last one sounds obvious. Call your own number from a friend's phone this week and see what happens.</p>
<p>We wrote a full walk-through in our <a href="google-business-profile-guide.html">Google Business Profile guide</a>. Do that before anything else in this post.</p>
<h2>Reviews do more work than you think</h2>
<p>Picture two plumbers the same distance from the person searching. One has forty reviews, the newest from last week. The other has four, the newest from 2022.</p>
<p>Who would you call?</p>
<p>Reviews feed prominence, and they do the selling once you're on the map. People read them. They look for words like "on time", "fair price" and "came out on a Sunday".</p>
<p>Ask every happy customer. Send the link on WhatsApp the same day the job is done, while they still remember your name. Here's <a href="how-to-get-more-google-reviews.html">how to get more Google reviews without breaking Google's rules</a>.</p>
<p>Then reply to every review. The good ones and the bad ones.</p>
<h2>Give your website something to agree with</h2>
<p>Google checks your profile against your website. If your profile says you clear blocked drains in Westville and your website is one page that says "Quality Plumbing Solutions", there's very little for Google to go on.</p>
<p>Get these right:</p>
<ul>
<li>Your business name, address and phone number on every page, written exactly the way they appear on your Google profile. Same spelling, same format.</li>
<li>A separate page for each main service. One for geyser installs, one for blocked drains, one for leak detection. One page trying to rank for everything ranks for nothing.</li>
<li>The areas you work in, named in plain words. "We work across Pinetown, Westville, Hillcrest and the Upper Highway."</li>
<li>A site that loads fast on a phone. The person searching "near me" is on a phone. Every time.</li>
</ul>
<p>This is the boring part of <a href="local-seo-durban.html">local SEO</a>. It's also the part people skip, which is exactly why it works for the ones who do it.</p>
<h2>Check where you stand</h2>
<p>Here's a test you can do this afternoon. Stand outside your shop, or drive to the middle of the suburb you want to win. Search your main service plus "near me". Then do the same search from a suburb two or three kilometres away.</p>
<p>Write down who shows up. If it's the same three names every time and yours isn't one of them, you now know who you're up against.</p>
<p>Go look at their profiles. Count their reviews. Check their categories and their photos. Compare them to yours, honestly.</p>
<p>Your position changes as the searcher moves. That's normal. What you want is to show up in the suburbs where you actually want the work.</p>
<p>[ZUSAKHE: add a real example here]</p>
<h2>How long it takes</h2>
<p>I'll be straight with you. Fixing your profile takes an afternoon. Building enough reviews and enough trust to stay on that map takes months of steady work.</p>
<p>That's where businesses give up. Which is good news for the plumber who doesn't.</p>
<p>The big companies have whole teams doing this every week. You don't need a team. You need to do the basics properly and keep doing them, and that's how the local guy gets a fighting chance.</p>
<p>Somebody in Pinetown is going to call a plumber tonight.</p>
<p>Make sure it's you.</p>
<p>If you want to know exactly why you're not showing up, <a href="#contact">ask us for a free growth audit</a>. We'll search the way your customers do and show you what's in the way.</p>""",
    },
]


def nice_date(iso):
    import datetime
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B %Y')}"


def post_page(p):
    updated = f' · Updated <time datetime="{p["updated"]}">{nice_date(p["updated"])}</time>' if p.get("updated") else ""
    body = f"""
      <section class="page-hero"><div class="container">
        <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="blog.html">Blog</a> / <span>{html.escape(p["title"])}</span></nav>
        <p class="eyebrow">Marketing tips</p>
        <h1 class="post-title">{html.escape(p["title"])}</h1>
        <p class="post-meta">By <a href="about.html">Zusakhe Mazibu</a>, founder of ZM Results · <time datetime="{p["date"]}">{nice_date(p["date"])}</time>{updated} · {p["read"]}</p>
      </div></section>
      <section class="section"><div class="container"><article class="post">{p["body"]}</article></div></section>
      {faq_section(p["faq"]) if p.get("faq") else ""}
      {cta_band("Free growth audit", "Want us to check your business?", "We'll show you how you currently appear on Google and the quickest ways to win more local customers.")}
      {contact()}"""
    schema = [
        {"@type": "BlogPosting", "headline": p["title"], "description": p["desc"], "datePublished": p["date"], "dateModified": p.get("updated", p["date"]),
         "author": {"@id": BASE + "/about.html#zusakhe", "@type": "Person", "name": "Zusakhe Mazibu", "jobTitle": "Founder", "worksFor": {"@id": BASE + "/#business"}, "url": BASE + "/about.html"}, "publisher": {"@id": BASE + "/#business"},
         "image": BASE + "/og-image.png", "mainEntityOfPage": f"{BASE}/{p['slug']}"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + "/blog.html"},
            {"@type": "ListItem", "position": 3, "name": p["title"], "item": f"{BASE}/{p['slug']}"}]}]
    if p.get("faq"):
        schema.append(faq_schema(p["faq"]))
    urls.append(page(p["slug"], p["seo_title"], p["desc"], body, active="blog", schema=schema))


for p in POSTS:
    post_page(p)

cards = "".join(f"""<article class="post-card"><p class="post-meta">{nice_date(p["date"])} · {p["read"]}</p><h2><a href="{p["slug"]}">{html.escape(p["title"])}</a></h2><p>{html.escape(p["excerpt"])}</p><a class="text-link" href="{p["slug"]}" aria-hidden="true" tabindex="-1">Read the guide <span>→</span></a></article>""" for p in sorted(POSTS, key=lambda x: x["date"], reverse=True))
blog = f"""
      <section class="page-hero"><div class="container">
        <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <span>Blog</span></nav>
        <p class="eyebrow">Marketing tips</p>
        <h1>Local marketing,<br /><span>made simple.</span></h1>
        <p class="hero-lead">Practical, jargon-free guides to help South African small businesses get found on Google and win more customers.</p>
      </div></section>
      <section class="section"><div class="container"><div class="post-grid">{cards}</div></div></section>
      {contact()}"""
urls.append(page("blog.html", "Marketing Tips Blog for Local Businesses | ZM Results",
                 "Practical guides on Google Business Profile, Google reviews, SEO and Google Ads for Durban and South African small businesses.",
                 blog, active="blog", schema=[breadcrumb_schema("Blog", "blog.html"),
                 {"@type": "Blog", "name": "ZM Results marketing tips", "url": BASE + "/blog.html", "publisher": {"@id": BASE + "/#business"}}]))

# ---------------- SITEMAP + FAVICON ----------------
# The day each page's own content last really changed. Update a page's date only when its wording, prices, clients
# or services change, not for menu, footer or design tweaks. Blog posts use their own "updated" or "date".
PAGE_DATES = {
    "index.html": "2026-12-27",
    "seo-durban.html": "2026-12-21",
    "local-seo-durban.html": "2026-12-21",
    "social-media-management-durban.html": "2026-12-03",
    "google-ads-durban.html": "2026-12-03",
    "website-design-durban.html": "2026-12-03",
    "chatbot-ai-integration-durban.html": "2026-12-03",
    "services.html": "2026-12-29",
    "about.html": "2026-12-27",
    "contact.html": "2026-11-11",
    "privacy-policy.html": "2026-12-05",
    "terms.html": "2026-12-05",
    "marketing-agency-umhlanga.html": "2026-12-29",
    "marketing-agency-ballito.html": "2026-12-29",
    "marketing-agency-pinetown.html": "2026-12-29",
    "marketing-agency-pietermaritzburg.html": "2026-12-29",
    "marketing-agency-chatsworth.html": "2026-12-11",
    "marketing-agency-hillcrest.html": "2026-12-11",
    "marketing-agency-queensburgh.html": "2026-12-11",
    "marketing-agency-umlazi.html": "2026-12-11",
    "marketing-agency-new-germany.html": "2026-12-11",
    "marketing-agency-bluff.html": "2026-12-11",
}
PAGE_DATES.update({p["slug"]: p.get("updated", p["date"]) for p in POSTS})
PAGE_DATES["blog.html"] = max(p["date"] for p in POSTS)  # the blog list changes when a post is added
page_dates = {clean_urls(f"{BASE}/{f}"): d for f, d in PAGE_DATES.items()}
missing = [u for u in urls if u not in page_dates]
if missing:
    raise SystemExit(f"Add a date to PAGE_DATES for: {missing}")
sm = "\n".join(f"  <url><loc>{u}</loc><lastmod>{page_dates[u]}</lastmod></url>" for u in urls)
(SITE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}\n</urlset>\n')
(SITE / "CNAME").write_text("zmresults.co.za\n")
print("built:", sorted(p.name for p in SITE.iterdir()))
