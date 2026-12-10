#!/usr/bin/env python3
"""Builds the MAVERIX inner pages (Solutions, PropTech, Brokerage) from one shared shell."""
import html, os

OUT = os.path.dirname(os.path.abspath(__file__))
LIVE = 'https://www.maverixadvisory.com'
ARW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4"/></svg>'
LOGO = 'assets/maverix-wordmark-white.svg'
e = html.escape

def mnav(slug):
    items = [('index.html', 'Home', 'home'), ('solutions.html', 'Solutions', 'solutions'), ('proptech.html', 'PropTech', 'proptech'), ('brokerage.html', 'Brokerage', 'brokerage'),
             ('about.html', 'About', 'about'), ('how-we-see-it.html', 'How we see it', 'how-we-see-it'), ('connect.html', 'Connect', 'connect')]
    lis = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if s == slug else ""}>{t}</a></li>' for h, t, s in items)
    return f'''<div class="mnav" id="mnav" hidden><nav aria-label="Menu"><ul>{lis}</ul></nav><div class="foot2"><p>Access. Strategy. Execution.</p><a class="btn" href="connect.html" style="align-self:flex-start">Start the conversation {ARW}</a></div></div>'''

def shell(slug, title, search, body, fn=None):
    if fn in SEO: title = SEO[fn][1]
    nav = [('solutions.html', 'Solutions', 'solutions'), ('proptech.html', 'PropTech', 'proptech'), ('brokerage.html', 'Brokerage', 'brokerage'),
           ('about.html', 'About', 'about'), ('how-we-see-it.html', 'How we see it', 'how-we-see-it')]
    links = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if s == slug else ""}>{t}</a>' for h, t, s in nav)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="{e(search)}">
{head_tags(fn) if fn in SEO else ""}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top" id="top">
  <a class="logo" href="index.html" aria-label="MAVERIX home"><img src="{LOGO}" alt="MAVERIX"></a>
  <nav class="nav" aria-label="Main">{links}<a class="cta" href="connect.html"{" aria-current=\"page\"" if slug == "connect" else ""}>Connect</a></nav>
  <button class="menuBtn" type="button" aria-expanded="false" aria-controls="mnav"><i></i><i></i><span class="sr">Menu</span></button>
</header>
{mnav(slug)}
<main id="main">
{body}
</main>
{FOOTER}
<script src="site.js"></script>
</body>
</html>
'''

FOOTER = f'''<footer class="foot">
  <div class="inner">
    <div class="grid">
      <a class="logo" href="index.html" aria-label="MAVERIX home"><img src="{LOGO}" alt="MAVERIX"></a>
      <div class="cols">
        <div><h3>Explore</h3><ul><li><a href="solutions.html">Solutions</a></li><li><a href="proptech.html">PropTech services</a></li><li><a href="brokerage.html">Brokerage services</a></li><li><a href="connect.html">Connect</a></li></ul></div>
        <div><h3>Company</h3><ul><li><a href="about.html">About</a></li><li><a href="how-we-see-it.html">How we see it</a></li><li><a href="brand-kit.html">Our brand kit</a></li><li><a href="https://www.maverixadvisory.com/privacy-policy">Privacy Policy</a></li></ul></div>
        <div><h3>MAVERIX, expanded</h3><ul><li><a href="https://eightyunder80.com/">80 Under 80</a></li><li><a href="https://events.realestate/events">Events.RealEstate</a></li></ul></div>
        <div><h3>Follow</h3><ul><li><a href="https://www.linkedin.com/company/maverix-advisory-group/posts/">LinkedIn</a></li><li><a href="https://www.instagram.com/maverix_advisory/">Instagram</a></li><li><a href="https://www.youtube.com/@MaverixAdvisoryGroup">YouTube</a></li></ul></div>
      </div>
    </div>
    <div class="sign"><img src="{LOGO}" alt="" aria-hidden="true"></div>
    <p class="legal">&copy; 2026 MAVERIX. All rights reserved.</p>
  </div>
