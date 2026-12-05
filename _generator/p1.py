from lib import *
def svc_cards(cls=''):
  out=''
  for i,s in enumerate(SVC):
    out+=f'''<a class="stake {cls}" href="{s['slug']}.html" data-r style="--d:{i*60}ms"><div class="stk-img">{img(s['hero'],sizes='(max-width:700px) 90vw, 340px')}</div><div class="stk-tag"><span class="stk-hole" aria-hidden="true"></span>{ic(s['icon'],'ic stk-ic')}<h3>{s['name']}</h3><p>{s['short']}</p><span class="more">See the service {ic('arrow')}</span></div><span class="stk-pt" aria-hidden="true"></span></a>'''
  return f'<div class="stakes">{out}</div>'
def visit_strip():
  steps=''.join(f'<li class="vs-step" style="--i:{i}"><span class="vs-n">0{i+1}</span>{ic(icn,"ic vs-ic")}<h3>{t}</h3><p>{d}</p></li>' for i,(t,d,icn) in enumerate(STANDARD))
  return f'''<section class="sec visit" id="visit"><div class="wrap">{sec_h('Every visit','What a standard visit includes','The same four steps on every lawn, every time. It’s right there on our trailer sign.')}
<div class="vs" data-visit><div class="vs-lawn" aria-hidden="true"><div class="vs-cut"></div><div class="vs-mower">{ic('mower')}</div></div><ol class="vs-steps">{steps}</ol></div></div></section>'''
def home():
  slides=[('hero-lake','Riverfront lawn · fresh cut'),('fountain','Fountain circle · hedges & lawn'),('pool-rock','Pool deck · decorative rock'),('s-dock2','River dock · stained'),('topiary','Shaped shrubs · clean cuts'),('fb-river','Riverfront · mowed to the dock'),('s-mulch-trop','Front walk · fresh red mulch')]
  sch=[biz_schema(),{"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":BASE}]
  revs=[REVD[n] for n in ['Jo Locascio','Brian Stearns','Michelle Czajkowski','Talesia Locklear']]
  hang=''.join(hanger(*r,i=i,short=True) for i,r in enumerate(revs))
  why=''.join(f'<div class="why-c" data-r style="--d:{i*80}ms">{ic(c,"ic why-ic")}<h3>{t}</h3><p>{d}</p></div>' for i,(t,d,c) in enumerate(WHY))
  marq=' '.join(f'<span>{x}</span><i aria-hidden="true">✦</i>' for x in ['Edging','Mowing','Weed eating','Blowing','Mulch','Pine straw','Decorative rock','Sod installation','Shrub &amp; hedge trimming','Yard cleanups','Pressure washing','Fence &amp; dock staining','Gutter cleaning'])
  posts=''.join(f'<a class="tip" href="tips-{p["slug"]}.html" data-r>{img(p["img"],sizes="(max-width:700px) 90vw, 380px")}<span class="tip-k">Lawn tips</span><h3>{p["title"]}</h3><p>{p["dek"]}</p></a>' for p in POSTS)
  return head(f'{NAME} | Lawn Care in Putnam & Flagler Counties, FL','Family-owned lawn care and landscaping in Satsuma, Palatka, Palm Coast and across Putnam and Flagler Counties, FL. Mowing, mulch, sod, hedges, cleanups, pressure washing. Free estimates: (386) 559-1174.','index.html',sch)+header('index.html')+f'''
<div class="intro" hidden aria-hidden="true"><div class="in-lawn"></div><div class="in-mower">{ic('mower')}</div><div class="in-logo">{emblem('i')}<p>THE SOLUTION IS SIMPLE.</p></div></div>
<section class="hero"><div class="stripes-bg" aria-hidden="true"></div><canvas class="clip-cv" aria-hidden="true"></canvas><div class="wrap hero-g">
<div class="hero-tx"><p class="kick lt"><span class="kd"></span>Residential &amp; commercial lawn care · Putnam &amp; Flagler Counties, FL</p>
<h1><span class="sr">{NAME}: residential and commercial lawn care and landscaping in Satsuma, Palatka, Palm Coast and across Northeast Florida.</span><span class="h1v" aria-hidden="true"><span class="w" style="--i:0">The</span> <span class="w" style="--i:1">solution</span> <span class="w" style="--i:2">is</span> <span class="w hl" style="--i:3">simple.</span></span></h1>
<p class="lead">Give Simple Solutions Lawn Maintenance a call! We’re a family-owned and operated team, and for over 10 years we’ve been the reliable alternative to services that fail to show up or meet your standards.</p>
<div class="ctas"><a class="btn call xl" href="tel:{TEL}">{ic('phone')} Call {PHONE}</a><a class="btn ghost lt xl" href="contact.html">Get a free estimate</a></div>
<div class="ysign"><div class="ys-board">{stars(5.0)}<b>{RATING}</b><span><a href="reviews.html">{RCOUNT} Google reviews</a></span><span class="ys-sep"></span><span class="status" data-status><span class="dot"></span><span class="st-t">Office hours</span></span></div><div class="ys-legs" aria-hidden="true"><i></i><i></i></div></div></div>
<div class="hero-prop">{sign(slides)}</div></div>{BLADES}</section>
<div class="marq" aria-label="Services"><div class="marq-t">{marq}{marq}</div></div>
{visit_strip()}
<section class="sec svc-sec"><div class="wrap">{sec_h('Pick your patch','Lawn care, landscaping and property services','Beyond standard mowing, we offer a variety of services to enhance your curb appeal, for homes and businesses alike.')}{svc_cards()}
<div class="split2"><a class="seg" href="residential.html" data-r>{ic('home','ic seg-ic')}<div><h3>Residential</h3><p>Your home is your sanctuary, and your yard is its first impression.</p></div>{ic('arrow')}</a><a class="seg" href="commercial.html" data-r>{ic('building','ic seg-ic')}<div><h3>Commercial &amp; HOA</h3><p>Retail centers, office complexes, HOAs and industrial properties.</p></div>{ic('arrow')}</a></div></div></section>
<section class="sec dark mowline"><div class="stripes-bg" aria-hidden="true"></div><div class="wrap">{sec_h('Mow the line','Same yard, a few hours apart','Drag the mower across to see the before and after. Real jobs, real photos.','lt')}<div class="ba-g">{ba('ba-sod')}{ba('ba-hedge')}</div><p class="ctr"><a class="btn ghost lt" href="gallery.html">See the whole yard book {ic('arrow')}</a></p></div></section>
<section class="sec why"><div class="wrap why-g"><div>{sec_h('Why Simple Solutions','The reliable alternative','We understand the frustration of hiring a service that doesn’t show up or doesn’t treat your property with respect.')}<div class="why-cs">{why}</div></div>
<div class="meter" data-r><p class="meter-k">{ic('clock')} Hour meter</p>{odo('5.0','Google rating','5.0 out of 5')}{odo(str(RCOUNT),'Google reviews')}{odo('2013','Family-owned since')}{odo('2','Counties served')}</div></div></section>
<section class="sec doors"><div class="wrap">{sec_h('Left on the door','What neighbors say','5.0 stars across 43 Google reviews.')}<div class="hangers">{hang}</div><p class="ctr"><a class="btn ghost" href="reviews.html">Read all reviews {ic('arrow')}</a></p></div></section>
<section class="sec route-t"><div class="wrap rt-g"><div class="rt-tx" data-r><p class="kick"><span class="kd"></span>On the route</p><h2>Putnam &amp; Flagler Counties</h2><p>We are proud to be a staple in the Putnam County community, providing reliable maintenance for properties of all sizes, and we also serve Flagler County.</p>
<ul class="towns">{''.join(f'<li><a href="service-areas/{area_slug(t)}.html">{t}</a></li>' for t in PUTNAM+FLAGLER)}</ul><a class="btn" href="service-areas.html">See service areas {ic('arrow')}</a></div><div class="rt-card" data-r>{img('fb-sign',sizes='(max-width:800px) 92vw, 520px')}<p class="rt-cap">Look for the trailer: commercial &amp; residential, free estimates.</p></div></div></section>
{cta_band('Ready for a lawn you don’t have to think about?','Free estimates. Call John or Joanna Scarlett directly, and let us handle the hard work.')}'''+footer()

