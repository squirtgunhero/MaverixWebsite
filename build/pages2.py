# Second batch of MAVERIX pages: About, How we see it, Blog, Article template, Connect, Brand kit.
# Executed inside build.py, so shell(), hero(), connect(), ARW, LIVE, LOGO and `pages` are in scope.

# ---------------------------------------------------------------- About
ABOUT_STYLE = '''<style>
.operate{background:var(--off);color:var(--ox)}
.operate .label{color:rgba(41,14,12,.7)}
.operate .big{margin:28px 0 0;font-weight:300;font-size:clamp(30px,4.4vw,64px);line-height:1.06;letter-spacing:-.035em;max-width:26ch}
.operate .big b{font-weight:500}
.operate .nav2{margin:clamp(40px,5vw,72px) 0 0;display:flex;align-items:center;gap:20px;font-weight:500;font-size:clamp(24px,2.8vw,40px);letter-spacing:-.025em}
.beliefs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 clamp(28px,3.4vw,56px);margin:0;padding:0;list-style:none}
.beliefs li{padding:clamp(28px,3vw,44px) 0;border-top:1px solid rgba(239,237,235,.16);display:grid;gap:14px;align-content:start}
.beliefs .n{font-size:14px;letter-spacing:.08em;color:#D96A71;font-variant-numeric:tabular-nums}
.beliefs h3{margin:0;font-weight:500;font-size:clamp(24px,2.4vw,34px);line-height:1.08;letter-spacing:-.025em}
.beliefs p{margin:0;color:rgba(239,237,235,.7);font-size:clamp(16px,1.2vw,18px)}
@media (max-width:980px){.beliefs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:620px){.beliefs{grid-template-columns:minmax(0,1fr)}}
.team{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(16px,2vw,24px)}
.person{position:relative;display:grid;align-content:space-between;gap:28px;min-height:clamp(300px,26vw,380px);padding:clamp(24px,2.4vw,36px);background:rgba(239,237,235,.04);border:1px solid rgba(239,237,235,.12);overflow:hidden;isolation:isolate}
.person::before{content:"";position:absolute;inset:0;background:var(--crimson);transform:translateY(101%);transition:transform .6s var(--ease);z-index:-1}
.person:hover::before,.person:focus-within::before{transform:none}
.person .mono{font-weight:300;font-size:clamp(56px,6vw,88px);line-height:.85;letter-spacing:-.06em;color:rgba(239,237,235,.18);transition:color .4s}
.person:hover .mono,.person:focus-within .mono{color:rgba(255,255,255,.35)}
.person h3{margin:0;font-weight:500;font-size:clamp(22px,2vw,28px);letter-spacing:-.02em}
.person .role{margin:4px 0 14px;font-size:13px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:#D96A71;transition:color .4s}
.person:hover .role,.person:focus-within .role{color:rgba(255,255,255,.85)}
.person p{margin:0;font-size:16px;line-height:1.55;color:rgba(239,237,235,.76)}
@media (max-width:980px){.team{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:620px){.team{grid-template-columns:minmax(0,1fr)}.person{min-height:0}}
.board{list-style:none;margin:0;padding:0;border-bottom:1px solid rgba(239,237,235,.16)}
.board li{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 16px;align-items:baseline;padding:clamp(16px,1.8vw,26px) 0;border-top:1px solid rgba(239,237,235,.16);font-weight:300;font-size:clamp(28px,4vw,58px);line-height:1.05;letter-spacing:-.03em}
.board li span{font-size:13px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:rgba(239,237,235,.5);white-space:nowrap}
.record{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 clamp(20px,2.4vw,40px)}
.record div{padding-top:24px;border-top:1px solid rgba(239,237,235,.2);display:grid;gap:12px;align-content:start}
.record b{font-weight:300;font-size:clamp(36px,5.6vw,84px);line-height:.95;letter-spacing:-.045em;white-space:nowrap;max-width:100%}
@media (max-width:420px){.record b{font-size:clamp(32px,10vw,44px)}}
.record span{font-size:15px;color:rgba(239,237,235,.7)}
@media (max-width:980px){.record{grid-template-columns:repeat(2,minmax(0,1fr));gap:36px 24px}}
</style>'''

