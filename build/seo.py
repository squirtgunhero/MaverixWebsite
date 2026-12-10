# SEO, AEO and GEO layer for the MAVERIX site, from the maverixadvisory.com Site Audit (Dec 2026).
# Executed inside build.py after pages2.py: e, LIVE, ARW and the page bodies are in scope.
import json

SITE = 'https://www.maverixadvisory.com'
ORG_ID = SITE + '/#org'
FOUNDER = {'@type': 'Person', '@id': SITE + '/about#jeff-kennedy', 'name': 'Jeff Kennedy', 'jobTitle': 'Founder & CEO'}
SAME_AS = ['https://www.linkedin.com/company/maverix-advisory-group/', 'https://www.instagram.com/maverix_advisory/', 'https://www.youtube.com/@MaverixAdvisoryGroup']
DEFINITION = 'MAVERIX is a growth advisory firm for real estate brokerages, proptech companies, and industry service providers, founded by Jeff Kennedy.'

ORG = {
    '@type': ['Organization', 'ProfessionalService'], '@id': ORG_ID,
    'name': 'MAVERIX', 'alternateName': ['MAVERIX Advisory', 'MAVERIX Advisory Group'],
    'url': SITE + '/', 'logo': SITE + '/assets/maverix-wordmark-color.svg', 'image': SITE + '/assets/og-image.png',
    'description': DEFINITION, 'slogan': 'More results. Less noise.', 'founder': FOUNDER, 'sameAs': SAME_AS,
    'knowsAbout': ['Real estate brokerage growth', 'Brokerage profitability', 'Agent recruiting and retention', 'PropTech go-to-market strategy',
                   'Enterprise sales to brokerages', 'Channel partnerships', 'Real estate technology adoption'],
    'audience': [{'@type': 'BusinessAudience', 'audienceType': t} for t in ['Real estate brokerages', 'PropTech companies', 'Real estate industry service providers']],
}
WEBSITE = {'@type': 'WebSite', '@id': SITE + '/#website', 'url': SITE + '/', 'name': 'MAVERIX', 'publisher': {'@id': ORG_ID}}

# file -> (canonical path, SEO title, meta description, breadcrumb name)
SEO = {
    'index.html': ('/', 'MAVERIX | Growth Advisory for Brokerages and PropTech',
        'MAVERIX helps real estate brokerages, proptech companies, and industry service providers grow through access, strategy, and execution.', None),
    'solutions.html': ('/solutions', 'Growth Strategy and Execution for Real Estate | MAVERIX',
        'Access to the right rooms, a strategy you can focus on, and execution that builds momentum. How MAVERIX works with brokerages and proptech teams.', 'Solutions'),
    'brokerage.html': ('/brokerage', 'Brokerage Growth and Profitability Consulting | MAVERIX',
        'Recruiting, retention, profitability, operations, and tech adoption working as one system. MAVERIX helps brokerage leaders scale with structure.', 'Brokerage'),
    'proptech.html': ('/proptech', 'PropTech Go-to-Market and Brokerage Sales | MAVERIX',
        'Get in front of the brokerages that buy. MAVERIX helps proptech companies with enterprise sales access, go-to-market strategy, and channel partnerships.', 'PropTech'),
    'about.html': ('/about', 'About MAVERIX | Real Estate Growth Advisors',
        'Meet the MAVERIX team and advisory board: operators who have scaled brokerages, built brokerage partnerships, and taken proptech to market.', 'About'),
    'how-we-see-it.html': ('/how-we-see-it', 'Brokerage and PropTech Insights | MAVERIX',
        'Deep dives and hot takes on brokerage growth, proptech, and AI from the MAVERIX team, plus press coverage and The Loop archive.', 'How We See It'),
    'blog.html': ('/blog', 'Blog: Brokerage and PropTech Deep Dives | MAVERIX',
        'Deep dives, hot takes, and essays on brokerage growth, proptech go-to-market, leadership, and AI in real estate from the MAVERIX team and friends.', 'Blog'),
    'article.html': ('/blog/there-is-no-box', 'There is No Box: Growth Inside the Box You Have | MAVERIX',
        'Jeff Kennedy on 2026 consolidation, the surprise Bed Bath & Beyond and Fathom deal, and why the best growth often sits inside the box you already have.', 'There is No Box'),
    'connect.html': ('/connect', 'Contact MAVERIX | Brokerage and PropTech Growth Advisory',
        'Tell us where your brokerage or proptech company is today and where you want to go. We\'ll follow up to see if MAVERIX is the right fit.', 'Connect'),
    'brand-kit.html': ('/maverix-brand-kit', 'MAVERIX Brand Kit: Logos and Colors',
        'Download the official MAVERIX logo suite and copy the brand colors: crimson, deep oxblood, warm off-white, white, and black.', 'Brand kit'),
}

