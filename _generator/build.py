import os, re, shutil, glob, html
from p3 import *
OUT='site'
pages={'index.html':home(),'services.html':services(),'residential.html':residential(),'commercial.html':commercial(),'gallery.html':gallery(),'reviews.html':reviews(),'service-areas.html':areas(),'about.html':about(),'faq.html':faq(),'tips.html':tips(),'contact.html':contact(),'404.html':notfound()}
for s in SVC: pages[s['slug']+'.html']=svc_page(s)
for p in POSTS: pages[f'tips-{p["slug"]}.html']=post(p)
for a in AREAS: pages[f'service-areas/{a[0]}.html']=area_page(a)
def rebase(html, prefix):
  if not prefix: return html
  def repl(m):
    attr,val=m.group(1),m.group(2)
    if val.startswith(('http:','https:','mailto:','tel:','sms:','#','data:','/','../')): return m.group(0)
    if attr=='srcset':
      parts=[]
      for part in val.split(','):
        part=part.strip()
        if not part: continue
        bits=part.split(); url=bits[0]; rest=' '.join(bits[1:])
        if not url.startswith(('http:','https:','data:','/','../')): url=prefix+url
        parts.append((url+' '+rest).strip())
      return 'srcset="'+', '.join(parts)+'"'
    return f'{attr}="{prefix}{val}"'
  return re.sub(r'(href|src|srcset)="([^"]+)"', repl, html)
for f,h in pages.items():
  if f=='404.html':
    h=re.sub(r'(href|src|srcset)="(?!https?:|mailto:|tel:|sms:|#|data:)([^"]+)"',lambda m:f'{m.group(1)}="'+(', '.join(f'/{REPO}/'+x.strip() for x in m.group(2).split(',')) if m.group(1)=='srcset' else f'/{REPO}/'+m.group(2))+'"',h)
  else:
    h=rebase(h, '../'*f.count('/'))
  path=f'{OUT}/{f}'; os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
  open(path,'w').write(h)
open(OUT+'/assets/styles.css','w').write(''.join(open(f'src/{x}.css').read() for x in 'abcd')); shutil.copy('src/script.js',OUT+'/assets/script.js')
urls=[p for p in pages if p!='404.html']
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if u=="index.html" else u}</loc></url>' for u in urls)+'</urlset>\n')
open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
U=html.unescape
llms=f"""# {LEGAL}
> Family-owned residential and commercial lawn care and landscaping company based in Satsuma, Florida, serving Putnam and Flagler Counties since 2013. Founded by John Scarlett (Owner/Operator) and Joanna Scarlett (Office Manager). Free estimates.

- Phone: {PHONE} (John), {PHONE2} (Joanna)
- Email: {EMAIL}
- Mailing address: {', '.join(MAIL_ADDR)}
- Office hours: Monday–Friday 8 AM–5 PM, Saturday 8 AM–12 PM, Sunday closed.
- Google rating: {RATING} stars from {RCOUNT} reviews. Facebook: 100% recommend.
- Standard lawn service includes mowing, string trimming (weed eating), mechanical edging and blowing. Most clients choose weekly service in the peak Florida growing season and bi-weekly in the slower winter months.
- Payment: {', '.join(PAYMENT)}.
- Service area: Putnam County ({', '.join(PUTNAM)}) and Flagler County ({', '.join(FLAGLER)}), Florida.
- Facebook: {FB}

## Services
""" + '\n'.join(f"- [{U(s['name'])}]({BASE}{s['slug']}.html): {U(s['short'])}" for s in SVC) + "\n\n## Pages\n" + '\n'.join(f"- [{n}]({BASE}{'' if f=='index.html' else f})" for f,n in NAV+[('faq.html','FAQ'),('tips.html','Lawn tips')]) + "\n\n## Service areas\n" + '\n'.join(f"- [Lawn services in {a[1]}, FL]({BASE}service-areas/{a[0]}.html)" for a in AREAS) + "\n\n## Lawn tips\n" + '\n'.join(f"- [{U(p['title'])}]({BASE}tips-{p['slug']}.html)" for p in POSTS)+'\n'
open(OUT+'/llms.txt','w').write(llms)
# checks
bad=[]
for f in glob.glob(OUT+'/**/*.html', recursive=True):
  t=open(f).read(); vis=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
  for pat in [r'per their',r'from their',r'their website',r'according to',r'please confirm',r'call to confirm',r'unconfirmed',r'as listed',r'per google',r'simplesolutionslm\.com',r'\{[A-Z_]+\}',r'\binsured\b',r'\blicensed\b',r'\bcertified\b',r'warrant',r'guarantee',r'decades',r'Rumput',r'Trustindex']:
    if re.search(pat,t if pat.startswith('simple') else vis,re.I): bad.append((f,pat))
  ids=re.findall(r'\sid="([^"]+)"',t); d=[i for i in set(ids) if ids.count(i)>1]
  if d: bad.append((f,'dup ids '+str(d)))
  if f.endswith('404.html'): continue
  for h in re.findall(r'(?:href|src)="([^"#?]+)',t):
    if h.startswith(('http','mailto','tel','sms','data','/')): continue
    if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f),h))): bad.append((f,'missing '+h))
  imgs=re.findall(r'<img src="(?:\.\./)*assets/img/([a-z0-9\-]+)-\d+\.webp"',t)
  dup=[i for i in set(imgs) if imgs.count(i)>1]
  if dup: bad.append((f,'dup photos '+str(dup)))
allt=' '.join(open(f).read() for f in glob.glob(OUT+'/**/*.html', recursive=True)).lower()
for kw in ['mowing','edging','string trimming','blowing','mulch','pine straw','decorative rock','sod installation','shrub &amp; hedge','yard cleanup','pressure washing','fence','dock','gutter cleaning','zelle','sslm, inc.','p.o. box 581','john scarlett','joanna scarlett','retail centers','office complexes','homeowners associations','industrial','since 2013','free estimate']+[t.lower() for t in PUTNAM+FLAGLER]+['putnam county','flagler county']:
  if kw not in allt: bad.append(('ALL','missing content '+kw))
print('pages',len(pages)); print('\n'.join(map(str,bad)) or 'checks ok')