TEAM = [
    ('Jeff Kennedy', 'Founder &amp; CEO', 'About 30 years where brokerage meets technology. He founded MAVERIX to close the gap between what consultants promise and what they deliver. Formerly VP of Sales and Partnerships at a national membership organization, connecting 135,000 agents with technology companies, and a strategic advisor to Second Century Ventures.'),
    ('Kevin Van Eck', 'Managing Director', 'Leads the brokerage division. Formerly President of Affiliate Strategy at Christie&rsquo;s International Real Estate and @properties, with a path from agent and coach to managing broker and executive. A HousingWire Vanguard and Swanepoel Power 200 honoree.'),
    ('Kyle Hunter', 'Strategic Advisor', 'Three decades in residential real estate technology. Co-founded and scaled a brokerage software company through acquisition, then held senior roles at Lone Wolf Real Estate Technologies. Dual degrees in Real Estate and Finance from Florida State.'),
    ('Anna Visioli', 'Strategic Advisor', '20+ years across real estate, technology, and operations. Early digital marketing at Coldwell Banker, a U.S. patent for visual real estate search, and SVP of Strategy &amp; Implementation at Anywhere Franchise Brands. Rutgers MBA, based in New Jersey.'),
    ('Jeff Corbett', 'Strategic Advisor', '27 years across real estate, mortgage, and technology. Led AcreTrader&rsquo;s brokerage to a 10-state footprint and, as CRO of Better Real Estate, helped grow its revenue. Also BoomTown and Moderne Ventures. Focus: revenue operations, systems integration, market expansion.'),
    ('Drew Kennedy', 'Strategic Advisor', 'A career on the PropTech side, helping companies scale from early traction to enterprise. Previously business development at Cloze and Adwerx. Works on go-to-market strategy and industry alignment.'),
]
BELIEFS = [
    ('Execution over advisory', 'We don&rsquo;t just advise on strategy and growth. We drive it, and we execute.'),
    ('Results driven', 'Growth is measured in ROI, not vanity metrics: revenue, distribution partnerships, brokerage adoption, market footprint.'),
    ('Insider perspective', 'We work across PropTech, brokerages, and services, so we see the opportunities others miss.'),
    ('Pressure tested', 'Decades of multi-market scaling, complex partnerships, and hard revenue targets inform every call. We help you prioritize, then execute.'),
    ('Selective partnerships for bold leaders', 'We work with leaders who are ready to act decisively.'),
    ('The MAVERIX effect', 'Accelerated growth, plus the rooms that come with it: speaking opportunities, curated events, and private dinners.'),
]
def initials(n): return ''.join(w[0] for w in n.split()[:2])
team_html = ''.join(f'<article class="person rv d{i % 3}" id="{n.lower().replace(' ', '-')}" tabindex="0"><span class="mono" aria-hidden="true">{initials(n)}</span><div><h3>{n}</h3><p class="role">{r}</p><p>{b}</p></div></article>' for i, (n, r, b) in enumerate(TEAM))
beliefs_html = ''.join(f'<li class="rv d{i % 3}"><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(BELIEFS))

about_body = ABOUT_STYLE + hero('About', 'MAVERIX helps leaders navigate certain growth', 'in an uncertain world.',
    'Experience creates wisdom. Wisdom informs strategy.', 'MAVERIX is a growth advisory firm for real estate brokerages, proptech companies, and industry service providers, founded by Jeff Kennedy. We believe your strategy should be led by operators with real-world experience executing growth.', 'Meet the team', href='#team') + f'''
<section class="band operate">
  <div class="inner">
    <p class="label rv">How we operate</p>
    <p class="big rv d1">Results drive more value than white papers or really pretty strategy decks. <b>That&rsquo;s why we&rsquo;re hyper-focused on execution.</b></p>
    <p class="nav2 rv d2">We are industry navigators.</p>
  </div>
</section>
<section class="band" style="background:var(--ox)">
  <div class="inner">
    <div class="stackHead rv"><p class="label">What we believe</p><h2 class="h2">Six convictions.<span class="q">One way of working.</span></h2></div>
    <ul class="beliefs">{beliefs_html}</ul>
  </div>
</section>
<section class="band" id="team" style="background:var(--black)">
  <div class="inner">
    <div class="stackHead rv"><p class="label">Meet the team</p><h2 class="h2">Operators,<span class="q">not legacy consultants.</span></h2></div>
    <div class="team">{team_html}</div>
  </div>
</section>
<section class="band" style="background:var(--ox)">
  <div class="inner">
    <div class="stackHead rv"><p class="label">Track record</p><h2 class="h2">Built by people<span class="q">who have done it.</span></h2></div>
    <div class="record" role="list">
      <div class="rv" role="listitem"><b><span aria-hidden="true">~30</span><span class="sr">About 30</span></b><span>years at the intersection of brokerage and technology (Jeff Kennedy)</span></div>
      <div class="rv d1" role="listitem"><b><span aria-hidden="true">135K</span><span class="sr">135,000</span></b><span>agents connected with technology companies in a former role (Jeff Kennedy)</span></div>
      <div class="rv d2" role="listitem"><b>10</b><span>states in AcreTrader&rsquo;s brokerage footprint (Jeff Corbett)</span></div>
      <div class="rv d3" role="listitem"><b><span aria-hidden="true">$2.7M+</span><span class="sr">More than $2.7 million</span></b><span>annualized revenue in 14 months at Better Real Estate (Jeff Corbett)</span></div>
    </div>
  </div>
</section>
<section class="band" style="background:var(--black)">
  <div class="inner">
    <div class="stackHead rv"><p class="label">Advisory board</p><h2 class="h2">The people<span class="q">we answer to.</span></h2></div>
    <ul class="board">{''.join(f'<li class="rv">{n}<span>Advisory board</span></li>' for n in ['York Baur', 'Jim Black', 'Matthew Ferrara', 'Pam O&rsquo;Connor', 'Tyler Thompson'])}</ul>
  </div>
</section>
''' + connect('Ready to grow?', 'Let&rsquo;s talk to see if we can help.', '')

# ---------------------------------------------------------------- How we see it, Blog, Article
POSTS = [
    ('Deep Dive: The MAVERIX Anti-Word of the Year', 'Jeff Kennedy', 'Dec 7, 2026', '/blog/blog-deep-dive-ten-schools-and-the-education-of-a-lifetime-jlm7j'),
    ('Deep Dive: Ten Schools and the Education of a Lifetime', 'Jeff Kennedy', 'Nov 9, 2026', '/blog/blog-deep-dive-ten-schools-and-the-education-of-a-lifetime'),
    ('Deep Dive: The Only Thing You Can Control', 'Jeff Kennedy', 'Oct 13, 2026', '/blog/blog-deep-dive-the-most-expensive-suit-i-ever-bought-228ft'),
    ('Deep Dive: The Most Expensive Suit I Ever Bought', 'Jeff Kennedy', 'Sep 8, 2026', '/blog/blog-deep-dive-the-most-expensive-suit-i-ever-bought'),
    ('Deep Dive: Meet the NAR REACH Class of 2026. (They&rsquo;re Going Places.)', 'Jeff Kennedy', 'Aug 10, 2026', '/blog/blog-deep-dive-meet-the-nar-reach-class-of-2026'),
    ('Deep Dive: There is No Box', 'Jeff Kennedy', 'Jul 13, 2026', 'article.html'),
    ('Deep Dive: The Myth of the Answer', 'Jeff Kennedy', 'Jun 8, 2026', '/blog/blog-deep-dive-the-myth-of-the-answer'),
    ('Deep Dive: Sell The Light', 'Jeff Kennedy', 'May 11, 2026', '/blog/blog-deep-dive-sell-the-light-jeff-kennedy'),
    ('Deep Dive: Brokerages Needs Perspective, Not Noise', 'Kevin Van Eck', 'Mar 16, 2026', '/blog/blog-deep-dive-brokerages-needs-perspective-not-noise-kevin-van-eck'),
    ('Deep Dive: Why Most Product Demos Miss the Point (and How You Can Do Better Next Time)', 'Jeff Kennedy', 'Feb 9, 2026', '/blog/blog-deep-dive-why-most-product-demos-miss-the-point-and-how-you-can-do-better-next-time-jeff-kennedy'),
    ('Hot Take: Bad AI is worse than no AI at all', 'Jeff Kennedy', 'Jan 6, 2026', '/blog/blog-hot-take-bad-ai-is-worse-than-no-ai-at-all-jeff-kennedy'),
    ('The Half-Sheet Lie', 'Marc Davison, Co-Founder, 1000Watt', 'Dec 2, 2025', '/blog/blog-the-half-sheet-lie-marc-davison'),
    ('What I Learned in My First Year of Being An Entrepreneur', 'Jeff Kennedy', 'Dec 2, 2025', '/blog/blog-what-i-learned-in-my-first-year-of-being-an-entrepreneur-jeff-kennedy'),
    ('The Illusion of Control', 'Jeff Kennedy', 'Nov 5, 2025', '/blog/blog-post-the-illusion-of-control-jeff-kennedy'),
    ('It&rsquo;s Time to Change the Channel', 'Pam O&rsquo;Connor', 'Nov 5, 2025', '/blog/blog-post-its-time-to-change-the-channel-pam-oconnor'),
]
def kind(t): return 'Deep Dive' if t.startswith('Deep Dive:') else 'Hot Take' if t.startswith('Hot Take:') else 'Essay'
def short(t): return t.split(': ', 1)[1] if ': ' in t and kind(t) != 'Essay' else t
def href(u): return u if u.endswith('.html') else LIVE + u
def row(t, a, d, u):
    return f'<li class="rv" data-kind="{kind(t)}"><a href="{href(u)}"><span class="k">{kind(t)}</span><span class="t">{short(t)}</span><span class="m">{a}<br>{d}</span></a></li>'

LIST_STYLE = '''<style>
.posts{list-style:none;margin:0;padding:0;border-bottom:1px solid rgba(239,237,235,.16)}
.posts a{position:relative;display:grid;grid-template-columns:140px minmax(0,1fr) 220px;gap:clamp(16px,3vw,48px);align-items:baseline;padding:clamp(22px,2.4vw,34px) 0;border-top:1px solid rgba(239,237,235,.16);text-decoration:none;isolation:isolate;transition:padding .5s var(--ease)}
.posts a::before{content:"";position:absolute;inset:-1px calc(-1 * clamp(12px,1.6vw,24px)) 0;background:var(--crimson);transform:scaleX(0);transform-origin:left;transition:transform .55s var(--ease);z-index:-1}
.posts a:hover::before,.posts a:focus-visible::before{transform:scaleX(1)}
.posts .k{font-size:13px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:#D96A71;transition:color .3s}
.posts a:hover .k,.posts a:focus-visible .k{color:rgba(255,255,255,.85)}
.posts .t{font-weight:300;font-size:clamp(24px,3vw,44px);line-height:1.08;letter-spacing:-.03em}
.posts .m{font-size:14px;line-height:1.5;color:rgba(239,237,235,.6);text-align:right}
.posts a:hover .m,.posts a:focus-visible .m{color:rgba(255,255,255,.85)}
@media (max-width:820px){.posts a{grid-template-columns:minmax(0,1fr);gap:8px}.posts .m{text-align:left}}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 clamp(28px,3vw,44px)}
.chips button{min-height:44px;padding:0 20px;border-radius:999px;border:1px solid rgba(239,237,235,.3);background:transparent;color:rgba(255,255,255,.8);font:500 15px/1 "Inter Tight",sans-serif;cursor:pointer;transition:background .3s,color .3s,border-color .3s}
.chips button[aria-pressed=true]{background:var(--off);color:var(--ox);border-color:var(--off)}
.loop{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,160px),1fr));border-top:1px solid rgba(239,237,235,.14);border-left:1px solid rgba(239,237,235,.14)}
.loop a{border-right:1px solid rgba(239,237,235,.14);border-bottom:1px solid rgba(239,237,235,.14)}
@media (min-width:1100px){.loop{grid-template-columns:repeat(7,minmax(0,1fr))}}
@media (max-width:620px){.loop{grid-template-columns:repeat(2,minmax(0,1fr))}}
.loop a{display:grid;gap:6px;align-content:space-between;min-height:150px;padding:22px;background:var(--ox);text-decoration:none;transition:background .4s}
.loop a:hover,.loop a:focus-visible{background:var(--crimson)}
.loop .mo{font-weight:300;font-size:clamp(28px,2.6vw,38px);letter-spacing:-.03em;line-height:1}
.loop .yr{font-size:13px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:rgba(239,237,235,.6)}
.press{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 clamp(28px,4vw,64px)}
.press a{display:grid;grid-template-columns:110px minmax(0,1fr) auto;gap:20px;align-items:baseline;padding:22px 0;border-top:1px solid rgba(239,237,235,.16);text-decoration:none}
.press .src{font-size:13px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:#D96A71}
.press .h{font-size:clamp(18px,1.55vw,22px);line-height:1.35}
.press .dt{font-size:14px;color:rgba(239,237,235,.55);white-space:nowrap}
.press a:hover .h{text-decoration:underline;text-decoration-color:var(--crimson);text-underline-offset:5px}
@media (max-width:900px){.press{grid-template-columns:minmax(0,1fr)}.press a{grid-template-columns:90px minmax(0,1fr)}.press .dt{grid-column:2}}
</style>'''

LOOP = [('Nov', '2026', 'nov-2026-what-gen-z-marketing-look-like-big-news-f8ahc'), ('Oct', '2026', 'oct-2026-mergers-moves-momentum-whos-move-rise-1wyxc'), ('Sep', '2026', 'avoiding-top-producer-panic-planning-your-career-w7xxc'),
        ('Aug', '2026', 'august-2026-big-brokerage-bets-proptech-startups-zwvwc'), ('Jul', '2026', 'july-2026-boundaries-building-outside-box-leveraging-4t0bc'), ('Jun', '2026', 'june-2026-everybody-wants-rule-world-whos-trying-9h15c'),
        ('May', '2026', 'may-2026-why-ai-vehicle-headline-new-real-estate-0ycvc'), ('Apr', '2026', 'april-2026-its-brand-new-day-maverix-advisory-group-h6noc'), ('Mar', '2026', 'march-2026-things-heating-up-maverix-advisory-group-aotmc'),
        ('Feb', '2026', 'february-2026-new-year-different-vibes-plus-horoscopes-hezpc'), ('Jan', '2026', 'january-2026-1000watts-advice-seller-marketing-dba8c'), ('Dec', '2025', 'december-2025-lessons-from-first-time-entrepreneur-oyqbc'),
        ('Nov', '2025', 'november-2025-illusion-control-selecting-right-po1qc'), ('Oct', '2025', 'introducing-loop-from-maverix-maverix-advisory-group-mqhuc')]
PRESS = [('HousingWire', 'Kyle Hunter joins MAVERIX', '', 'https://www.housingwire.com/articles/maverix-kyle-hunter/'),
         ('RISMedia', 'Jeff Corbett named executive advisor for growth strategy', 'Mar 2, 2026', 'https://ace.rismedia.com/2026/03/02/'),
         ('RISMedia', 'Matthew Ferrara joins the advisory board', 'Sep 10, 2025', 'https://www.rismedia.com/2025/09/10/'),
         ('Inman', 'Pam O&rsquo;Connor named to the board', 'May 28, 2025', 'https://www.inman.com/2025/05/28/'),
         ('Inman', 'York Baur named founding board member', 'Apr 14, 2025', 'https://www.inman.com/2025/04/14/'),
         ('HousingWire', 'York Baur appointed founding board member', '', 'https://www.housingwire.com/articles/maverix-advisory-group-appoints-york-baur-as-founding-board-member/'),
         ('RISMedia', 'York Baur joins new advisory board', 'Apr 14, 2025', 'https://www.rismedia.com/2025/04/14/'),
         ('HousingWire', 'Kevin Van Eck joins MAVERIX', '', 'https://www.housingwire.com/articles/maverix-advisory-group-kevin-van-eck/'),
         ('Inman', 'Kevin Van Eck becomes principal at MAVERIX', 'Feb 24, 2025', 'https://www.inman.com/2025/02/24/')]

loop_html = ''.join(f'<a href="https://www.linkedin.com/pulse/{s}/"><span class="yr">The Loop</span><span class="mo">{m} {y}</span></a>' for m, y, s in LOOP)
press_html = ''.join(f'<li class="rv"><a href="{u}"><span class="src">{s}</span><span class="h">{h}</span><span class="dt">{d}</span></a></li>' for s, h, d, u in PRESS)

how_body = LIST_STYLE + hero('Insights', 'How we see it.', 'What&rsquo;s actually happening in the market.', 'What we&rsquo;re paying attention to, and what most people are getting wrong.', 'No fluff. No recycled ideas. Just what we&rsquo;ve seen work.', 'Read the blog', href='blog.html') + f'''
<section class="band" style="background:var(--black)">
  <div class="inner">
    <div class="stackHead rv" style="display:flex;justify-content:space-between;align-items:flex-end;gap:28px;flex-wrap:wrap"><div style="display:grid;gap:28px"><p class="label">Blog articles</p><h2 class="h2">If you know,<span class="q">you know.</span></h2></div><a class="arrow" href="blog.html">View all {ARW}</a></div>
    <ul class="posts">{''.join(row(*p) for p in POSTS[:5])}</ul>
  </div>
</section>
<section class="band" style="background:var(--ox)">
  <div class="inner">
    <div class="stackHead rv"><p class="label">From the archives</p><h2 class="h2">The Loop.<span class="q">Monthly, on LinkedIn.</span></h2></div>
    <div class="loop rv">{loop_html}</div>
  </div>
</section>
<section class="band" style="background:var(--black)">
  <div class="inner">
    <div class="stackHead rv"><p class="label">Out in the wild</p><h2 class="h2">In the press.</h2></div>
    <ul class="press">{press_html}</ul>
  </div>
</section>
''' + connect('Ready to grow?', 'Let&rsquo;s talk to see if we can help.', '')

blog_body = LIST_STYLE + hero('Blog', 'If you know,', 'you know.', 'Deep dives and hot takes from the MAVERIX team and friends.', '', 'Subscribe on LinkedIn', href='https://www.linkedin.com/company/maverix-advisory-group/posts/') + f'''
<section class="band" style="background:var(--black)">
  <div class="inner">
    <p class="sr" id="postsMsg" role="status" aria-live="polite"></p>
    <div class="chips" role="group" aria-label="Filter posts"><button type="button" aria-pressed="true" data-f="all">All</button><button type="button" aria-pressed="false" data-f="Deep Dive">Deep dives</button><button type="button" aria-pressed="false" data-f="Hot Take">Hot takes</button><button type="button" aria-pressed="false" data-f="Essay">Essays</button></div>
    <ul class="posts" id="posts">{''.join(row(*p) for p in POSTS)}</ul>
  </div>
</section>
<script>{{const bs=[...document.querySelectorAll('.chips button')],ps=[...document.querySelectorAll('#posts li')];bs.forEach(b=>b.addEventListener('click',()=>{{bs.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));const f=b.dataset.f;ps.forEach(p=>{{p.hidden=!(f==='all'||p.dataset.kind===f)}});const n=ps.filter(p=>!p.hidden).length,m=document.getElementById('postsMsg');if(m)m.textContent='Showing '+n+(n===1?' post':' posts');}}));}}</script>
''' + connect('Ready to grow?', 'Let&rsquo;s talk to see if we can help.', '')

ART_STYLE = '''<style>
.artHead{position:relative;padding:clamp(150px,18vw,220px) var(--pad) clamp(56px,7vw,96px);background:radial-gradient(80% 90% at 70% 0%,#3a1512 0%,var(--ox) 45%,var(--black) 100%);overflow:clip}
.artHead h1{margin:24px 0 0;font-weight:500;font-size:clamp(48px,8.3vw,120px);line-height:.94;letter-spacing:-.05em;max-width:14ch}
.artHead h1 .q{display:block}
.byline{display:flex;flex-wrap:wrap;gap:8px 28px;margin-top:clamp(28px,3vw,44px);font-size:15px;color:rgba(239,237,235,.7)}
.byline b{color:var(--white);font-weight:500}
.prog{position:fixed;left:0;top:0;height:2px;background:var(--crimson);z-index:30;width:0}
.article{background:var(--black);padding:clamp(56px,7vw,104px) var(--pad)}
.article .col{max-width:680px;margin:0 auto;font-size:clamp(18px,1.45vw,21px);line-height:1.7;color:rgba(239,237,235,.86)}
.article .col p{margin:0 0 1.2em}
.article .col h2{margin:2.2em 0 .7em;font-weight:500;font-size:clamp(28px,2.8vw,40px);line-height:1.1;letter-spacing:-.025em;color:var(--white)}
.article .col .lede{font-size:clamp(22px,2vw,28px);line-height:1.45;color:var(--white);font-weight:300}
.article .col a{color:var(--white);text-decoration-color:var(--crimson);text-underline-offset:4px}
.pull{margin:1.6em calc(-1 * clamp(0px,8vw,140px));padding:clamp(24px,3vw,40px) 0;border-top:1px solid var(--crimson);border-bottom:1px solid rgba(239,237,235,.16);font-weight:300;font-size:clamp(30px,3.6vw,52px);line-height:1.1;letter-spacing:-.03em;color:var(--white)}
@media (max-width:820px){.pull{margin-left:0;margin-right:0}}
.tmpl{margin:2em 0;padding:18px 22px;border:1px dashed rgba(239,237,235,.3);font-size:14px;line-height:1.5;color:rgba(239,237,235,.6)}
.author{display:flex;gap:20px;align-items:center;margin-top:3em;padding-top:28px;border-top:1px solid rgba(239,237,235,.16)}
.author .mono{width:64px;height:64px;border-radius:50%;display:grid;place-items:center;background:var(--crimson);font-weight:500;font-size:20px;color:var(--white);flex:none}
.author p{margin:0;font-size:15px;line-height:1.5}
.tldr{display:grid;gap:10px;margin:0 0 2.2em;padding:clamp(20px,2.4vw,30px) clamp(20px,2.4vw,30px);border-left:2px solid var(--crimson);background:rgba(239,237,235,.04)}
.tldr span{font-size:13px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:#D96A71}
.tldr p{margin:0!important;font-size:clamp(17px,1.35vw,19px);line-height:1.6;color:rgba(239,237,235,.86)}
.article .col .next{margin-top:2em;font-size:clamp(17px,1.35vw,19px);color:rgba(239,237,235,.75)}
.adj{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid rgba(239,237,235,.16)}
.adj a{display:grid;gap:10px;padding:clamp(28px,4vw,56px) var(--pad);text-decoration:none;transition:background .4s}
.adj a:hover{background:var(--ox)}
.adj a + a{text-align:right;border-left:1px solid rgba(239,237,235,.16)}
.adj span{font-size:13px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:#D96A71}
.adj b{font-weight:300;font-size:clamp(22px,2.4vw,34px);line-height:1.1;letter-spacing:-.025em}
@media (max-width:820px){.adj{grid-template-columns:1fr}.adj a + a{text-align:left;border-left:0;border-top:1px solid rgba(239,237,235,.16)}}
</style>'''
article_body = ART_STYLE + f'''<div class="prog" id="prog" aria-hidden="true"></div>
<header class="artHead" data-io>
  <div class="inner">
    <p class="label rv"><a href="blog.html" style="text-decoration:none">Blog</a>&nbsp;&middot;&nbsp;Deep dive</p>
    <h1><span class="mask"><span>There is</span></span><span class="mask"><span class="q">no box.</span></span></h1>
    <div class="byline rv d2"><span>By <a href="about.html#team" style="text-decoration:none"><b>Jeff Kennedy</b></a></span><span><time datetime="2026-07-13">Jul 13, 2026</time></span><span>Deep dive</span></div>
  </div>
</header>
<article class="article">
  <div class="col">
    <aside class="tldr" aria-label="Summary"><span>In brief</span><p>Real estate spent 2026 consolidating, and one deal stood out: Bed Bath &amp; Beyond agreeing to acquire Fathom Holdings. Jeff Kennedy reads it as a lesson in growth. The most valuable opportunities often sit inside the box you already have, in the partners and assets around you, if you look at them differently.</p></aside>
    <p class="lede">&ldquo;2026 has already been a year of consolidation.&rdquo; Large brokerages merging, franchise organizations joining forces, PropTech companies pursuing scale through deals and partnerships. &ldquo;Some of those deals were expected. Others caught the industry by surprise.&rdquo;</p>
    <p>&ldquo;Few, however, were as unexpected as the announcement that Fathom Holdings was being acquired by Bed Bath &amp; Beyond.&rdquo;</p>
    <blockquote class="pull">This is different.</blockquote>
    <h2>Unlocking potential across the entire homeownership cycle</h2>
    <p class="tmpl">Article template: the body text here is abbreviated. On the live site, the full post flows into this column with the same type, spacing and pull-quote treatment. The In brief summary is draft copy for Jeff to confirm.</p>
    <blockquote class="pull">They start with possibilities.</blockquote>
    <h2>The case against &ldquo;thinking outside the box&rdquo;</h2>
    <p>&ldquo;What&rsquo;s your version of Bed Bath &amp; Beyond and Fathom?&rdquo;</p>
    <blockquote class="pull">Sometimes the most valuable opportunities aren&rsquo;t outside the box.</blockquote>
    <div class="author"><span class="mono" aria-hidden="true">JK</span><p><a href="about.html#team" style="text-decoration:none"><b>Jeff Kennedy</b></a><br>Founder &amp; CEO, MAVERIX</p></div>
    <p class="next">Working through a growth decision like this? See how we help <a href="brokerage.html">brokerages</a> and <a href="proptech.html">proptech companies</a>, or <a href="connect.html">start the conversation</a>.</p>
  </div>
</article>
<nav class="adj" aria-label="More posts">
  <a href="{LIVE}/blog/blog-deep-dive-meet-the-nar-reach-class-of-2026"><span>Previous</span><b>Meet the NAR REACH Class of 2026</b></a>
  <a href="{LIVE}/blog/blog-deep-dive-the-myth-of-the-answer"><span>Next</span><b>The Myth of the Answer</b></a>
</nav>
<script>{{const p=document.getElementById('prog'),a=document.querySelector('.article');const f=()=>{{const r=a.getBoundingClientRect(),t=Math.min(1,Math.max(0,-r.top/(r.height-innerHeight)));p.style.width=(t*100)+'%'}};addEventListener('scroll',f,{{passive:true}});f();}}</script>
''' + connect('Ready to grow?', 'Let&rsquo;s talk to see if we can help.', '')

# ---------------------------------------------------------------- Connect
CONNECT_STYLE = '''<style>
.cform{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px clamp(24px,3vw,48px)}
.cform .full{grid-column:1/-1}
.field{display:grid;gap:10px}
.field label,.field legend{font-size:14px;font-weight:500;letter-spacing:.1em;text-transform:uppercase;color:rgba(239,237,235,.9);padding:0}
.field input,.field textarea{width:100%;font:400 18px/1.4 "Inter Tight",sans-serif;color:var(--white);background:transparent;border:0;border-bottom:1px solid rgba(239,237,235,.3);padding:12px 0;border-radius:0;transition:border-color .3s}
.field textarea{min-height:120px;resize:vertical}
.field input:focus,.field textarea:focus{outline:none;border-bottom-color:var(--crimson)}
.field input::placeholder,.field textarea::placeholder{color:rgba(239,237,235,.35)}
fieldset.field{border:0;margin:0;padding:0}
.opts{display:flex;flex-wrap:wrap;gap:10px}
.opts label{position:relative;cursor:pointer;letter-spacing:0;text-transform:none;font-size:16px;font-weight:500;color:var(--white)}
.opts input{position:absolute;opacity:0;width:1px;height:1px}
.opts span{display:inline-flex;align-items:center;min-height:44px;padding:0 20px;border-radius:999px;border:1px solid rgba(239,237,235,.3);transition:background .3s,color .3s,border-color .3s}
.opts input:checked + span{background:var(--off);color:var(--ox);border-color:var(--off)}
.opts input:focus-visible + span{outline:2px solid var(--off);outline-offset:3px}
.err{min-height:1.2em;font-size:14px;color:#E58A90}
.formNote{font-size:14px;color:rgba(239,237,235,.5);margin:0}
.done{display:none;padding:clamp(28px,3vw,44px);border:1px solid rgba(239,237,235,.2);background:rgba(168,51,59,.12)}
.done h3{margin:0 0 10px;font-weight:500;font-size:clamp(26px,2.6vw,36px);letter-spacing:-.02em}
.done p{margin:0;color:rgba(239,237,235,.75)}
.sent .cform{display:none}.sent .done{display:block}
@media (max-width:820px){.cform{grid-template-columns:minmax(0,1fr)}}
.side3{display:grid;gap:28px;align-content:start}
.side3 a.s{display:flex;justify-content:space-between;align-items:center;padding:18px 0;border-top:1px solid rgba(239,237,235,.16);text-decoration:none;font-size:20px}
.side3 a.s:hover{color:#E58A90}
.side3 a.s svg{width:20px;height:20px;flex:none}
.cgrid{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:clamp(48px,7vw,120px)}
@media (max-width:980px){.cgrid{grid-template-columns:minmax(0,1fr)}}
</style>'''
connect_body = CONNECT_STYLE + hero('Connect', 'Ready to grow?', 'Let&rsquo;s start the conversation.', 'Tell us where you are and where you want to go. We&rsquo;ll tell you honestly whether we can help.', '', '', short=True) + f'''
<section class="band" id="form" style="background:var(--black)">
  <div class="inner cgrid">
    <div id="formWrap">
      <div class="stackHead rv" style="margin-bottom:48px"><p class="label">Start here</p><h2 class="h2">A few questions.<span class="q">Then a real conversation.</span></h2></div>
      <form class="cform" id="cf" novalidate>
        <div class="field"><label for="fn">Name</label><input id="fn" name="name" autocomplete="name" required placeholder="Your name"><span class="err" id="e-name"></span></div>
        <div class="field"><label for="fe">Email</label><input id="fe" name="email" type="email" autocomplete="email" required placeholder="you@company.com"><span class="err" id="e-email"></span></div>
        <div class="field"><label for="fc">Company</label><input id="fc" name="company" autocomplete="organization" placeholder="Company"></div>
        <div class="field"><label for="fr">Role</label><input id="fr" name="role" autocomplete="organization-title" placeholder="Your role"></div>
        <fieldset class="field full"><legend>You are a</legend><div class="opts">
          <label><input type="radio" name="type" value="PropTech company"><span>PropTech company</span></label>
          <label><input type="radio" name="type" value="Brokerage"><span>Brokerage</span></label>
          <label><input type="radio" name="type" value="Industry service provider"><span>Industry service provider</span></label>
          <label><input type="radio" name="type" value="Something else"><span>Something else</span></label></div></fieldset>
        <fieldset class="field full"><legend>What do you need most</legend><div class="opts">
          <label><input type="checkbox" name="need" value="Access"><span>Access</span></label>
          <label><input type="checkbox" name="need" value="Strategy"><span>Strategy</span></label>
          <label><input type="checkbox" name="need" value="Execution"><span>Execution</span></label></div></fieldset>
        <div class="field full"><label for="fm">Where are you now, and where do you want to go?</label><textarea id="fm" name="message" required placeholder="A few sentences is plenty."></textarea><span class="err" id="e-message"></span></div>
        <div class="full" style="display:flex;flex-wrap:wrap;gap:16px 28px;align-items:center"><button class="btn" type="submit" style="border:0;cursor:pointer">Send {ARW}</button><p class="formNote">We&rsquo;ll only use this to reply to you. <a href="https://www.maverixadvisory.com/privacy-policy" style="color:inherit">Privacy Policy</a>.<br>Preview form: it isn&rsquo;t connected to an inbox yet.</p></div>
      </form>
      <div class="done" role="status" aria-live="polite"><h3>Thanks, this is where it would send.</h3><p>This preview isn&rsquo;t connected to an inbox yet, so nothing was sent. Once it&rsquo;s wired to MAVERIX&rsquo;s form handler, submissions will go straight to the team.</p></div>
    </div>
    <aside class="side3 rv d2">
      <p class="label">Follow along</p>
      <div><a class="s" href="https://www.linkedin.com/company/maverix-advisory-group/posts/">LinkedIn {ARW}</a><a class="s" href="https://www.instagram.com/maverix_advisory/">Instagram {ARW}</a><a class="s" href="https://www.youtube.com/@MaverixAdvisoryGroup">YouTube {ARW}</a></div>
      <p class="body">Access. Strategy. Execution.<br>More results. Less noise.</p>
    </aside>
  </div>
</section>
<script>{{const f=document.getElementById('cf'),w=document.getElementById('formWrap');
f.addEventListener('submit',e=>{{e.preventDefault();let ok=true;const chk=(id,cond,msg)=>{{document.getElementById('e-'+id).textContent=cond?'':msg;if(!cond)ok=false;}};
chk('name',f.name.value.trim().length>1,'Please add your name.');chk('email',/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(f.email.value.trim()),'Please add a valid email.');chk('message',f.message.value.trim().length>5,'A sentence or two helps us prepare.');
if(ok){{w.classList.add('sent');w.querySelector('.done').focus?.();}}}});}}</script>
'''

# ---------------------------------------------------------------- Brand kit
SW = [('Crimson', '#A8333B', (168, 51, 59)), ('Deep oxblood', '#290E0C', (41, 14, 12)), ('Warm off-white', '#EFEDEB', (239, 237, 235)), ('White', '#FFFFFF', (255, 255, 255)), ('Black', '#000000', (0, 0, 0))]
KIT_STYLE = '''<style>
.sw{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(12px,1.4vw,20px)}
.sw button{display:grid;grid-template-rows:minmax(180px,22vw) auto;text-align:left;padding:0;border:1px solid rgba(239,237,235,.28);background:transparent;color:var(--white);cursor:pointer;font:inherit}
.sw .chip{display:block;box-shadow:inset 0 -1px 0 rgba(239,237,235,.28)}
.sw .info{display:grid;gap:6px;padding:18px}
.sw .nm{font-weight:500;font-size:18px}
.sw .hx{font-size:14px;color:rgba(239,237,235,.65);font-variant-numeric:tabular-nums}
.sw .cp{font-size:13px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:#D96A71}
@media (max-width:980px){.sw{grid-template-columns:repeat(2,minmax(0,1fr))}}
.logos{display:grid;grid-template-columns:1fr 1fr;gap:clamp(12px,1.4vw,20px)}
.logos figure{margin:0;display:grid;gap:14px}
.logos .plate{display:grid;place-items:center;aspect-ratio:16/9;padding:12%;border:1px solid rgba(239,237,235,.16)}
.logos img{width:100%;height:auto}
.logos figcaption{font-size:14px;color:rgba(239,237,235,.65)}
@media (max-width:820px){.logos{grid-template-columns:1fr}}
.dl{display:flex;flex-wrap:wrap;gap:20px 36px;align-items:center;margin-top:clamp(36px,4vw,56px)}
.typeSpec{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,4vw,64px);align-items:end}
.typeSpec .big{font-weight:500;font-size:clamp(72px,12vw,180px);line-height:.85;letter-spacing:-.05em}
.typeSpec .big .q{font-weight:300}
@media (max-width:820px){.typeSpec{grid-template-columns:1fr}}
</style>'''
sw_html = ''.join(f'<button type="button" class="rv d{i % 4}" data-hex="{h}"><span class="sr">Copy </span><span class="chip" style="background:{h}"></span><span class="info"><span class="nm">{n}</span><span class="hx">{h} &middot; RGB {r}, {g}, {b}</span><span class="cp">Copy hex</span></span></button>' for i, (n, h, (r, g, b)) in enumerate(SW))
kit_body = KIT_STYLE + hero('Brand kit', 'Need our brand assets?', 'No problem.', 'The official MAVERIX logo suite and color palette, in one place.', '', 'Download the logos', href=LIVE + '/s/MAVERIX-Logo-Suite-2026.zip') + f'''
<section class="band" style="background:var(--black)">
  <div class="inner">
    <div class="stackHead rv"><p class="label">Logo</p><h2 class="h2">The wordmark.<span class="q">Use it as supplied.</span></h2></div>
    <div class="logos">
      <figure class="rv"><div class="plate" style="background:var(--ox)"><img src="{LOGO}" alt="MAVERIX wordmark, white"></div><figcaption>Primary wordmark, white. For dark and photographic backgrounds.</figcaption></figure>
      <figure class="rv d1"><div class="plate" style="background:var(--off)"><img src="assets/maverix-wordmark-color.svg" alt="MAVERIX wordmark, color"></div><figcaption>Primary wordmark, color. For light backgrounds.</figcaption></figure>
    </div>
    <div class="dl rv"><a class="btn" href="{LIVE}/s/MAVERIX-Logo-Suite-2026.zip">Download logo suite (.zip) {ARW}</a><p class="body" style="margin:0">Includes the primary and secondary wordmarks in white, color, and black, for print and digital.</p></div>
  </div>
</section>
<section class="band" style="background:var(--black);padding-top:0">
  <div class="inner">
    <div class="stackHead rv"><p class="label">Color palette</p><h2 class="h2">Our colors.<span class="q">Click any swatch to copy its hex.</span></h2></div>
    <div class="sw" id="sw">{sw_html}</div>
  </div>
</section>
<section class="band" style="background:var(--ox)">
  <div class="inner typeSpec">
    <div class="rv"><p class="label">Type on this site</p><p class="big" style="margin:28px 0 0" aria-hidden="true">Aa<span class="q">Aa</span></p></div>
    <div class="rv d1" style="display:grid;gap:16px"><p class="lead">Inter Tight, in two weights: Medium 500 for the statement, Light 300 for the answer.</p><p class="body">Used across this website for headlines and body. It&rsquo;s a site choice, not part of the official brand kit.</p></div>
  </div>
</section>
<p class="sr" id="swMsg" role="status" aria-live="polite"></p>
<script>{{document.querySelectorAll('#sw button').forEach(b=>b.addEventListener('click',async()=>{{const c=b.querySelector('.cp');try{{await navigator.clipboard.writeText(b.dataset.hex);c.textContent='Copied '+b.dataset.hex;const m=document.getElementById('swMsg');if(m)m.textContent='Copied '+b.dataset.hex+' to the clipboard';}}catch(e){{c.textContent=b.dataset.hex;}}setTimeout(()=>{{c.textContent='Copy hex';}},1800);}}));}}</script>
''' + connect('Ready to grow?', 'Let&rsquo;s talk to see if we can help.', '')

pages.update({
    'about.html': ('about', 'About | MAVERIX', 'The MAVERIX About page: how the firm operates, six beliefs, the team of operators with bios, a track record band, and the advisory board. Dark oxblood editorial design with crimson accents.', about_body),
    'how-we-see-it.html': ('how-we-see-it', 'How we see it | MAVERIX', 'MAVERIX insights hub: latest blog deep dives, The Loop monthly archive on LinkedIn, and press coverage. Dark editorial index with crimson hover bars.', how_body),
    'blog.html': ('how-we-see-it', 'Blog | MAVERIX', 'The MAVERIX blog index: deep dives, hot takes and essays from the team, filterable by type. Large editorial list with crimson hover bars.', blog_body),
    'article.html': ('how-we-see-it', 'There is No Box | MAVERIX', 'An article page template for the MAVERIX blog, shown with the post There is No Box by Jeff Kennedy: large headline, byline, reading progress bar, pull quotes and next and previous posts.', article_body),
    'connect.html': ('connect', 'Connect | MAVERIX', 'The MAVERIX contact page: a short form asking who you are, what you need most among access, strategy and execution, and where you want to go, plus social links. Preview form, not yet connected.', connect_body),
    'brand-kit.html': ('', 'Brand kit | MAVERIX', 'The MAVERIX brand kit page: the official wordmark on dark and light, a download of the 2026 logo suite, and the five brand colors with click-to-copy hex values.', kit_body),
})
