import html, json
from data import *
from assets import PHOTOS
SIZES=json.load(open('sizes.json'))
E=html.escape
def img(k,cls='',eager=False,sizes='(max-width:800px) 92vw, 46vw',alt=None,extra=''):
  ws,W,H=SIZES[k]
  ss=', '.join(f'assets/img/{k}-{w}.webp {w}w' for w in ws)
  a=E(alt if alt is not None else PHOTOS[k][1])
  ld='fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
  src=f'assets/img/{k}-{ws[min(1,len(ws)-1)]}.webp'
  return f'<img src="{src}" srcset="{ss}" sizes="{sizes}" width="{W}" height="{H}" alt="{a}" class="{cls}" {ld} {extra}>'
def isrc(k,i=1):
  ws=SIZES[k][0]; return f'assets/img/{k}-{ws[min(i,len(ws)-1)]}.webp'
ICON={
 'mower':'<path d="M3 16h13l2-5H6z"/><path d="M6 11L4 5H2"/><circle cx="6" cy="18" r="2"/><circle cx="15" cy="18" r="2"/><path d="M18 11h3v4h-3"/>',
 'trimmer':'<path d="M20 3L8 15"/><path d="M8 15l-3 3"/><circle cx="4.5" cy="18.5" r="2"/><path d="M2 21c1-1 2-1.4 3.5-1.5M7 21c-.4-1-.4-2 .2-3"/><path d="M14 8l2 2"/>',
 'edger':'<path d="M18 3l-6 11"/><circle cx="10" cy="17" r="4"/><path d="M10 13v8M6 17h8"/><path d="M3 21h18"/>',
 'blower':'<path d="M4 9h9a3 3 0 0 1 0 6H4z"/><path d="M13 12h8"/><path d="M17 8c1.5 1 2 2.5 2 4M17 16c1.5-1 2-2.5 2-4"/><path d="M7 9V6h4"/>',
 'mulch':'<path d="M3 18c3-2 6-3 9-3s6 1 9 3"/><path d="M3 21h18"/><path d="M12 15V8"/><path d="M12 10c-3 0-5-2-5-5 3 0 5 2 5 5zM12 9c0-3 2-5 5-5 0 3-2 5-5 5z"/>',
 'shears':'<circle cx="6" cy="18" r="2.5"/><circle cx="11" cy="20" r="2.5"/><path d="M7.5 16L19 4M10 18l10-9"/>',
 'sod':'<rect x="3" y="12" width="18" height="7" rx="1"/><path d="M5 12l1-4M8 12l.5-5M11 12l1-4M14 12l.5-5M17 12l1-4M19.5 12l.5-3"/>',
 'rake':'<path d="M12 2v13"/><path d="M5 15h14"/><path d="M6 15v5M9 15v5M12 15v5M15 15v5M18 15v5"/>',
 'spray':'<path d="M4 10h7v4H4z"/><path d="M11 11h4M11 13h4"/><path d="M7 14v6"/><path d="M17 9l4-2M17 12h4M17 15l4 2"/>',
 'gutter':'<path d="M3 6h18l-1 4H4z"/><path d="M17 10v8a2 2 0 0 1-2 2h-2"/><path d="M8 13c0 1.5-1 2-1 3a1 1 0 0 0 2 0c0-1-1-1.5-1-3z"/>',
 'leaf':'<path d="M5 19C4 9 10 4 20 4c0 10-5 16-15 15z"/><path d="M5 19c4-5 7-8 11-11"/>',
 'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'sprout':'<path d="M12 21v-9"/><path d="M12 12C12 8 9 6 5 6c0 4 3 6 7 6zM12 10c0-4 3-6 7-6 0 4-3 6-7 6z"/>',
 'tag':'<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
 'phone':'<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'pin':'<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'fb':'<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H7v4h3v8h4v-8h3l1-4h-4V8.5c0-.3.2-.5.5-.5z"/>',
 'home':'<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
 'building':'<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M8 7h2M14 7h2M8 11h2M14 11h2M8 15h2M14 15h2M11 21v-3h2v3"/>',
 'check':'<path d="M5 12.5l4.5 4.5L19 7"/>',
 'chev':'<path d="M6 9l6 6 6-6"/>',
 'cash':'<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/><path d="M6 9v6M18 9v6"/>',
 'cal':'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 'sun':'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 'snow':'<path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7"/><path d="M9 4l3 2 3-2M9 20l3-2 3 2"/>',
 'star':'<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 'arrow':'<path d="M5 12h14M13 6l6 6-6 6"/>',
 'menu':'<path d="M4 7h16M4 12h16M4 17h16"/>',
 'x':'<path d="M6 6l12 12M18 6L6 18"/>',
}
def ic(n,cls='ic'): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[n]}</svg>'
EMBLEM=open('brand/emblem.svg').read().replace('<svg ','<svg class="emb" aria-hidden="true" focusable="false" ',1)
def emblem(uid):
  return EMBLEM.replace('id="ssc"',f'id="ssc{uid}"').replace('url(#ssc)',f'url(#ssc{uid})')
