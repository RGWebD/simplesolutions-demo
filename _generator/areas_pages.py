from p1 import *
def proj(lat,lng): return ((lng+81.98)/0.92*1000,(29.80-lat)/0.46*600)
def area_map(current=None):
  pins=''
  for i,(t,(la,ln)) in enumerate(TOWNS.items()):
    x,y=proj(la,ln); cty='fl' if t in FLAGLER else 'pt'
    slug=area_slug(t)
    on=' on' if current in (t, slug) or (current in ('putnam-county','Putnam County') and t in PUTNAM) or (current in ('flagler-county','Flagler County') and t in FLAGLER) else ''
    anchor='end' if t in ('Satsuma','Welaka','Palatka') else 'start'
    dx=-14 if anchor=='end' else 14
    pins+=f'<a href="service-areas/{slug}.html"><g class="pin {cty}{on}" style="--i:{i}"><circle class="pr" cx="{x:.0f}" cy="{y:.0f}" r="18"/><circle class="pc" cx="{x:.0f}" cy="{y:.0f}" r="7"/><text x="{x+dx:.0f}" y="{y+5:.0f}" text-anchor="{anchor}">{t}</text></g></a>'
  river=[(29.33,-81.62),(29.40,-81.64),(29.47,-81.675),(29.53,-81.668),(29.58,-81.66),(29.63,-81.64),(29.66,-81.615),(29.72,-81.60),(29.80,-81.58)]
  rp='M'+' L'.join(f'{proj(a,b)[0]:.0f} {proj(a,b)[1]:.0f}' for a,b in river)
  lake=[(29.42,-81.505),(29.47,-81.49),(29.53,-81.47),(29.58,-81.46),(29.60,-81.47),(29.55,-81.49),(29.49,-81.51),(29.43,-81.52)]
  lp='M'+' L'.join(f'{proj(a,b)[0]:.0f} {proj(a,b)[1]:.0f}' for a,b in lake)+'Z'
  coast=[(29.80,-81.26),(29.70,-81.22),(29.60,-81.18),(29.50,-81.14),(29.40,-81.11),(29.33,-81.09)]
  cp='M'+' L'.join(f'{proj(a,b)[0]:.0f} {proj(a,b)[1]:.0f}' for a,b in coast)+' L1000 600 L1000 0Z'
  cx,_=proj(29.5,-81.44)
  cap='Stylized map · approximate positions, not to scale. Every pin links to that town\'s page.'
  svg=('<figure class="amap" data-r><svg viewBox="0 0 1000 600" role="img" aria-label="Stylized map of the Simple Solutions service area in Putnam and Flagler Counties, Florida, with '+str(len(TOWNS))+' towns marked">')
  svg+=('<defs><pattern id="mstripe" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(-20)"><rect width="20" height="40" fill="rgba(255,255,255,.035)"/></pattern></defs>')
  svg+=f'<rect width="1000" height="600" fill="url(#mstripe)"/><path class="ocean" d="{cp}"/><text class="lbl-o" x="945" y="560">Atlantic</text><path class="river" d="{rp}"/><path class="lake" d="{lp}"/>'
  svg+=f'<text class="lbl-r" x="{proj(29.42,-81.70)[0]:.0f}" y="{proj(29.42,-81.70)[1]:.0f}">St. Johns River</text>'
  svg+=f'<line class="cline" x1="{cx:.0f}" y1="20" x2="{cx:.0f}" y2="580"/>'
  svg+=f'<a href="service-areas/putnam-county.html"><text class="lbl-c" x="{cx-20:.0f}" y="44" text-anchor="end">PUTNAM COUNTY</text></a>'
  svg+=f'<a href="service-areas/flagler-county.html"><text class="lbl-c" x="{cx+20:.0f}" y="44">FLAGLER COUNTY</text></a>'
  svg+=pins+'</svg><figcaption>'+cap+'</figcaption></figure>'
  return svg
def town_cards(county=None, current=None):
  out=''
  for slug,name,cty,kind,photos,nearby,lead,paras in AREAS:
    if county is not None and cty!=county: continue
    if slug==current: continue
    kicker='County route' if kind=='county' else f'{cty} County'
    out+=f'<a class="tcard" href="service-areas/{slug}.html" data-r><span class="tc-k">{ic("pin")}{kicker}</span><b>{name}</b><span>Lawn services in {name}, FL</span></a>'
  return out