</footer>'''

exec(open(os.path.join(OUT, 'seo.py')).read())

def hero(label, a, b, lead, body, cta, href='connect.html'):
    return f'''<section class="pageHero" data-io>
  <svg class="conn" data-geo="meet" data-draw="load" aria-hidden="true"><path pathLength="1"/><path pathLength="1" style="opacity:.7"/><path pathLength="1" style="opacity:.5"/></svg>
  <div class="inner">
    <p class="label rv">{label}</p>
    <h1><span class="mask"><span>{a}</span></span><span class="mask"><span class="q">{b}</span></span></h1>
    <div class="heroFoot rv d3">
      <div style="display:grid;gap:16px;max-width:520px"><p class="lead">{lead}</p>{f'<p class="body">{body}</p>' if body else ''}</div>
      <a class="btn" href="{href}">{cta} {ARW}</a>
    </div>
  </div>
  <span class="cue" aria-hidden="true"></span>
</section>'''

def connect(a, b, lead, cta='Start the conversation'):
    return f'''<section class="band connect">
  <svg class="conn" data-geo="converge" data-target="#goBtn" aria-hidden="true"><path pathLength="1"/><path pathLength="1"/><path pathLength="1" style="opacity:.6"/><path pathLength="1" style="opacity:.6"/></svg>
  <div class="inner">
    <p class="label">Connect</p>
    <h2 class="big">{a}<span class="q">{b}</span></h2>
    {f'<p class="lead">{lead}</p>' if lead else ''}
    <div class="go"><a class="btn" id="goBtn" href="connect.html">{cta} {ARW}</a></div>
    <p class="tag">Access. Strategy. Execution.</p>
  </div>
</section>'''

def services(label, a, b, items):
    rows = ''.join(f'<li class="rv"><details><summary><span class="n">{i + 1:02d}</span><span class="t">{t}</span><span class="pm" aria-hidden="true"></span></summary><div class="a"><p>{d}</p></div></details></li>' for i, (t, d) in enumerate(items))
    return f'''<section class="band" style="background:var(--ox)">
  <div class="inner">
    <div class="stackHead rv"><p class="label">{label}</p><h2 class="h2">{a}<span class="q">{b}</span></h2></div>
    <ul class="svc">{rows}</ul>
  </div>
</section>'''

def points(label, a, b, items, after='', bg='var(--black)', diag=True):
    lis = ''.join(f'<li class="rv d{min(i, 3)}"><p>{t}</p></li>' for i, t in enumerate(items))
    line = '<svg class="conn" data-geo="diag" data-x=".9" aria-hidden="true"><path pathLength="1"/></svg>' if diag else ''
    return f'''<section class="band" style="background:{bg}">
  {line}
  <div class="inner">
    <div class="stackHead rv"><p class="label">{label}</p><h2 class="h2 wide" style="max-width:24ch">{a}<span class="q">{b}</span></h2></div>
    <ol class="pts">{lis}</ol>
    {after}
  </div>