# ---------------------------------------------------------------- FAQs (draft copy, needs Jeff and Kevin sign-off)
FAQ = {
    'brokerage.html': [
        ('What does a brokerage growth consultant do?',
         'A brokerage growth consultant helps leadership decide where to grow and then makes that growth work in practice. At MAVERIX, that means aligning recruiting, retention, profitability, operations, and technology adoption so each supports the others, then executing alongside your team instead of handing over a report.'),
        ('How do brokerages improve agent retention?',
         'Brokerages keep agents by giving them reasons to stay that competitors can’t easily copy: strong leadership, tools agents actually use, a clear value proposition, and a business model that rewards production. Retention usually improves when those pieces are fixed together, because recruiting without retention just refills a leaking bucket.'),
        ('How can a brokerage improve profitability without slowing growth?',
         'Start by finding where revenue leaks: splits and caps that no longer fit the model, technology spend nobody uses, and operations that don’t scale. Fixing those protects margin while recruiting continues. MAVERIX looks at revenue, operations, and growth together, so a profitability fix doesn’t create a new problem somewhere else.'),
        ('Why do brokerages struggle with technology adoption?',
         'Most brokerages buy technology before they have an adoption plan, and agents ignore tools that add steps or don’t fit how they work. Adoption improves when a brokerage picks fewer tools, ties each one to a clear outcome, trains managers first, and measures usage. We help select the tools and build that rollout.'),
        ('When should a brokerage bring in an outside advisor?',
         'Bring in an advisor when performance is uneven, when decisions across recruiting, operations, and technology aren’t aligned, or when you’re preparing for expansion or an acquisition. An outside operator sees patterns leadership is too close to notice. MAVERIX works best with leaders who are ready to act on what they learn.'),
    ],
    'proptech.html': [
        ('How do proptech companies sell to brokerages?',
         'Proptech companies win brokerage deals by reaching the people who actually decide, proving value to agents, and fitting into how the brokerage already operates. Cold outreach rarely works at the enterprise level. MAVERIX opens doors to brokerage leaders, sharpens the pitch around their priorities, and helps turn first conversations into signed deals.'),
        ('How long does a brokerage enterprise sale take?',
         'The timeline depends on the brokerage’s size and how it makes decisions. Independent brokerages can move in weeks. Large brokerages and franchise organizations often take several months, because technology, operations, and agent-facing leaders all weigh in. Reaching the real decision makers early is the biggest way to shorten the cycle.'),
        ('What makes a strong proptech go-to-market strategy?',
         'A strong go-to-market strategy names who you sell to first, what problem you solve for them, and how you will reach them. In real estate, that means choosing between agents, teams, brokerages, and franchisors, then building the message and channel for that buyer. Selling to everyone at once slows growth.'),
        ('Why do proptech products stall after early traction?',
         'Products usually stall when distribution can’t keep up with the product. Early wins often come from founder relationships. Scaling needs repeatable access to brokerages, a clear position in a crowded market, and partners that extend your reach. MAVERIX helps with all three: access, strategy, and execution.'),
        ('What do channel partnerships do for a proptech company?',
         'Channel partnerships let a proptech company reach many agents or brokerages through one relationship, such as a franchise organization, an association, or a complementary platform. They also make the product stickier, because it becomes part of a larger workflow. We help identify the right partners and structure the deals.'),
    ],
}
FAQ_READ = {
    'brokerage.html': ('Related reading', 'Bad AI is worse than no AI at all', LIVE + '/blog/blog-hot-take-bad-ai-is-worse-than-no-ai-at-all-jeff-kennedy'),
    'proptech.html': ('Related reading', 'Why most product demos miss the point', LIVE + '/blog/blog-deep-dive-why-most-product-demos-miss-the-point-and-how-you-can-do-better-next-time-jeff-kennedy'),
}
FAQ_STYLE = '''<style>
.faq{background:var(--black)}
.faq .qas{margin:0;border-bottom:1px solid rgba(239,237,235,.16)}
.faq .qa{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:16px clamp(32px,5vw,96px);padding:clamp(26px,2.8vw,40px) 0;border-top:1px solid rgba(239,237,235,.16)}
.faq h3{margin:0;font-weight:500;font-size:clamp(22px,2.2vw,32px);line-height:1.12;letter-spacing:-.02em}
.faq .qa p{margin:0;font-size:clamp(17px,1.35vw,19px);line-height:1.6;color:rgba(239,237,235,.78)}
.faq .read{margin:clamp(32px,4vw,56px) 0 0;display:flex;flex-wrap:wrap;gap:8px 20px;align-items:baseline;font-size:clamp(17px,1.4vw,20px)}
.faq .read span{font-size:13px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:#D96A71}
.faq .read a{color:var(--white);text-decoration-color:var(--crimson);text-underline-offset:5px}
@media (max-width:820px){.faq .qa{grid-template-columns:minmax(0,1fr)}}
</style>'''

