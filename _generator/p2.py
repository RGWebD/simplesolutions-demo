from p1 import *
def residential():
  sch=[biz_schema(),crumbs_schema([('Residential','residential.html')])]
  items=''.join(f'<a class="rs-i" href="{s["slug"]}.html" data-r>{ic(s["icon"])}<b>{s["name"]}</b><span>{s["short"]}</span></a>' for s in SVC)
  col=''.join(f'<figure class="col-i c{i}" data-r style="--r:{[-2,1.5,-1,2][i]}deg">{img(k,sizes="(max-width:700px) 45vw, 300px")}</figure>' for i,k in enumerate(['s-front','fb-lawn37','s-mulch-trop','fb-bed123']))
  revs=''.join(hanger(*REVD[n],i=i) for i,n in enumerate(['Dea Hughes Jacobi','Louise Keeler','June bryan']))
  return head(f'Residential Lawn Care & Property Maintenance | {NAME}','Dedicated lawn care and property maintenance for Northeast Florida homeowners in Putnam and Flagler Counties: mowing, beds, sod, hedges, cleanups, pressure washing, dock and fence staining.','residential.html',sch)+header('residential.html')+phero('Dedicated service for Northeast Florida homeowners','Residential lawn care &amp; property maintenance','Your home is your sanctuary, and your yard is its first impression.',[('fb-lawn13','Front lawn · weekly service'),('fb-flagstone','Riverfront · beds &amp; path'.replace('&amp;','&'))],'RESIDENTIAL',crumbs=[('Residential',None)])+f'''
<section class="sec"><div class="wrap col-g"><div data-r><p class="kick"><span class="kd"></span>For homeowners</p><h2>We handle the hard work</h2><p>Your home is your sanctuary, and your yard is its first impression. At Simple Solutions Lawn Maintenance, Inc., we specialize in providing residential property owners with the reliable, high-quality care they deserve. We understand that your time is valuable, which is why we handle the hard work of outdoor upkeep so you can simply enjoy your home.</p><p>Whether you are looking for a perfectly manicured lawn, a seasonal property refresh, or specialized maintenance for your dock and fence, we provide the “simple solution” tailored to your home’s needs.</p>
<p class="note-k">{ic('check')} You don’t need to be home. Leave the gate unlocked and pets safely inside, and we’ll take care of it while you’re at work or running errands.</p></div><div class="collage">{col}</div></div></section>
<section class="sec alt"><div class="wrap">{sec_h('For your home','Residential services')}<div class="rs-g">{items}</div></div></section>
<section class="sec doors"><div class="wrap">{sec_h('Left on the door','Homeowners say')}<div class="hangers">{revs}</div></div></section>
{cta_band('Want your weekends back?','If you’d rather spend your weekends enjoying your yard instead of working in it, let the family team at Simple Solutions take it off your plate.')}'''+footer()
def commercial():
  qs=[(q,FAQD[q]) for q in ['Do you provide commercial services for businesses or HOAs?','What forms of payment do you accept?']]
  sch=[biz_schema(),crumbs_schema([('Commercial','commercial.html')]),faq_schema(qs)]
  types=''.join(f'<li data-r>{ic(c)}<b>{t}</b></li>' for t,c in [('Retail centers','tag'),('Office complexes','building'),('Homeowners associations (HOAs)','home'),('Industrial properties','cash')])
  svcs=''.join(f'<li>{ic("check")}<a href="{s["slug"]}.html">{s["name"]}</a></li>' for s in SVC)
  return head(f'Commercial Lawn & Property Management | {NAME}','Reliable commercial lawn and property maintenance for retail centers, office complexes, HOAs and industrial properties across Putnam and Flagler Counties, FL.','commercial.html',sch)+header('commercial.html')+phero('Professional maintenance solutions for Florida businesses','Commercial lawn &amp; property management','A clean, well-manicured landscape signals professionalism and attention to detail.',[('s-comm1','Office building · lawn &amp; beds'.replace('&amp;','&')),('s-comm2','Commercial beds · fresh mulch')],'COMMERCIAL',crumbs=[('Commercial',None)])+f'''
<section class="sec"><div class="wrap svc-g"><div class="svc-tx" data-r><p class="kick"><span class="kd"></span>First impressions</p><h2>Your exterior is your first chance to impress a client</h2><p>At Simple Solutions Lawn Maintenance, Inc., we understand that the exterior of your business is your first opportunity to impress a client. A clean, well-manicured landscape signals professionalism and attention to detail. We provide reliable, high-standard property maintenance for commercial clients across Northeast Florida, ensuring your business environment remains pristine and welcoming year-round.</p><p>We specialize in serving retail centers, office complexes, homeowners associations (HOAs), and industrial properties with the consistency that local business owners expect.</p><ul class="ctypes">{types}</ul></div>
<aside class="svc-card" data-r><h3>{ic('building')} Commercial services</h3><ul class="ticks">{svcs}</ul><a class="btn call" href="tel:{TEL}">{ic('phone')} {PHONE}</a><a class="btn ghost" href="contact.html?type=commercial">Request a bid</a></aside></div></section>
<section class="sec alt"><div class="wrap narrow">{sec_h('Questions','For property managers')}{faq_list(qs)}</div></section>
{cta_band('Managing a property that needs to look sharp?','Consistent, reliable service your tenants and customers will notice.')}'''+footer()
def gallery():
  from assets import PHOTOS
  sch=[biz_schema(),crumbs_schema([('Gallery','gallery.html')])]
  chips='<button class="chip on" data-f="all" aria-pressed="true">All</button>'+''.join(f'<button class="chip" data-f="{c}" aria-pressed="false">{n}</button>' for c,n in GCATS)
  items=''
  n=0
  for k,(src,alt,cat) in PHOTOS.items():
    if cat=='pair' or k in ('s-dock1','s-dock2','fb-river','fountain'): continue
    n+=1
    items+=f'<button class="gi" data-cat="{cat}" data-full="{isrc(k,2)}" data-alt="{E(alt)}">{img(k,sizes="(max-width:700px) 46vw, 300px")}</button>'
  bas=''.join(ba(k) for k in BA)
  return head(f'Gallery: Lawns, Beds, Hedges & Cleanups | {NAME}',f'{n} real job photos from Simple Solutions Lawn Maintenance: mowed lawns, mulch and rock beds, hedge trimming, sod, cleanups, pressure washing and dock staining in Putnam and Flagler Counties, FL.','gallery.html',sch)+header('gallery.html')+phero('The yard book','Gallery','Real yards we take care of across Putnam and Flagler Counties. Tap any photo to see it big.',[('fb-river','Riverfront lawn · fresh cut'),('fountain','Fountain circle · hedges &amp; lawn'.replace('&amp;','&'))],'PHOTO GALLERY',crumbs=[('Gallery',None)],cta=False)+f'''
<section class="sec dark mowline"><div class="stripes-bg" aria-hidden="true"></div><div class="wrap">{sec_h('Mow the line','Before &amp; after','Drag the mower across each photo. Same job, same day.','lt')}<div class="ba-g">{bas}</div></div></section>
<section class="sec"><div class="wrap">{sec_h('The yard book',f'{n} photos from the route')}<div class="chips" role="toolbar" aria-label="Filter photos">{chips}</div><div class="gal">{items}</div></div></section>
<div class="tlb" hidden role="dialog" aria-modal="true" aria-label="Photo viewer"><button class="tlb-x" aria-label="Close">{ic('x')}</button><button class="tlb-p" aria-label="Previous">‹</button><figure><img alt=""><figcaption></figcaption></figure><button class="tlb-n" aria-label="Next">›</button></div>
{cta_band('Want your yard in the book?','Free estimates for homes and businesses across Putnam and Flagler Counties.')}'''+footer()
def reviews():
  rs=[r for r in REVIEWS]
  sch=[biz_schema(),crumbs_schema([('Reviews','reviews.html')]),{"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","@id":BASE+"#business","name":LEGAL,"review":[{"@type":"Review","author":{"@type":"Person","name":r[0]},"reviewBody":r[3],"reviewRating":{"@type":"Rating","ratingValue":5,"bestRating":5},"publisher":{"@type":"Organization","name":"Google"}} for r in rs if r[1]=='Google']}]
  g=''.join(hanger(*r,i=i) for i,r in enumerate([r for r in rs if r[1]=='Google']))
  f=''.join(hanger(*r,i=i+2) for i,r in enumerate([r for r in rs if r[1]=='Facebook']))
  topics=''.join(f'<li>{t}</li>' for t in ['Shrubbery care','Trimming','Timely completion','Reasonable rates'])
  return head(f'Reviews: 5.0 Stars on Google | {NAME}',f'{NAME} is rated {RATING} stars across {RCOUNT} Google reviews and 100% recommended on Facebook. Read what customers in Putnam and Flagler Counties say.','reviews.html',sch)+header('reviews.html')+f'''
<section class="phero rv-hero"><div class="stripes-bg" aria-hidden="true"></div><div class="wrap rv-g"><div class="ph-tx"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span aria-current="page">Reviews</span></nav><p class="kick lt"><span class="kd"></span>Left on the door</p><h1>Reviews</h1><p class="lead">Customers keep saying the same things: they show up when they say they will, the work is consistent, and the price is fair.</p>
<div class="ctas"><a class="btn call" href="{GMAPS}" target="_blank" rel="noopener">{ic('star')} See us on Google</a><a class="btn ghost lt" href="{FB}" target="_blank" rel="noopener">{ic('fb')} Facebook</a></div></div>
<div class="score" data-r><div class="sc-big">{odo('5.0','','5.0 out of 5')}</div>{stars(5.0)}<p><b>{RCOUNT} Google reviews</b></p><p class="sc-fb">100% recommend on Facebook</p><ul class="topics" aria-label="What reviewers mention">{topics}</ul></div></div>{BLADES}</section>
<section class="sec doors"><div class="wrap">{sec_h('Google','From Google reviews')}<div class="hangers wall">{g}</div></div></section>
<section class="sec doors alt"><div class="wrap">{sec_h('Facebook','Facebook recommendations')}<div class="hangers wall">{f}</div></div></section>
{cta_band('See why neighbors keep their number handy','Call for a free estimate and get on the route.')}'''+footer()
def proj(lat,lng): return ((lng+81.98)/0.92*1000,(29.80-lat)/0.46*600)
def area_map():
  pins=''
  for i,(t,(la,ln)) in enumerate(TOWNS.items()):
    x,y=proj(la,ln); cty='fl' if t in FLAGLER else 'pt'
    anchor='end' if t in ('Satsuma','Welaka','Palatka') else 'start'
    dx=-14 if anchor=='end' else 14
    pins+=f'<g class="pin {cty}" style="--i:{i}"><circle class="pr" cx="{x:.0f}" cy="{y:.0f}" r="18"/><circle class="pc" cx="{x:.0f}" cy="{y:.0f}" r="7"/><text x="{x+dx:.0f}" y="{y+5:.0f}" text-anchor="{anchor}">{t}</text></g>'
  river=[(29.33,-81.62),(29.40,-81.64),(29.47,-81.675),(29.53,-81.668),(29.58,-81.66),(29.63,-81.64),(29.66,-81.615),(29.72,-81.60),(29.80,-81.58)]
  rp='M'+' L'.join(f'{proj(a,b)[0]:.0f} {proj(a,b)[1]:.0f}' for a,b in river)
  lake=[(29.42,-81.505),(29.47,-81.49),(29.53,-81.47),(29.58,-81.46),(29.60,-81.47),(29.55,-81.49),(29.49,-81.51),(29.43,-81.52)]
  lp='M'+' L'.join(f'{proj(a,b)[0]:.0f} {proj(a,b)[1]:.0f}' for a,b in lake)+'Z'
  coast=[(29.80,-81.26),(29.70,-81.22),(29.60,-81.18),(29.50,-81.14),(29.40,-81.11),(29.33,-81.09)]
  cp='M'+' L'.join(f'{proj(a,b)[0]:.0f} {proj(a,b)[1]:.0f}' for a,b in coast)+' L1000 600 L1000 0Z'
  cx,_=proj(29.5,-81.44)
  return f'''<figure class="amap" data-r><svg viewBox="0 0 1000 600" role="img" aria-label="Stylized map of the Simple Solutions service area in Putnam and Flagler Counties, Florida, with {len(TOWNS)} towns marked"><defs><pattern id="mstripe" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(-20)"><rect width="20" height="40" fill="rgba(255,255,255,.035)"/></pattern></defs>
<rect width="1000" height="600" fill="url(#mstripe)"/><path class="ocean" d="{cp}"/><text class="lbl-o" x="945" y="560">Atlantic</text><path class="river" d="{rp}"/><path class="lake" d="{lp}"/><text class="lbl-r" x="{proj(29.42,-81.70)[0]:.0f}" y="{proj(29.42,-81.70)[1]:.0f}">St. Johns River</text>
<line class="cline" x1="{cx:.0f}" y1="20" x2="{cx:.0f}" y2="580"/><text class="lbl-c" x="{cx-20:.0f}" y="44" text-anchor="end">PUTNAM COUNTY</text><text class="lbl-c" x="{cx+20:.0f}" y="44">FLAGLER COUNTY</text>{pins}</svg><figcaption>Stylized map · approximate positions, not to scale</figcaption></figure>'''
def areas():
  sch=[biz_schema(),crumbs_schema([('Service areas','service-areas.html')])]
  pt=''.join(f'<li>{ic("pin")}<b>Lawn services in {t}, FL</b></li>' for t in PUTNAM)
  fl=''.join(f'<li>{ic("pin")}<b>Lawn services in {t}, FL</b></li>' for t in FLAGLER)+f'<li>{ic("pin")}<b>Lawn services across Flagler County, FL</b></li>'
  return head(f'Service Areas: Putnam & Flagler Counties, FL | {NAME}','Lawn care and property maintenance in Satsuma, Welaka, Palatka, East Palatka, Crescent City, Pomona Park, Interlachen, Florahome, Palm Coast, Bunnell and across Putnam and Flagler Counties, FL.','service-areas.html',sch)+header('service-areas.html')+phero('On the route','Service areas','Reliable property maintenance across Northeast Florida.',[('fb-dock-lawn','Riverfront lawn · on the route'),('s-lawn35','Lakefront lawn · weekly service')],'SERVICE AREAS',crumbs=[('Service areas',None)])+f'''
<section class="sec dark"><div class="stripes-bg" aria-hidden="true"></div><div class="wrap">{sec_h('Where we mow','Putnam &amp; Flagler Counties','We are proud to be a staple in the Putnam County community, providing reliable maintenance for properties of all sizes. We also serve Flagler County.','lt')}{area_map()}</div></section>
<section class="sec"><div class="wrap ar-g"><div data-r><h2>Putnam County</h2><ul class="arl">{pt}</ul></div><div data-r><h2>Flagler County</h2><ul class="arl">{fl}</ul></div></div><div class="wrap narrow"><p class="ar-note" data-r>Not sure if you’re on the route? Call John at <a href="tel:{TEL}">{PHONE}</a> or Joanna at <a href="tel:{TEL2}">{PHONE2}</a>.</p></div></section>
{cta_band('In Putnam or Flagler County?','We serve residential and commercial properties throughout both counties.')}'''+footer()