def services():
  sch=[biz_schema(),crumbs_schema([('Services','services.html')])]
  rows=''
  for i,s in enumerate(SVC):
    rows+=f'''<article class="srow" data-r><div class="srow-img">{img(s['hero'],sizes='(max-width:800px) 92vw, 520px')}</div><div class="srow-tx"><p class="kick"><span class="kd"></span>{s['tag'].title()}</p><h2>{s['name']}</h2>{''.join(f'<p>{E(p)}</p>' for p in s['intro'][:1])}
<ul class="ticks">{''.join(f'<li>{ic("check")}{E(x)}</li>' for x in s['inc'][:4])}</ul><a class="btn" href="{s['slug']}.html">More on {s['name'].split(' &')[0].split(',')[0].lower()} {ic('arrow')}</a></div></article>'''
  return head(f'Lawn Care & Property Services | {NAME}','Lawn maintenance, landscape beds, mulch, pine straw, rock, sod installation, shrub and hedge trimming, yard cleanups, pressure washing, fence and dock staining and gutter cleaning in Putnam and Flagler Counties, FL.','services.html',sch)+header('services.html')+phero('Our professional property services','Everything your yard needs, from one crew','From weekly mowing to sod, mulch, hedges, cleanups, pressure washing and gutters, for homes and businesses across Northeast Florida.',[('s-stripes','Backyard · fresh stripes'),('pool-rock','Pool deck · decorative rock'),('s-hedge2','Hedge row · sheared square')],'ALL SERVICES',crumbs=[('Services',None)])+visit_strip()+f'''<section class="sec"><div class="wrap srows">{rows}</div></section>
<section class="sec alt"><div class="wrap split2 big"><a class="seg" href="residential.html" data-r>{ic('home','ic seg-ic')}<div><h3>Residential lawn care</h3><p>Dedicated service for Northeast Florida homeowners.</p></div>{ic('arrow')}</a><a class="seg" href="commercial.html" data-r>{ic('building','ic seg-ic')}<div><h3>Commercial &amp; HOA</h3><p>Professional maintenance solutions for Florida businesses.</p></div>{ic('arrow')}</a></div></section>
{cta_band('Not sure what your yard needs?','Call for a free, no-obligation estimate. We’ll walk the property with you.')}'''+footer()