def faq_html(fn):
    items = ''.join(f'<div class="qa rv"><h3>{e(q)}</h3><p>{e(a)}</p></div>' for q, a in FAQ[fn])
    lab, t, u = FAQ_READ[fn]
    return FAQ_STYLE + f'''<section class="band faq" aria-labelledby="faqH">
  <div class="inner">
    <div class="stackHead rv"><p class="label">Questions we hear</p><h2 class="h2" id="faqH">Straight answers.<span class="q">Before the first call.</span></h2></div>
    <div class="qas">{items}</div>
    <p class="read rv"><span>{lab}</span><a href="{u}">{t}</a></p>
  </div>
</section>'''

# ---------------------------------------------------------------- schema per page
def crumbs(fn):
    path, _, _, name = SEO[fn]
    items = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}]
    if fn in ('blog.html', 'article.html'):
        items.append({'@type': 'ListItem', 'position': 2, 'name': 'How We See It', 'item': SITE + '/how-we-see-it'})
    if fn == 'article.html':
        items.append({'@type': 'ListItem', 'position': len(items) + 1, 'name': 'Blog', 'item': SITE + '/blog'})
    if name:
        items.append({'@type': 'ListItem', 'position': len(items) + 1, 'name': name, 'item': SITE + path})
    return {'@type': 'BreadcrumbList', '@id': SITE + path + '#breadcrumb', 'itemListElement': items}

SERVICES = {
    'brokerage.html': ['Strategic growth and market expansion', 'Revenue optimization', 'Digital transformation', 'Operational efficiency', 'Education, coaching and leadership', 'Luxury program development'],
    'proptech.html': ['Enterprise sales and brokerage access', 'Go-to-market strategy', 'Channel partnerships', 'Brand and marketing strategy', 'Reputation management'],
}
def unhtml(s): return html.unescape(s)

def graph(fn):
    path, title, desc, _ = SEO[fn]
    url = SITE + path
    page = {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': title, 'description': desc, 'isPartOf': {'@id': SITE + '/#website'}, 'about': {'@id': ORG_ID}, 'inLanguage': 'en-US'}
    nodes = [ORG, WEBSITE, page]
    if fn != 'index.html':
        nodes.append(crumbs(fn)); page['breadcrumb'] = {'@id': url + '#breadcrumb'}
    if fn == 'about.html':
        page['@type'] = 'AboutPage'
        for n, r, b in TEAM:
            p = {'@type': 'Person', '@id': SITE + '/about#' + n.lower().replace(' ', '-'), 'name': n, 'jobTitle': unhtml(r), 'description': unhtml(b), 'worksFor': {'@id': ORG_ID}}
            nodes.append(p)
        page['mainEntity'] = {'@id': ORG_ID}
    if fn == 'connect.html':
        page['@type'] = 'ContactPage'
    if fn in SERVICES:
        aud = 'Real estate brokerages' if fn == 'brokerage.html' else 'PropTech companies'
        nodes.append({'@type': 'OfferCatalog', '@id': url + '#services', 'name': ('Brokerage' if fn == 'brokerage.html' else 'PropTech') + ' services from MAVERIX',
                      'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s, 'provider': {'@id': ORG_ID}, 'audience': {'@type': 'BusinessAudience', 'audienceType': aud}}} for s in SERVICES[fn]]})
        nodes.append({'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ[fn]]})
    if fn in ('blog.html', 'how-we-see-it.html'):
        page['@type'] = 'CollectionPage'
    if fn == 'blog.html':
        nodes.append({'@type': 'Blog', '@id': url + '#blog', 'name': 'MAVERIX Blog', 'url': url, 'publisher': {'@id': ORG_ID}})
    if fn == 'article.html':
        nodes.append({'@type': 'BlogPosting', '@id': url + '#article', 'headline': 'There is No Box', 'description': desc, 'url': url, 'mainEntityOfPage': {'@id': url + '#webpage'},
                      'datePublished': '2026-07-13', 'author': FOUNDER, 'publisher': {'@id': ORG_ID}, 'image': SITE + '/assets/og-image.png', 'articleSection': 'Deep dive', 'inLanguage': 'en-US'})
    return {'@context': 'https://schema.org', '@graph': nodes}

def head_tags(fn):
    path, title, desc, _ = SEO[fn]
    url = SITE + path
    og_type = 'article' if fn == 'article.html' else 'website'
    ld = json.dumps(graph(fn), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return f'''<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="MAVERIX">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="MAVERIX wordmark on deep oxblood">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#290E0C">
<script type="application/ld+json">{ld}</script>'''