SVC=SERVICES
NAV=[('index.html','Home'),('services.html','Services'),('residential.html','Residential'),('commercial.html','Commercial'),('gallery.html','Gallery'),('reviews.html','Reviews'),('service-areas.html','Areas'),('about.html','About'),('contact.html','Contact')]
def stars(r=5.0,cls='stars'):
  pct=r/5*100
  row=''.join(ic('star','st') for _ in range(5))
  return f'<span class="{cls}" role="img" aria-label="{r} out of 5 stars"><span class="st-b">{row}</span><span class="st-f" style="width:{pct:.0f}%">{row}</span></span>'
def head(title,desc,path,schema=None,og='assets/og.jpg'):
  url=BASE+('' if path=='index.html' else path)
  sc=''.join(f'<script type="application/ld+json">{json.dumps(s,ensure_ascii=False)}</script>' for s in (schema or []))
  return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}{og}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}{og}">
<meta name="theme-color" content="#0e2416"><link rel="icon" href="assets/favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="assets/emblem.svg"><link rel="apple-touch-icon" href="assets/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,500..800&family=Exo+2:wght@500;600;700&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css">{sc}</head>'''
def header(cur):
  dd=''.join(f'<a href="{s["slug"]}.html">{ic(s["icon"])}<span><b>{s["name"]}</b><small>{s["short"]}</small></span></a>' for s in SVC)
  ad_pt=''.join(f'<a href="service-areas/{a[0]}.html"><span><b>{a[1]}</b><small>{a[2]} County</small></span></a>' for a in AREAS if a[2]=='Putnam')
  ad_fl=''.join(f'<a href="service-areas/{a[0]}.html"><span><b>{a[1]}</b><small>{a[2]} County</small></span></a>' for a in AREAS if a[2]=='Flagler')
  links=''
  area_on=cur=='service-areas.html' or (cur or '').startswith('service-areas/')
  for f,n in NAV[1:]:
    on=' aria-current="page"' if (f==cur or (f=='service-areas.html' and area_on)) else ''
    if f=='services.html':
      links+=('<div class="nv-dd"><a href="services.html"'+on+'>Services</a>'+
        '<button class="dd-btn" aria-expanded="false" aria-controls="ddp" aria-label="Show services">'+ic('chev')+'</button>'+
        '<div class="dd-panel" id="ddp"><div class="dd-grid">'+dd+'</div>'+
        '<div class="dd-foot"><a href="services.html">All services</a><a href="faq.html">FAQ</a><a href="tips.html">Lawn tips</a></div></div></div>')
    elif f=='service-areas.html':
      links+=('<div class="nv-dd areas"><a href="service-areas.html"'+on+'>Areas</a>'+
        '<button class="dd-btn" aria-expanded="false" aria-controls="dda" aria-label="Show service areas">'+ic('chev')+'</button>'+
        '<div class="dd-panel slim" id="dda"><div class="dd-cols"><div><p class="dd-h">Putnam County</p>'+ad_pt+'</div>'+
        '<div><p class="dd-h">Flagler County</p>'+ad_fl+'</div></div>'+
        '<div class="dd-foot"><a href="service-areas.html">All service areas</a><a href="contact.html">Free estimate</a></div></div></div>')
    elif f=='contact.html': continue
    else: links+=f'<a href="{f}"{on}>{n}</a>'
  macc=''.join(f'<a href="{s["slug"]}.html">{s["name"]}</a>' for s in SVC)
  marea=''.join(f'<a href="service-areas/{a[0]}.html">{a[1]}</a>' for a in AREAS)
  mrest=''.join(f'<a href="{f}">{n}</a>' for f,n in NAV[2:] if f!='service-areas.html')
  mlinks=('<a href="index.html">Home</a><button class="acc" aria-expanded="false">Services '+ic('chev')+'</button>'+
    '<div class="acc-p" hidden><a href="services.html">All services</a>'+macc+'</div>'+
    '<button class="acc" aria-expanded="false">Service areas '+ic('chev')+'</button>'+
    '<div class="acc-p" hidden><a href="service-areas.html">All service areas</a>'+marea+'</div>'+mrest+
    '<a href="faq.html">FAQ</a><a href="tips.html">Lawn tips</a>')
  return f'''<body><a class="skip" href="#main">Skip to content</a>
<div class="mowbar" aria-hidden="true"><div class="mb-cut"></div><div class="mb-mower">{ic('mower')}</div></div>
<header class="hdr"><div class="hdr-in"><a class="brand" href="index.html" aria-label="{NAME} home">{emblem('h')}<span class="bw"><b>Simple Solutions</b><small>Lawn Maintenance, Inc.</small></span></a>
<nav class="nv" aria-label="Main">{links}</nav>
<div class="hdr-cta"><a class="btn ghost lt sm hide-m" href="contact.html">Free estimate</a><a class="btn call sm" href="tel:{TEL}">{ic('phone')}<span>{PHONE}</span></a><button class="burger" aria-expanded="false" aria-controls="mnav" aria-label="Open menu">{ic('menu')}</button></div></div>
<div class="mnav" id="mnav" hidden><nav aria-label="Mobile">{mlinks}</nav><div class="mnav-cta"><a class="btn call" href="tel:{TEL}">{ic('phone')} Call John {PHONE}</a><a class="btn ghost" href="tel:{TEL2}">{ic('phone')} Call Joanna {PHONE2}</a></div></div></header>
<main id="main">'''
def blades(cls='blades'):
  # grass edge divider
  import random
  r=random.Random(7); d=''
  x=0
  while x<1440:
    w=r.randint(10,22); h=r.randint(18,46); lean=r.randint(-8,8)
    d+=f'M{x} 60 Q{x+w*0.3+lean} {60-h*0.6} {x+w/2+lean} {60-h} Q{x+w*0.7+lean} {60-h*0.6} {x+w} 60 Z '
    x+=w*0.62
  return f'<svg class="{cls}" viewBox="0 0 1440 60" preserveAspectRatio="none" aria-hidden="true"><path d="{d}"/></svg>'