def svc_page(s):
  sib=[x for x in SVC if x is not s]
  qs=[(q,FAQD[q]) for q in s['faqs']]
  sch=[biz_schema(),crumbs_schema([('Services','services.html'),(s['name'],s['slug']+'.html')]),{"@context":"https://schema.org","@type":"Service","name":s['name'],"serviceType":s['name'],"description":s['intro'][0],"provider":{"@id":BASE+"#business"},"areaServed":[{"@type":"AdministrativeArea","name":"Putnam County, FL"},{"@type":"AdministrativeArea","name":"Flagler County, FL"}]+[{"@type":"City","name":f"{x}, FL"} for x in PUTNAM+FLAGLER],"url":BASE+s['slug']+'.html'}]
  if qs: sch.append(faq_schema(qs))
  photos=[s['hero']]+s['photos'][:2]
  slides=[(k,PHOTOS[k][1].split(' with ')[0]) for k in photos]
  intro=''.join(f'<p>{E(p)}</p>' for p in s['intro'])
  inc=''.join(f'<li>{ic("check")}{E(x)}</li>' for x in s['inc'])
  bas=''.join(ba(k) for k in [s.get('ba'),s.get('ba2')] if k)
  bas=f'<section class="sec dark mowline"><div class="stripes-bg" aria-hidden="true"></div><div class="wrap">{sec_h("Mow the line","Before &amp; after","Drag the mower across to compare. Same job, same day.","lt")}<div class="ba-g{" one" if bas.count("data-ba")==1 else ""}">{bas}</div></div></section>' if bas else ''
  strip=''.join(f'<figure class="pstrip-i" data-r>{img(k,sizes="(max-width:700px) 80vw, 300px")}</figure>' for k in s['photos'][2:])
  strip=f'<div class="pstrip">{strip}</div>' if strip else ''
  season=''
  if s.get('season'):
    season=f'''<section class="sec season" data-season="peak"><div class="wrap ss-g"><div data-r><p class="kick"><span class="kd"></span>Season switch</p><h2>Weekly in the growing season, bi-weekly in winter</h2><p>We offer flexible Standard Lawn Service schedules. Most of our clients opt for weekly service during the peak Florida growing season and bi-weekly service during the slower winter months.</p>
<div class="ss-tabs" role="tablist" aria-label="Season"><button role="tab" aria-selected="true" aria-controls="ssp" data-s="peak" id="sst1">{ic('sun')} Peak growing season</button><button role="tab" aria-selected="false" aria-controls="ssp" data-s="winter" id="sst2" tabindex="-1">{ic('snow')} Slower winter months</button></div></div>
<div class="ss-card" id="ssp" role="tabpanel" aria-live="polite"><div class="ss-lawn" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div><p class="ss-big"><span class="ss-peak">Weekly</span><span class="ss-winter">Bi-weekly</span></p><p class="ss-small"><span class="ss-peak">Grass grows fast in the Florida heat and rain. Most clients are on a weekly visit.</span><span class="ss-winter">Growth slows down. Most clients switch to a visit every other week.</span></p>
<div class="ss-cal" aria-hidden="true">{''.join(f'<i class="d{n%2}"></i>' for n in range(8))}</div></div></div></section>'''
  post=''
  if s.get('post'):
    p=next(x for x in POSTS if x['slug']==s['post'])
    post=f'<a class="tip wide" href="tips-{p["slug"]}.html" data-r>{img(p["img"],sizes="(max-width:700px) 90vw, 380px")}<div><span class="tip-k">Lawn tips</span><h3>{p["title"]}</h3><p>{p["dek"]} Read the full article {ic("arrow")}</p></div></a>'
  revs=''.join(hanger(*REVD[n],i=i) for i,n in enumerate(s['rev']))
  revs=f'<section class="sec doors"><div class="wrap">{sec_h("Left on the door","What customers say")}<div class="hangers">{revs}</div></div></section>' if revs else ''
  faqh=f'<section class="sec"><div class="wrap narrow">{sec_h("Questions","Good to know")}{faq_list(qs)}</div></section>' if qs else ''
  sibs=''.join(f'<a class="sib" href="{x["slug"]}.html">{ic(x["icon"])}<span>{x["name"]}</span></a>' for x in sib)
  chips=''.join(f'<a href="service-areas/{area_slug(t)}.html">{t}</a>' for t in PUTNAM+FLAGLER)
  return head(f'{s["name"]} in Putnam & Flagler Counties, FL | {NAME}',f'{s["short"]} {NAME} serves Satsuma, Palatka, Crescent City, Palm Coast, Bunnell and nearby. Free estimates: {PHONE}.',s['slug']+'.html',sch,og=isrc(s['hero'],1))+header('services.html')+phero(s['tag'].title(),s['name'],s['short'],slides,s['tag'],crumbs=[('Services','services.html'),(s['name'],None)])+f'''
<section class="sec"><div class="wrap svc-g"><div class="svc-tx" data-r><p class="kick"><span class="kd"></span>The service</p><h2>{s['name']}</h2>{intro}{post}</div><aside class="svc-card" data-r><h3>{ic(s['icon'])} What’s included</h3><ul class="ticks">{inc}</ul><a class="btn call" href="tel:{TEL}">{ic('phone')} {PHONE}</a><a class="btn ghost" href="contact.html?service={s['slug']}">Free estimate</a><p class="svc-pay">Cash, check, Zelle or card</p></aside></div>{strip and f'<div class="wrap">{strip}</div>'}</section>
{season}{bas}{revs}{faqh}<section class="sec"><div class="wrap">{sec_h('On the route','Serving Putnam &amp; Flagler Counties')}<div class="towns">{chips}</div></div></section><section class="sec alt"><div class="wrap">{sec_h('More services','Pick another patch')}<div class="sibs">{sibs}</div></div></section>
{cta_band(s['cta'][0],s['cta'][1])}'''+footer()