</section>'''

# ---------------------------------------------------------------- Solutions
SOL_STYLE = '''<style>
.idea{position:relative;height:220vh;background:var(--black)}
.pin{position:sticky;top:0;height:100vh;height:100svh;display:flex;align-items:center;padding:0 var(--pad);overflow:hidden}
.pin .inner{width:100%}
.noise{margin:clamp(24px,3vw,40px) 0 0;display:grid;gap:clamp(4px,.8vw,12px)}
.noise span{display:block;font-weight:300;font-size:clamp(40px,min(8.6vw,10.4vh),132px);line-height:.96;letter-spacing:-.05em;color:var(--off);will-change:filter,opacity}
.noise .first{font-weight:500;font-size:clamp(28px,min(5.3vw,7vh),76px);letter-spacing:-.04em;color:var(--white);margin-bottom:clamp(4px,1vw,16px)}
.rule{display:block;height:2px;width:clamp(64px,8vw,120px);background:var(--crimson);margin:clamp(24px,4vh,48px) 0;transform-origin:left;transform:scaleX(0)}
.js .resolve{opacity:0;transform:translateY(24px)}
.resolve .body{margin-top:24px}
.idea .h2{font-size:clamp(34px,min(5.3vw,7vh),76px);max-width:none}
.lv{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,460px);align-items:end;gap:24px 48px;padding:clamp(32px,3.4vw,52px) 0;border-top:1px solid rgba(239,237,235,.16)}
.lv .k{display:block;font-size:14px;letter-spacing:.08em;color:#D96A71;margin-bottom:10px;font-variant-numeric:tabular-nums}
.lv .word{transition:transform 1.4s var(--ease),opacity 1.4s var(--ease)}
.lv .detail{display:grid;gap:14px;padding-bottom:clamp(0px,1.2vw,18px)}
.lv.flip{grid-template-columns:minmax(0,460px) minmax(0,1fr)}
.lv.flip .wcell{order:2;justify-self:end;text-align:right}
.js .lv:not(.in) .word{opacity:0;transform:translateX(-6%)}
.js .lv.flip:not(.in) .word{transform:translateX(6%)}
@media (max-width:820px){.lv,.lv.flip{grid-template-columns:minmax(0,1fr)}.lv.flip .wcell{order:0;justify-self:start;text-align:left}}
#together{position:relative;height:280vh;background:var(--ox)}
#together .pin{align-items:center}
#together svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
#together path{fill:none;stroke:var(--crimson);stroke-width:1.5;stroke-dasharray:1;stroke-dashoffset:1}
#together path[data-m]{stroke-width:3}
#together text{fill:rgba(239,237,235,.7);font:500 12px "Inter Tight",sans-serif;letter-spacing:.12em;text-transform:uppercase;opacity:0}
#together .col{position:relative;z-index:1;max-width:min(560px,46vw);display:grid;gap:clamp(16px,2vw,24px)}
#together .st{margin:0;opacity:1}
.js #together .st{font-size:clamp(24px,2.8vw,40px);line-height:1.12;letter-spacing:-.025em;font-weight:300;opacity:.12}
#together .st{margin:0;font-size:clamp(24px,2.8vw,40px);line-height:1.12;letter-spacing:-.025em;font-weight:300}
#together .st b{font-weight:500}
#together .final{margin:clamp(8px,1.4vw,20px) 0 0;font-weight:500;font-size:clamp(34px,4.4vw,64px);line-height:1;letter-spacing:-.04em}
.js #together .final{opacity:0}
@media (max-width:820px){#together .pin{align-items:flex-end;padding-bottom:12vh}#together .col{max-width:none}}
.how{background:var(--black)}
.qs{list-style:none;margin:0;padding:0;counter-reset:q}
.qs li{display:grid;grid-template-columns:auto minmax(0,1fr);gap:clamp(16px,3vw,40px);align-items:baseline;padding:clamp(22px,2.4vw,34px) 0;border-top:1px solid rgba(239,237,235,.16)}
.qs li::before{counter-increment:q;content:counter(q, decimal-leading-zero);font-size:14px;letter-spacing:.08em;color:#D96A71;font-variant-numeric:tabular-nums}
.qs p{margin:0;font-weight:300;font-size:clamp(26px,3.6vw,52px);line-height:1.06;letter-spacing:-.03em}
.promise{display:flex;flex-wrap:wrap;gap:12px 40px;margin-top:clamp(40px,5vw,72px);padding-top:28px;border-top:1px solid rgba(239,237,235,.16)}
.promise p{margin:0;font-size:clamp(18px,1.55vw,22px);font-weight:500}
.promise p:last-child{color:rgba(239,237,235,.6);font-weight:300}
.routes{list-style:none;margin:clamp(40px,5vw,72px) 0 0;padding:0;border-bottom:1px solid rgba(239,237,235,.16)}
.routes a{display:grid;grid-template-columns:200px minmax(0,1fr) auto;gap:16px clamp(24px,4vw,64px);align-items:baseline;padding:clamp(24px,2.8vw,40px) 0;border-top:1px solid rgba(239,237,235,.16);text-decoration:none;transition:padding .5s var(--ease)}
.routes a:hover,.routes a:focus-visible{padding-left:clamp(12px,1.6vw,24px)}
.routes .k{font-size:13px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:#D96A71}
.routes .t{font-weight:300;font-size:clamp(26px,3.4vw,48px);line-height:1.08;letter-spacing:-.03em}
.routes svg{width:clamp(22px,2.4vw,32px);height:clamp(22px,2.4vw,32px);color:var(--crimson);align-self:center}
@media (max-width:820px){.routes a{grid-template-columns:minmax(0,1fr) auto}.routes .k{grid-column:1/-1}}
</style>'''

def lever(n, word, sub, body, flip):
    return f'''<div class="lv{' flip' if flip else ''}" data-io><div class="wcell"><span class="k">{n}</span><p class="giant word">{word}</p></div><div class="detail"><p class="lead">{sub}</p><p class="body">{body}</p></div></div>'''

solutions_body = SOL_STYLE + hero('Solutions', 'You deserve better', 'than a templated solution.',
    'Every company is different. Every market is different. But the problems are the same.',
    'Growth depends on several things working together. We align them so your business moves forward.', 'Start the conversation') + '''
<section class="idea" id="idea" aria-label="The idea">
  <div class="pin"><div class="inner">
    <p class="label">The idea</p>
    <p class="noise" aria-label="Most companies focus on more. More marketing. More conferences. More features. More.">
      <span class="first" aria-hidden="true">Most companies focus on more.</span>
      <span aria-hidden="true" data-n="1">More marketing.</span><span aria-hidden="true" data-n="2">More conferences.</span><span aria-hidden="true" data-n="3">More features.</span><span aria-hidden="true" data-n="4">More.</span>
    </p>
    <span class="rule" aria-hidden="true"></span>
    <div class="resolve"><h2 class="h2">More isn&rsquo;t always the answer.<span class="q">Slow down to speed up.</span></h2>
      <p class="body">Be effective first, then pursue speed and efficiency. We help you get both.</p></div>
  </div></div>
</section>
<section class="band" style="background:var(--ox)">
  <svg class="conn" data-geo="thru" data-sel=".lv .word" aria-hidden="true"><path pathLength="1" style="stroke-width:1;opacity:.45"/><path pathLength="1" style="stroke-width:2"/></svg>
  <div class="inner">
    <div class="stackHead rv"><p class="label">The three levers</p><h2 class="h2">Three levers.<span class="q">Pulled together.</span></h2></div>
''' + lever('01', 'Access', 'If you&rsquo;re not in the right rooms, it&rsquo;s really hard to have the right conversations.', 'We help you navigate the industry landscape so you have the right conversations, with the right people, at the right time.', False) \
    + lever('02', 'Strategy', 'All companies have a strategy, but many lack clarity and focus.', 'Unclear strategy creates confusion and delay. We cut through the noise to identify what matters most, then focus on what will move the needle.', True) \
    + lever('03', 'Execution', 'Ideas alone don&rsquo;t create growth. Execution does.', 'Ideas are common. A good idea executed well is rare. We value creativity, but execution is our focus: building partnerships, implementing the plan, and building momentum.', False) + '''
  </div>
</section>
<section id="together" aria-label="How it comes together">
  <svg aria-hidden="true"><path data-l pathLength="1"/><path data-l pathLength="1"/><path data-l pathLength="1"/><path data-m pathLength="1"/><text>Access</text><text>Strategy</text><text>Execution</text></svg>
  <div class="pin"><div class="inner"><div class="col">
    <p class="label">How it comes together</p>
    <p class="st"><b>Access</b> without strategy wastes opportunities.</p>
    <p class="st"><b>Strategy</b> without execution stalls growth.</p>
    <p class="st"><b>Execution</b> without access isn&rsquo;t possible.</p>
    <p class="final">Aligned on all three, a company is unstoppable.</p>
  </div></div></div>
</section>
<section class="band how">
  <svg class="conn" data-geo="diag" data-x=".9" aria-hidden="true"><path pathLength="1"/></svg>
  <div class="inner">
    <div class="stackHead rv"><p class="label">How we work</p><h2 class="h2">We don&rsquo;t show up<span class="q">with preconceived ideas.</span></h2><p class="body">We start with curiosity about your business, and four questions.</p></div>
    <ol class="qs">
      <li class="rv"><p>Where are you now?</p></li>
      <li class="rv d1"><p>Where do you want to go?</p></li>
      <li class="rv d2"><p>What&rsquo;s working, and what isn&rsquo;t?</p></li>
      <li class="rv d3"><p>Which result would have the biggest impact?</p></li>
    </ol>
    <div class="promise rv"><p>No unnecessary complexity. No drawn-out timelines.</p><p>Just clarity on the next steps.</p></div>
  </div>
</section>
<section class="band" style="background:var(--ox)">
  <div class="inner">
    <div class="stackHead rv"><p class="label">Who we serve</p><h2 class="h2 wide">Two kinds of companies.<span class="q">One standard of execution.</span></h2></div>
    <ul class="routes">
      <li class="rv"><a href="proptech.html"><span class="k">For PropTech</span><span class="t">Scale distribution, partnerships, and revenue.</span>''' + ARW + '''</a></li>
      <li class="rv d1"><a href="brokerage.html"><span class="k">For Brokerages</span><span class="t">Grow with structure and scale without drag.</span>''' + ARW + '''</a></li>
    </ul>
  </div>
</section>
''' + connect('Ready to grow?', 'Let&rsquo;s talk to see if we can help.', '')

# ---------------------------------------------------------------- Audience template
AUD_STYLE = '''<style>
.problem{background:var(--black)}
.problem .big{margin:clamp(28px,3vw,40px) 0 0;font-weight:300;font-size:clamp(30px,4.4vw,64px);line-height:1.06;letter-spacing:-.035em;max-width:24ch}
.problem .big b{font-weight:500}
.problem .stamp{margin:clamp(40px,6vw,88px) 0 0;display:flex;align-items:center;gap:20px;font-weight:500;font-size:clamp(22px,2.4vw,34px);letter-spacing:-.02em}
.problem .stamp::before{content:"";width:clamp(40px,6vw,88px);height:2px;background:var(--crimson);flex:none}
.pile{list-style:none;margin:clamp(32px,4vw,56px) 0 0;padding:0;display:grid}
.pile li{font-weight:300;font-size:clamp(28px,4.4vw,64px);line-height:1.08;letter-spacing:-.035em;padding:clamp(10px,1.2vw,18px) 0;border-top:1px solid rgba(239,237,235,.14)}
.pile li span{color:rgba(239,237,235,.45)}
.intro{background:var(--off);color:var(--ox)}
.intro .label{color:rgba(41,14,12,.7)}
.intro .h2 .q{color:rgba(41,14,12,.55)}
.intro .cols2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px clamp(40px,6vw,96px);margin-top:clamp(40px,5vw,72px)}
.intro .cols2 p{margin:0;font-size:clamp(17px,1.4vw,20px);line-height:1.55;color:rgba(41,14,12,.8)}
.intro .close{margin:clamp(40px,5vw,72px) 0 0;font-weight:500;font-size:clamp(26px,3.2vw,46px);line-height:1.08;letter-spacing:-.03em;max-width:24ch}
@media (max-width:820px){.intro .cols2{grid-template-columns:minmax(0,1fr)}}
.why{background:var(--black)}
.why .cta{margin-top:clamp(40px,5vw,72px)}
.forYou .note{margin:clamp(40px,5vw,72px) 0 0;display:flex;gap:20px;align-items:center;font-size:clamp(18px,1.55vw,22px);color:rgba(239,237,235,.6)}
.forYou .note::before{content:"";width:40px;height:1.5px;background:var(--crimson);flex:none}
.bigword{position:absolute;right:calc(-1 * var(--pad));bottom:-0.16em;margin:0;font-weight:500;font-size:clamp(120px,24vw,360px);line-height:.8;letter-spacing:-.06em;color:rgba(168,51,59,.14);pointer-events:none;white-space:nowrap}
.pageHero .inner{z-index:1}
.pageHero h1{font-size:clamp(44px,7vw,104px);max-width:17ch}
@media (max-width:820px){.bigword{display:none}}
</style>'''

def audience(slug, word, sub_a, sub_b, hero_body, hero_cta, problem, svc, why, forYou, conn, extra_after_hero=''):
    bw = f'<p class="bigword" aria-hidden="true">{word}</p>'
    h = hero('Who we serve &middot; ' + word, sub_a, sub_b, hero_body, '', hero_cta)
    h = h.replace('<span class="cue"', bw + '<span class="cue"')
    return AUD_STYLE + h + extra_after_hero + problem + services(*svc) + points(*why) + points(*forYou[:4], after=forYou[4], bg='var(--ox)', diag=False) + faq_html(slug + '.html') + connect(*conn)

# PropTech
pt_problem = '''<section class="band problem">
  <svg class="conn" data-geo="diag" data-x=".88" aria-hidden="true"><path pathLength="1"/></svg>
  <div class="inner">
    <p class="label rv">The problem</p>
    <p class="big rv d1">PropTech companies rarely fail because of the product. <b>They stall</b> when they can&rsquo;t reach the right people, misread how brokerages make decisions, or can&rsquo;t turn interest into scalable growth.</p>
    <p class="stamp rv d2">A great product still needs a strong market strategy.</p>
  </div>
</section>'''
proptech_body = audience('proptech', 'PropTech', 'You&rsquo;ve built something that works.', 'Now you need to scale it.',
    'Sustainable growth needs access, strategy, and execution working together.', 'Start the conversation',
    pt_problem,
    ('How we can help', 'Our services.', 'Built for scaling into real estate.', [
        ('Enterprise sales &amp; brokerage access', 'Opening the right doors, building key relationships, and turning conversations into deals.'),
        ('Go-to-market strategy', 'Deciding how you go to market, to whom, and with what message, backed by access to decision makers and executive-level execution.'),
        ('Channel partnerships', 'Building partnerships that increase stickiness and create new paths to distribution.'),
        ('Brand &amp; marketing strategy', 'Defining your unique value proposition and positioning, then marketing the brand so awareness turns into revenue.'),
        ('Reputation management', 'Shifting perception and resetting the narrative with your audience, especially after a negative event.')]),
    ('Why MAVERIX', 'Most advisory firms offer strategic advice.', 'We have the experience of executing it in this industry.', [
        'We understand <a href="brokerage.html" style="color:inherit;text-decoration-color:var(--crimson);text-underline-offset:6px">how brokerages work and how they make decisions</a>.',
        'We&rsquo;ve built brokerage relationships on mutual trust and value.',
        'We create partnerships that open new paths to distribution.',
        'We know what closes deals, and what doesn&rsquo;t.'],
        f'<div class="cta rv"><a class="btn" href="connect.html">Start the conversation {ARW}</a></div>'),
    ('Who this is for', 'We focus on situations where', 'the stakes are real.', [
        'You&rsquo;re trying to break into brokerages, or grow within them.',
        'Your product works, but distribution and adoption have stalled.',
        'You&rsquo;re preparing for fundraising, expansion, or partnerships.',
        'You&rsquo;re tired of slow cycles and surface-level advisory.'],
        '<p class="note rv">Not for companies looking for passive guidance or generic consulting.</p><p class="note rv" style="margin-top:20px"><a href="brokerage.html" style="color:inherit;text-decoration-color:var(--crimson);text-underline-offset:5px">Running a brokerage? See how we work with brokerages.</a></p>'),
    ('Ready to grow?', 'Let&rsquo;s talk to see if we can help.', ''))

# Brokerage
bk_intro = '''<section class="band intro">
  <div class="inner">
    <p class="label rv">Our approach</p>
    <h2 class="h2 rv d1" style="margin-top:28px;max-width:20ch">Growth starts with your business,<span class="q">not a template.</span></h2>
    <div class="cols2 rv d2">
      <p>There is no standard playbook for growing a brokerage. Generic consulting ignores the differences between companies, leadership teams, and markets. We start with who you are, what you can do, and where you want to go.</p>
      <p>Then we help where it counts: the right partner introductions, the difficult decisions, and hands-on execution alongside your leadership. Recruiting, leadership structure, partnerships, and <a href="https://www.maverixadvisory.com/blog/blog-hot-take-bad-ai-is-worse-than-no-ai-at-all-jeff-kennedy" style="color:inherit;text-decoration-color:var(--crimson);text-underline-offset:4px">the technology your agents actually use</a> all have to align. We recommend only what you need.</p>
    </div>
    <p class="close rv d3">And when we&rsquo;re done, your brokerage is stronger than when we found it.</p>
  </div>
</section>'''
bk_problem = '''<section class="band problem">
  <svg class="conn" data-geo="diag" data-x=".88" aria-hidden="true"><path pathLength="1"/></svg>
  <div class="inner">
    <p class="label rv">The problem</p>
    <p class="big rv d1">Most brokerages aren&rsquo;t struggling because of one issue. <b>It&rsquo;s everything at once.</b></p>
    <ul class="pile">
      <li class="rv">Growth <span>without clear structure.</span></li>
      <li class="rv d1">Recruiting <span>without long-term retention.</span></li>
      <li class="rv d2">Technology <span>without real adoption.</span></li>
      <li class="rv d3">Revenue models <span>that don&rsquo;t scale cleanly.</span></li>
      <li class="rv d4">Leadership <span>deciding without full visibility.</span></li>
    </ul>
    <p class="stamp rv">Each one is manageable. Together, they slow the business. The system isn&rsquo;t working as a whole.</p>
  </div>
</section>'''
brokerage_body = audience('brokerage', 'Brokerage', 'Running a brokerage is one thing.', 'Scaling it is another.',
    'Growth, profitability, operations, technology, and leadership have to work together, or the business starts to break. We help build the structure so your brokerage performs the way it should.', 'Start the conversation',
    bk_problem,
    ('Our services', 'Where we focus.', 'Six ways we strengthen a brokerage.', [
        ('Strategic growth &amp; market expansion', 'Identifying where and how to expand, and what has to be in place for expansion to work in practice.'),
        ('Revenue optimization', 'Finding and fixing lost revenue, and building a model that supports growth without churn or friction.'),
        ('Digital transformation', 'Selecting the right tools, building an adoption strategy, and turning technology into results.'),
        ('Operational efficiency', 'Finding where systems slow the business down, and rebuilding them so it can scale.'),
        ('Education, coaching &amp; leadership', 'Working with leadership to sharpen decisions, develop managers, and build a culture of performance.'),
        ('Luxury program development', 'Building the strategy, structure, and positioning to compete at the high end of the market.')]),
    ('Why MAVERIX', 'Most firms specialize in one piece of the business.', 'We look at how it all works together.', [
        'Scaled brokerages across multiple markets.',
        'Improved profitability without disrupting growth.',
        'Implemented technology that actually drives results.',
        'Worked with leadership teams navigating real operational complexity.'],
        f'<p class="body rv" style="margin-top:clamp(32px,4vw,56px)">We help you prioritize what matters, then execute in a way that holds together. Not only growing the business, but running a better one.</p><div class="cta rv"><a class="btn" href="connect.html">Start the conversation {ARW}</a></div>'),
    ('Who this is for', 'This is for you if', 'you know it could run better.', [
        'You&rsquo;re growing, but performance isn&rsquo;t as consistent as it should be.',
        'You&rsquo;re deciding across recruiting, operations, and technology without full alignment.',
        'You want to improve real profitability, not just top-line growth.',
        'You&rsquo;re preparing for expansion, acquisition, or long-term scale.'],
        '<ol class="pts" style="margin-top:0" start="5"><li class="rv" style="counter-set:p 4"><p>You know the business could run better, but aren&rsquo;t sure where to start.</p></li></ol><p class="note rv">Not for brokerages looking for quick fixes or one-size-fits-all solutions.</p><p class="note rv" style="margin-top:20px"><a href="proptech.html" style="color:inherit;text-decoration-color:var(--crimson);text-underline-offset:5px">Building for brokerages? See how we work with proptech.</a></p>'),
    ('If you&rsquo;re serious about scaling,', 'not just experimenting, we should talk.', ''),
    extra_after_hero=bk_intro)

pages = {
    'solutions.html': ('solutions', 'Solutions | MAVERIX', 'The MAVERIX Solutions page: why more is not the answer, the three levers of Access, Strategy and Execution, how they come together, how the firm works, and who it serves. Dark oxblood editorial design with crimson lines that draw and converge as you scroll.', solutions_body),
    'proptech.html': ('proptech', 'PropTech | MAVERIX', 'MAVERIX services for PropTech companies: the problem, five services from brokerage access to reputation management, why MAVERIX, and who it is for. Dark editorial page with an expandable service index.', proptech_body),
    'brokerage.html': ('brokerage', 'Brokerage | MAVERIX', 'MAVERIX services for real estate brokerages: the approach, the problem of everything at once, six services, why MAVERIX, and who it is for. Dark editorial page with an expandable service index.', brokerage_body),
}
exec(open(os.path.join(OUT, 'pages2.py')).read())
for fn, (slug, title, search, body) in pages.items():
    open(os.path.join(OUT, fn), 'w').write(shell(slug, title, search, body, fn).replace('{FOOTER}', FOOTER))
print('built', list(pages))