BLADES=blades()
def sec_h(kicker,title,sub='',cls=''):
  s=f'<p class="sub">{sub}</p>' if sub else ''
  return f'<div class="sh {cls}" data-r><p class="kick"><span class="kd"></span>{kicker}</p><h2>{title}</h2>{s}</div>'
def hanger(name,src,when,text,i=0,short=False):
  t=text if not short or len(text)<260 else text[:text.rfind(' ',0,250)]+'…'
  return f'''<figure class="hanger" style="--rt:{[-1.6,1.2,-0.6,1.8,-1.2,0.8][i%6]}deg"><div class="hg-hole" aria-hidden="true"></div><p class="hg-k">{ 'Left on the door' if src=='Google' else 'Neighbor note'}</p>{stars(5.0,'stars sm') if src=='Google' else '<span class="rec">'+ic('check')+' Recommends</span>'}
<blockquote class="rq"><p>{E(t)}</p></blockquote><figcaption><b>{E(name)}</b><span>{src} review · {when}</span></figcaption></figure>'''
def odo(val,label,sr=None):
  cols=''
  for ch in val:
    if ch.isdigit(): cols+=f'<span class="od-c" data-d="{ch}"><span class="od-s">0123456789</span></span>'
    else: cols+=f'<span class="od-x">{E(ch)}</span>'
  return f'<div class="odo" data-r><div class="od-win" aria-hidden="true">{cols}</div><span class="sr">{E(sr or val)}</span><p>{label}</p></div>'