def areas():
  sch=[biz_schema(),crumbs_schema([('Service areas','service-areas.html')])]
  pt=town_cards('Putnam'); fl=town_cards('Flagler')
  h=head(f'Service Areas: Putnam & Flagler Counties, FL | {NAME}','Lawn care and property maintenance in Satsuma, Welaka, Palatka, East Palatka, Crescent City, Pomona Park, Interlachen, Florahome, Palm Coast, Bunnell and across Putnam and Flagler Counties, FL.','service-areas.html',sch)
  h+=header('service-areas.html')
  h+=phero('On the route','Service areas','Reliable property maintenance across Northeast Florida.',[('fb-dock-lawn','Riverfront lawn · on the route'),('s-lawn35','Lakefront lawn · weekly service')],'SERVICE AREAS',crumbs=[('Service areas',None)])
  h+='<section class="sec dark"><div class="stripes-bg" aria-hidden="true"></div><div class="wrap">'
  h+=sec_h('Where we mow','Putnam &amp; Flagler Counties','We are proud to be a staple in the Putnam County community, providing reliable maintenance for properties of all sizes. We also serve Flagler County.','lt')
  h+=area_map()+'</div></section>'
  h+='<section class="sec"><div class="wrap ar-g"><div><h2>Putnam County</h2><p class="ar-intro">We are proud to be a staple in the Putnam County community, providing reliable maintenance for properties of all sizes.</p><div class="tc-g">'+pt+'</div></div>'
  h+='<div><h2>Flagler County</h2><p class="ar-intro">We also serve Flagler County.</p><div class="tc-g">'+fl+'</div></div></div>'
  h+=f'<div class="wrap narrow"><p class="ar-note" data-r>Not sure if you\'re on the route? Call John at <a href="tel:{TEL}">{PHONE}</a> or Joanna at <a href="tel:{TEL2}">{PHONE2}</a>.</p></div></section>'
  h+=cta_band('In Putnam or Flagler County?','We serve residential and commercial properties throughout both counties. Ask for a free estimate.')
  return h+footer()
def area_page(a):
  slug,name,cty,kind,photos,nearby,lead,paras=a
  path=f'service-areas/{slug}.html'
  title=f'Lawn Services in {name}, FL | {NAME}'
  desc=lead+' Standard mowing, beds, hedges, sod, cleanups, pressure washing and gutter cleaning. Free estimates: (386) 559-1174.'
  area_obj={'@type':'AdministrativeArea' if kind=='county' else 'City','name':f'{name}, FL'}
  sch=[biz_schema(),crumbs_schema([('Service areas','service-areas.html'),(name,path)]),
       {'@context':'https://schema.org','@type':'Service','name':f'Lawn services in {name}, FL','serviceType':'Lawn care','description':lead,'provider':{'@id':BASE+'#business'},'areaServed':area_obj,'url':BASE+path,'hasOfferCatalog':{'@type':'OfferCatalog','name':'Property services','itemListElement':[{'@type':'Offer','itemOffered':{'@type':'Service','name':s['name'],'url':BASE+s['slug']+'.html'}} for s in SVC]}},
       faq_schema([FAQ[0],FAQ[5]])]
  est=f'contact.html?town={name}'
  h1=f'Lawn services in {name}, FL'
  paras_h=''.join(f'<p>{E(x)}</p>' for x in paras)
  svcs=''.join(f'<a class="rs-i" href="{s["slug"]}.html" data-r>{ic(s["icon"])}<b>{s["name"]}</b><span>{s["short"]}</span></a>' for s in SVC)
  near=''.join(f'<a class="tcard sm" href="service-areas/{n}.html"><span class="tc-k">{ic("pin")}{AREAD[n][2]} County</span><b>{AREAD[n][1]}</b><span>Lawn services in {AREAD[n][1]}, FL</span></a>' for n in nearby)
  thumbs=''.join(f'<figure class="col-i" data-r>{img(k,sizes="(max-width:700px) 45vw, 280px")}<figcaption>{E(c)}</figcaption></figure>' for k,c in photos[1:])
  qs=[FAQ[0],FAQ[5]]
  h=head(title,desc,path,sch,og=isrc(photos[0][0],1))+header(path)
  h+=phero(f'{cty} County, Florida',h1,lead,[photos[0]],'ON THE ROUTE',crumbs=[('Service areas','service-areas.html'),(name,None)],est=est)
  h+='<section class="sec"><div class="wrap col-g"><div class="area-tx" data-r><p class="kick"><span class="kd"></span>'+cty+' County</p><h2>'+h1+'</h2>'+paras_h
  h+=f'<div class="ctas"><a class="btn call" href="tel:{TEL}">{ic("phone")} Call {PHONE}</a><a class="btn ghost" href="{est}">Get a free estimate</a></div></div><div class="collage area-col">'+thumbs+'</div></div></section>'
  h+='<section class="sec dark"><div class="stripes-bg" aria-hidden="true"></div><div class="wrap">'+sec_h('On the map',name,'Stylized map · approximate positions, not to scale.','lt')+area_map(slug)+'</div></section>'
  h+='<section class="sec"><div class="wrap">'+sec_h('What we do here','Services in '+name,'The same residential and commercial property services we provide throughout Putnam and Flagler Counties.')+'<div class="rs-g">'+svcs+'</div></div></section>'
  h+='<section class="sec alt"><div class="wrap">'+sec_h('Nearby on the route','Other communities')+'<div class="tc-g">'+near+'</div><p class="ar-note"><a href="service-areas.html">See every service area '+ic('arrow')+'</a></p></div></section>'
  h+='<section class="sec"><div class="wrap narrow">'+sec_h('Questions','Good to know')+faq_list(qs)+'</div></section>'
  h+=cta_band('Want a free estimate in '+name+'?','Call John or Joanna, or send a route card for a '+name+' property.')
  return h+footer()