def ba(key,i=0):
  b,a=(key+'-b',key+'-a') if key!='ba-dock' else ('s-dock1','s-dock2')
  t,s=BA[key]
  return f'''<figure class="ba" data-ba><div class="ba-f">{img(b,'ba-i ba-b',sizes='(max-width:800px) 92vw, 600px')}<div class="ba-ac">{img(a,'ba-i ba-a',sizes='(max-width:800px) 92vw, 600px')}</div>
<div class="ba-line" aria-hidden="true"><span class="ba-mw">{ic('mower')}</span></div><span class="ba-lb l">Before</span><span class="ba-lb r">After</span>
<input class="ba-r" type="range" min="0" max="100" value="50" aria-label="Before and after: {E(t)}. Drag to compare."></div><figcaption><b>{E(t)}</b> · {E(s)}</figcaption></figure>'''
def sign(slides,label='STANDARD SERVICE INCLUDES',lines=('Edging · Mowing · Weed Eating &amp; Blowing',),plate=None,cls='',eager=True):
  sl=''
  for i,(k,cap) in enumerate(slides):
    sl+=f'<div class="sg-sl{" on" if i==0 else ""}" data-cap="{E(cap)}">{img(k,"",eager=(eager and i==0),sizes="(max-width:900px) 92vw, 640px")}</div>'
  ctr=f'<div class="sg-ctl"><button class="sg-prev" aria-label="Previous photo">‹</button><span class="sg-cap" aria-live="polite">{E(slides[0][1])}</span><button class="sg-next" aria-label="Next photo">›</button></div>' if len(slides)>1 else f'<div class="sg-ctl one"><span class="sg-cap">{E(slides[0][1])}</span></div>'
  ln=''.join(f'<span>{l}</span>' for l in lines)
  pl=f'<div class="sg-plate">{plate}</div>' if plate else ''
  return f'''<div class="trailer {cls}" role="region" aria-roledescription="carousel" aria-label="Job photos"><div class="tr-mesh" aria-hidden="true"></div><div class="tr-rail t" aria-hidden="true"></div>
<div class="sg"><div class="sg-win">{sl}<div class="sg-wipe" aria-hidden="true"></div></div>{ctr}<div class="sg-foot"><b>{label}</b>{ln}</div>{pl}</div><div class="tr-rail b" aria-hidden="true"></div></div>'''
def phero(kicker,h1,lead,photo,plate,cap=None,crumbs=None,cta=True,extra='',est='contact.html'):
  cr=''
  if crumbs:
    cr='<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a>'+''.join(f'<span>/</span><a href="{u}">{E(n)}</a>' if u else f'<span>/</span><span aria-current="page">{E(n)}</span>' for n,u in crumbs)+'</nav>'
  c=f'<div class="ctas"><a class="btn call" href="tel:{TEL}">{ic("phone")} Call {PHONE}</a><a class="btn ghost lt" href="{est}">Get a free estimate</a></div>' if cta else ''
  slides=photo if isinstance(photo,list) else [(photo,cap or PHOTOS[photo][1])]
  return f'''<section class="phero"><div class="stripes-bg" aria-hidden="true"></div><div class="wrap ph-g"><div class="ph-tx">{cr}<p class="kick lt"><span class="kd"></span>{kicker}</p><h1>{h1}</h1><p class="lead">{lead}</p>{c}{extra}</div>
<div class="ph-prop">{sign(slides,label=plate,lines=(),cls='mini')}</div></div>{BLADES}</section>'''
def cta_band(title,sub,word='FRESH CUT'):
  return f'''<section class="ctab"><div class="ctab-word" aria-hidden="true">{word}</div><div class="stripes-bg" aria-hidden="true"></div><div class="wrap ctab-in" data-r><p class="kick lt"><span class="kd"></span>The solution is simple</p><h2>{title}</h2><p>{sub}</p>
<div class="ctas"><a class="btn call xl" href="tel:{TEL}">{ic('phone')} Call John · {PHONE}</a><a class="btn ghost lt xl" href="tel:{TEL2}">Call Joanna · {PHONE2}</a></div><p class="ctab-s">Free estimates · Mon–Fri 8–5 · Sat 8–12</p></div></section>'''
def footer():
  svc=''.join(f'<li><a href="{s["slug"]}.html">{s["name"]}</a></li>' for s in SVC)
  areas='<li><a href="service-areas.html">All service areas</a></li>'+''.join(f'<li><a href="service-areas/{a[0]}.html">{a[1]}</a></li>' for a in AREAS)
  pages=''.join(f'<li><a href="{f}">{n}</a></li>' for f,n in [('index.html','Home'),('residential.html','Residential'),('commercial.html','Commercial'),('gallery.html','Gallery'),('reviews.html','Reviews'),('about.html','About'),('faq.html','FAQ'),('tips.html','Lawn tips'),('contact.html','Contact')])
  hrs=''.join(f'<li><span>{d[:3]}</span><span>{h}</span></li>' for d,h in HOURS)
  return f'''</main><footer class="ftr">{BLADES.replace('class="blades"','class="blades ft"')}<div class="wrap ft-g">
<div class="ft-b"><a class="brand lg" href="index.html">{emblem('f')}<span class="bw"><b>Simple Solutions</b><small>Lawn Maintenance, Inc.</small></span></a><p>A family-owned company providing reliable, quality lawn services in Putnam and Flagler Counties for over 10 years.</p>
<p class="ft-c"><a href="tel:{TEL}">{ic('phone')} {PHONE} · John</a><a href="tel:{TEL2}">{ic('phone')} {PHONE2} · Joanna</a><a href="mailto:{EMAIL}">{ic('mail')} {EMAIL}</a><span>{ic('pin')} Mailing: {', '.join(MAIL_ADDR)}</span></p>
<p class="ft-s"><a href="{FB}" rel="noopener" target="_blank">{ic('fb')} Facebook</a><a href="{GMAPS}" rel="noopener" target="_blank">{ic('star')} Google reviews</a></p></div>
<div><h3>Services</h3><ul>{svc}</ul></div><div><h3>Service areas</h3><ul class="ft-areas">{areas}</ul></div><div><h3>Pages</h3><ul>{pages}</ul><h3>Hours</h3><ul class="ft-h">{hrs}</ul><p class="status" data-status><span class="dot"></span><span class="st-t">Office hours</span></p></div></div>
<div class="wrap ft-bot"><p>© 2026 {LEGAL} · Serving Putnam &amp; Flagler Counties, Florida</p><p class="egg-hint">psst… type <kbd>m</kbd><kbd>o</kbd><kbd>w</kbd></p></div></footer>
<div class="mbar"><a class="btn call" href="tel:{TEL}">{ic('phone')} Call</a><a class="btn ghost lt" href="contact.html">Free estimate</a></div>
<div class="demo" role="note">Design preview by <b>RGWebD</b><button aria-label="Dismiss preview note">×</button></div>
<script src="assets/script.js" defer></script></body></html>'''
def biz_schema():
  return {"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","additionalType":"https://en.wikipedia.org/wiki/Lawn_care","@id":BASE+"#business","name":LEGAL,"alternateName":NAME,"url":BASE,"telephone":PHONE,"email":EMAIL,"image":BASE+"assets/og.jpg","logo":BASE+"assets/icon-512.png",
   "address":{"@type":"PostalAddress","postOfficeBoxNumber":"581","addressLocality":"Satsuma","addressRegion":"FL","postalCode":"32189","addressCountry":"US"},
   "areaServed":[{"@type":"AdministrativeArea","name":"Putnam County, FL"},{"@type":"AdministrativeArea","name":"Flagler County, FL"}]+[{"@type":"City","name":f"{t}, FL"} for t in PUTNAM+FLAGLER],
   "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"08:00","closes":"12:00"}],
   "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":RCOUNT,"bestRating":"5"},
   "founder":[{"@type":"Person","name":"John Scarlett","jobTitle":"Owner/Operator"},{"@type":"Person","name":"Joanna Scarlett","jobTitle":"Office Manager"}],
   "foundingDate":"2013","paymentAccepted":"Cash, Check, Zelle, Debit/Credit Card","sameAs":[FB,GMAPS],
   "makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s['name'],"url":BASE+s['slug']+'.html'}} for s in SVC]}
def crumbs_schema(items):
  return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate([('Home','')]+items)]}
def faq_schema(qs):
  return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qs]}
def faq_list(qs):
  return '<div class="faqs">'+''.join(f'<details class="fq" data-r><summary><span>{E(q)}</span>{ic("chev")}</summary><div class="fq-a"><p>{E(a)}</p></div></details>' for q,a in qs)+'</div>'
