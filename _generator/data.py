REPO='simplesolutions-demo'
BASE=f'https://rgwebd.github.io/{REPO}/'
NAME='Simple Solutions Lawn Maintenance'
LEGAL='Simple Solutions Lawn Maintenance, Inc.'
PHONE='(386) 559-1174'; TEL='+13865591174'
PHONE2='(386) 503-8096'; TEL2='+13865038096'
EMAIL='johnivanscarlett@gmail.com'
MAIL_ADDR=['SSLM, Inc.','P.O. Box 581','Satsuma, FL 32189']
FB='https://www.facebook.com/profile.php?id=100057670981952'
GMAPS='https://maps.google.com/?cid=3672131233641119386'
RATING='5.0'; RCOUNT=43
HOURS=[('Monday','8 AM – 5 PM'),('Tuesday','8 AM – 5 PM'),('Wednesday','8 AM – 5 PM'),('Thursday','8 AM – 5 PM'),('Friday','8 AM – 5 PM'),('Saturday','8 AM – 12 PM'),('Sunday','Closed')]
# JS hours: day index 0=Sun
HOURS_JS={0:None,1:[8,17],2:[8,17],3:[8,17],4:[8,17],5:[8,17],6:[8,12]}
PAYMENT=['Cash','Check (made payable to SSLM, Inc.)','Zelle','Debit/Credit Cards through payment link']
PUTNAM=['Satsuma','Welaka','Palatka','East Palatka','Crescent City','Pomona Park','Interlachen','Florahome']
FLAGLER=['Palm Coast','Bunnell']
# approx lat/lng for stylized map
TOWNS={'Palatka':(29.6486,-81.6376),'East Palatka':(29.6500,-81.5953),'Satsuma':(29.5583,-81.6611),'Welaka':(29.4808,-81.6723),'Pomona Park':(29.5005,-81.5923),'Crescent City':(29.4300,-81.5101),'Interlachen':(29.6241,-81.8926),'Florahome':(29.7344,-81.8634),'Bunnell':(29.4661,-81.2579),'Palm Coast':(29.5845,-81.2079)}
STANDARD=[('Mowing','Precision mowing on a weekly or bi-weekly schedule.','mower'),('String trimming','Weed eating around every obstacle and hard-to-reach spot.','trimmer'),('Edging','Mechanical edging for crisp lines along driveways and walkways.','edger'),('Blowing','All clippings blown off your hardscapes before we leave.','blower')]
WHY=[('Over 10 years','Over 10 years of dedicated service in the local community.','leaf'),('Total reliability','We show up when we say we will, ensuring your property always looks its best.','clock'),('Comprehensive care','Beyond standard mowing, we offer a variety of services to enhance your curb appeal.','sprout'),('Free estimates','No guesswork involved. Contact us for a transparent, no-obligation quote.','tag')]
SERVICES=[
 dict(slug='lawn-maintenance',name='Lawn Maintenance',short='Weekly or bi-weekly mowing, edging, string trimming and blowing, year-round.',icon='mower',hero='house-stripes',tag='STANDARD SERVICE',
  cta=('Grass growing faster than you can keep up?','Get on the route. Weekly in the growing season, bi-weekly in winter.'),
  intro=['A well-maintained lawn is the centerpiece of your home’s curb appeal. We offer consistent, year-round lawn care on a weekly or bi-weekly schedule. Our standard maintenance includes precision mowing, professional edging along all hardscapes, string trimming (weed eating) in hard-to-reach areas, and a thorough blowing of all clippings to leave your property spotless.'],
  inc=['Precision mowing','String trimming (weed eating) around all obstacles','Mechanical edging along driveways and walkways','Blowing all clippings off your hardscapes','Weekly or bi-weekly schedules, year-round','Service while you’re at work or running errands'],
  faqs=['How often will you mow my lawn?','What is included in a standard lawn maintenance visit?','Do I need to be home when you perform my lawn service?'],
  photos=['s-stripes','fb-lawn18','s-lake','fb-lawn32'],rev=['Brian Stearns','Louise Keeler','Jo Locascio'],season=True),
 dict(slug='landscape-beds',name='Landscape Beds, Mulch & Rock',short='Bed care, weed control and fresh mulch, pine straw or decorative rock.',icon='mulch',hero='cream-house',tag='BEDS & GROUND COVER',
  cta=('Beds looking thin or washed out?','A fresh layer of mulch, pine straw or rock changes the whole yard.'),
  intro=['Keep your flower beds and landscape features looking their best without the manual labor. We provide ongoing care for your garden areas, including weed control, plant health monitoring, and general aesthetic upkeep. We ensure your landscape remains an asset to your property, not a chore.','Refreshing your ground cover is one of the fastest ways to transform the look of your property. We provide professional installation of mulch, pine straw, or decorative rock. Beyond looking great, these materials help retain soil moisture, prevent weed growth, and protect your plants’ root systems from the Florida heat.'],
  inc=['Ongoing flower bed and garden care','Weed control in beds','Plant health monitoring','Mulch installation','Pine straw installation','Decorative rock installation'],
  faqs=['Can you help with my flower beds?'],ba='ba-bed',ba2='ba-rock',
  photos=['pool-rock','shutters-bed','fb-bed118','s-mulch-trop'],rev=['Brian V','June bryan','Larry Blankenship']),
 dict(slug='shrub-hedge-trimming',name='Shrub & Hedge Trimming',short='Clean, healthy cuts that shape shrubs and hedges of all sizes.',icon='shears',hero='hedge-wall',tag='SHRUBS & HEDGES',
  cta=('Hedges swallowing the windows?','We’ll shape them back so the house shows again.'),
  intro=['Overgrown bushes can quickly make a property look neglected. Our team provides expert trimming and shaping for shrubs and hedges of all sizes. We focus on both the aesthetic shape and the health of the plant, ensuring clean cuts that promote vibrant new growth.','Routine shrub and hedge trimming ensures that your plants stay healthy and maintain a deliberate shape. Pro tip: keep your hedges trimmed slightly below the bottom of your windows to keep your home looking open and inviting.'],
  inc=['Trimming and shaping for shrubs of all sizes','Tall privacy hedges sheared flat and square','Clean cuts that promote new growth','Routine trims to hold a deliberate shape'],
  faqs=['Can you help with my flower beds?'],ba='ba-hedge',
  photos=['topiary','s-hedge2','fb-hedge138','shrub-mulch'],rev=['Jag Mag','Jo Locascio','Michelle Czajkowski']),
 dict(slug='sod-installation',name='Sod Installation',short='An instant lawn: ground prep, leveling and fresh turf suited to Florida.',icon='sod',hero='s-lawn34',tag='SOD INSTALLATION',
  cta=('Bare dirt or thinning patches?','Go from bare ground to a green lawn in a single day.'),
  intro=['If your lawn is struggling or you’re starting from scratch, our sod installation service provides an “instant lawn” solution. We handle the preparation and installation of fresh, high-quality turf suited for the local climate, ensuring a lush, green result that increases your home’s value immediately.','A successful lawn starts with proper soil preparation. At Simple Solutions, we don’t just “lay grass”. We ensure the ground is leveled and ready to support healthy growth. Whether you are refreshing a small area or installing a brand-new lawn, our Sod Installation service is designed to give you a beautiful, lasting result.'],
  inc=['Soil preparation and leveling','Fresh turf suited to the local climate','Small patch refreshes','Brand-new lawns from bare dirt'],
  faqs=[],ba='ba-sod',post='sod-vs-seed',
  photos=['s-field','house-stripes'],rev=['wesley johnston','Summer Lopez']),
 dict(slug='yard-cleanups',name='Yard Cleanups',short='A one-time reset for overgrown yards: debris, brush and neglected areas.',icon='rake',hero='fb-bobcat',tag='YARD CLEANUPS',
  cta=('Property got away from you?','Our cleanup is the reset button. Then we can keep it that way.'),
  intro=['Whether you’ve recently moved into a new home or your property has gotten away from you, our cleanup service is the reset button you need. We remove debris, clear out overgrown brush, and prune back neglected areas to restore order and beauty to your outdoor space.','If your property has become overgrown or you’ve recently moved into a new home that needs a “reset,” our Yard Cleanup service is the perfect solution to restore your curb appeal.'],
  inc=['Debris removal','Clearing overgrown brush','Pruning back neglected areas','Overgrown lots cut down','Move-in “reset” cleanups'],
  faqs=['Do you offer one-time yard cleanups?'],ba='ba-lot',ba2='ba-brush',
  photos=['fb-climb','fb-tree','fb-debris','mobile-lawn'],rev=['Talesia Locklear','Nancy Wilde','Jag Mag']),
 dict(slug='pressure-washing-staining',name='Pressure Washing & Fence/Dock Staining',short='Driveways, sidewalks and entryways washed; fences and docks stained.',icon='spray',hero='fence-stain',tag='WASH & WOOD SEALER',
  cta=('Gray dock, green driveway?','Wash the grime off and seal the wood before the sun does more damage.'),
  intro=['Florida humidity can lead to unsightly buildup on your home’s exterior surfaces. We offer professional pressure washing for driveways, sidewalks, and entryways. Our safe and effective cleaning methods remove dirt, grime, and mildew, making your hardscapes look like new again.','Protect your investment from the elements. The sun and rain can quickly weather wood structures, leading to rot or graying. Our staining services for fences and docks add a beautiful, rich color while providing a protective barrier that extends the life of the wood.'],
  inc=['Driveway pressure washing','Sidewalks and walkways','Entryways','Fence staining','Dock staining'],
  faqs=[],ba='ba-dock',
  photos=['s-fence'],rev=['Nancy Wilde']),
 dict(slug='gutter-cleaning',name='Gutter Cleaning',short='Leaves, pine needles and debris cleared so rain drains away from your home.',icon='gutter',hero='cream-side',tag='GUTTER CLEANING',
  cta=('Storm season coming?','Clear the downspouts before the next big one rolls through.'),
  intro=['Functioning gutters are essential for protecting your home’s foundation and roof. We provide thorough gutter cleaning to remove leaves, pine needles, and debris. By ensuring proper water drainage, we help you avoid costly water damage and pest issues.','Cleaning gutters is a dangerous and messy job for a homeowner. Our team provides thorough Gutter Cleaning as part of our exterior maintenance packages. We ensure your downspouts are clear and your home is protected before the next big storm rolls through Putnam or Flagler County.'],
  inc=['Leaves, pine needles and roofing granules removed','Downspouts cleared','Part of our exterior maintenance packages'],
  faqs=[],post='gutter-cleaning',
  photos=['s-ranch'],rev=[]),
]
FAQ=[
 ('What areas do you provide service to?','We proudly serve residential and commercial properties throughout Putnam and Flagler Counties, including Satsuma, Welaka, Crescent City, Palatka, Interlachen, Florahome, and Palm Coast.'),
 ('Do I need to be home when you perform my lawn service?','Not at all. As long as we have access to your property (gates unlocked, pets safely inside), we can complete your service while you are at work or running errands.'),
 ('How often will you mow my lawn?','We offer flexible Standard Lawn Service schedules. Most of our clients opt for weekly service during the peak Florida growing season and bi-weekly service during the slower winter months.'),
 ('What is included in a standard lawn maintenance visit?','Every visit is thorough. We provide professional mowing, string trimming (weed eating) around all obstacles, mechanical edging for crisp lines along driveways and walkways, and we blow all clippings off your hardscapes.'),
 ('Do you offer one-time yard cleanups?','Yes! If your property has become overgrown or you’ve recently moved into a new home that needs a “reset,” our Yard Cleanup service is the perfect solution to restore your curb appeal.'),
 ('Can you help with my flower beds?','Absolutely. We provide professional installation of mulch, pine straw, and decorative rock. We also offer hedge and shrub trimming to keep your landscape beds looking manicured and healthy.'),
 ('Do you provide commercial services for businesses or HOAs?','Yes. We have the equipment and experience to manage larger Commercial Properties, including retail centers, office complexes, and common areas for homeowners associations.'),
 ('How do I get an estimate for my property?','Getting a quote is simple and free. You can call John or Joanna Scarlett directly at 386-559-1174 or use our Contact page to send us a message.'),
 ('What forms of payment do you accept?','Cash, Check (made payable to SSLM, Inc.), Zelle, & Debit/Credit Cards through payment link.'),
]
FAQD=dict(FAQ)
# reviews: (name, source, when, text)
REVIEWS=[
 ('Jo Locascio','Google','2026','We have been using Simple Solutions Lawn Maintenance Inc for a few years now, and we are always so impressed with the results. They are friendly, hardworking, and clearly take pride in their work. The lawn mowing, hedge trimming and cleanup are always spot-on. It’s hard to find lawn care that is this consistent. They always do a great job. Our GS dog can’t wait to see them every other week.'),
 ('Brian Stearns','Google','2026','Very reasonably priced, does good work, easy to work with and in the almost 2 years that Simple Solutions has been doing my yard, He’s never missed a maintenance date.'),
 ('Talesia Locklear','Google','2026','We hired Simple Solutions to take care of a dead tree.They showed up when they said and did good job. I will keep their number handy. Highly recommend!'),
 ('wesley johnston','Google','2026','Simple solutions did an excellent job, fast, reliable and excellent price, I highly recommend for all your lawn care and maintenance.'),
 ('Michelle Czajkowski','Google','2025','We have been using Simple Solutions for our lawn maintenance for several years, and we couldn’t be happier with the results. John, the owner, is professional and knowledgeable. He takes the time to understand our specific needs and provides tailored solutions that keep our lawn looking its best. If you’re looking for a reliable and top-notch lawn maintenance service, we highly recommend Simple Solutions!'),
 ('Jag Mag','Google','2026','Great company had them. Come out and trim 2 Magnolia, trees for me. They did an awesome job john took the time to ask a bunch of questions to make sure they were trimmed, right? And the way I wanted thanks.'),
 ('Louise Keeler','Google','2025','We have been using Simple Solutions Lawn Care for the last couple of months.    We have been very pleased with the work and he does a terrific job.  He shows up on time every time, our yard always looks great when he finishes.'),
 ('Brian V','Google','2021','John did an excellent job in installing new landscaping all around our home. He was very professional and even helped us design the landscaping before he started. He showed up on time and was always polite and professional. We would definitely use them again for our landscaping!'),
 ('Summer Lopez','Google','2026','Great service,  fantastic price,   very professional.'),
 ('June bryan','Google','2025','Job well done.  Thanks you so much John for making my garden beds more attractive.'),
 ('Nancy Wilde','Facebook','January 2024','If you need any assistance with your lawn, look no further than John at Simple Solutions Lawn Maintenance. From landscaping, pruning, weeding, trimming, edging, clean up, pressure washing, mulching and more he will methodically and diligently complete the task beyond expectation. We are most grateful for John and his crew.'),
 ('Diane Mattice Wells','Facebook','February 2026','John has been doing our lawn for a few years. Does great work and very dependable!!  Couldn’t ask for a better guy !!!'),
 ('Michelle Cordi Czajkowski','Facebook','July 2022','John has taken care of our landscaping for the last 7 years! He does a great job every cut. He is very conscientious and reasonably priced. He’s always willing and able to do any landscaping projects. We recommend him highly!'),
 ('Larry Blankenship','Facebook','June 2020','We have been using John’s Simple Solutions Lawn Service since May. We have found that they do excellent work at reasonable prices. So far he has mowed and re-mulched for us. Our lawn looks excellent. I highly Simple Solutions.'),
 ('Dea Hughes Jacobi','Facebook','May 2019','What a wonderful day when John and his lawn equipment came into my life!  Due to health reasons, I was unable to continue caring for my lawn. What took me an entire day to complete, John finishes in a few hours. And he makes my yard look beautiful. John is friendly, trustworthy, and reliable. And my little dog loves him. When he sees John, he gets so excited and begs me to open the door so he can run greet him.'),
]
REVD={r[0]:r for r in REVIEWS}
POSTS=[
 dict(slug='sod-vs-seed',title='Sod vs. Seed: Why Sod is the “Simple Solution” for a Lush Lawn',date='2026-04-26',img='s-lawn31',dek='Getting the best results for your Florida property.',
  body=[('p','When your lawn starts to show thinning patches or bare dirt, you’re faced with a choice: do you spend weeks trying to grow grass from seed, or do you opt for professional sod installation?'),('p','While seeding can be cheaper upfront, the Florida climate often makes Sod Installation the smarter long-term investment. Here is how to decide which path is right for your property.'),('h2','The challenge with seeding'),('p','Growing grass from seed in regions like Palm Coast or Palatka can be a gamble. Florida’s intense sun can dry out new sprouts quickly, and our sudden heavy rains can wash away seeds and topsoil before they have a chance to take root. Furthermore, many of the most popular Florida grasses, like St. Augustine, are difficult or impossible to grow effectively from seed.'),('h2','The benefits of sod installation'),('ul',['<b>Instant gratification:</b> You go from bare dirt to a lush, green carpet in a single day. This instantly boosts your curb appeal and home value.','<b>Built-in weed control:</b> Professional sod is grown in a controlled environment. When installed, it creates a thick barrier that makes it much harder for weeds to penetrate compared to a thin, newly seeded lawn.','<b>Erosion control:</b> Because sod is already a mature plant with a root system, it stays in place during heavy rains, protecting your yard’s grading.']),('h2','Professional installation matters'),('p','A successful lawn starts with proper soil preparation. At Simple Solutions, we don’t just “lay grass”. We ensure the ground is leveled and ready to support healthy growth. Whether you are refreshing a small area or installing a brand-new lawn, our Sod Installation service is designed to give you a beautiful, lasting result.'),('p','Ready to simplify your property maintenance? Contact John or Joanna Scarlett today at 386-559-1174 for a FREE estimate on your next project!')]),
 dict(slug='gutter-cleaning',title='The Importance of Professional Gutter Cleaning in Florida',date='2026-04-26',img='s-twostory',dek='Protect your roof, foundation, and curb appeal.',
  body=[('p','In Northeast Florida, heavy afternoon thunderstorms are a way of life. While we often focus on our lawns and landscapes during these rainy months, one of the most critical components of property maintenance is often overlooked: your gutters.'),('p','At Simple Solutions Lawn Maintenance, Inc., we’ve seen firsthand how a little bit of debris can lead to a lot of damage. Here is why keeping your gutters clear is a vital “simple solution” for every homeowner.'),('h2','Why gutters fail'),('p','Over time, oak leaves, pine needles, and roofing granules collect in your gutters. This creates a thick, heavy sludge that prevents water from flowing to your downspouts. In Florida’s humid climate, this damp debris can also become a breeding ground for pests like mosquitoes, ants, and even roaches.'),('h2','The risks of clogged gutters'),('ul',['<b>Roof damage:</b> When water backs up, it can seep under your shingles, leading to wood rot and expensive roof leaks.','<b>Foundation issues:</b> Gutters are designed to channel water away from your home. If they overflow, water pools at the base of your house, which can cause the soil to shift and crack your foundation.','<b>Siding stains:</b> Overflowing water often splashes dirt and tannins onto your siding, leading to unsightly stains that require professional Pressure Washing to remove.']),('h2','The simple solution'),('p','Cleaning gutters is a dangerous and messy job for a homeowner. Our team provides thorough Gutter Cleaning as part of our exterior maintenance packages. We ensure your downspouts are clear and your home is protected before the next big storm rolls through Putnam or Flagler County.')]),
 dict(slug='curb-appeal',title='5 Simple Ways to Boost Your Home’s Curb Appeal This Season',date='2026-04-26',img='fb-bed120',dek='High-impact ways to elevate your yard today.',
  body=[('p','Whether you are preparing to sell your home or you simply want to be the pride of the neighborhood, your property’s exterior speaks volumes. In Northeast Florida, our lush climate means things grow fast, but it also means maintenance can quickly get overwhelming.'),('p','At Simple Solutions Lawn Maintenance, Inc., we’ve spent over a decade helping homeowners in Putnam and Flagler Counties transform their yards. Here are five simple, high-impact ways to elevate your curb appeal today.'),('h2','1. Define your edges'),('p','Nothing says “professional” like a crisp, clean line between your lawn and your driveway. Standard mowing is important, but mechanical edging creates a manicured look that truly sets a property apart. If your grass is “bleeding” over onto your sidewalks, a quick afternoon of edging will make the entire yard look twice as tidy.'),('h2','2. Refresh your ground cover'),('p','If your flower beds are looking thin or washed out, adding a fresh layer of mulch, pine straw, or decorative rock is the “secret weapon” of landscaping. Not only does it provide a beautiful, vibrant contrast against your green plants, but it also helps retain moisture in the Florida heat and keeps weeds from taking over.'),('h2','3. Don’t ignore the “hard” surfaces'),('p','Curb appeal isn’t just about the grass. Over time, Florida’s humidity can leave a layer of grime or mildew on your driveway and walkways. A professional pressure washing session can strip away years of wear, making your concrete surfaces look brand new and instantly brightening the overall appearance of your home.'),('h2','4. Shape your shrubbery'),('p','Overgrown hedges can hide the architectural beauty of your home. Routine shrub and hedge trimming ensures that your plants stay healthy and maintain a deliberate shape. Pro tip: keep your hedges trimmed slightly below the bottom of your windows to keep your home looking open and inviting.'),('h2','5. Protect your wood features'),('p','If you have a wooden fence or a dock, the sun and salt air can cause them to gray and weather prematurely. Staining and sealing these structures doesn’t just protect your investment from rot. It adds a rich, finished look to your backyard or perimeter that radiates quality.'),('h2','Need a helping hand?'),('p','We know that life gets busy, and outdoor chores are often the first thing to slide. If you’d rather spend your weekends enjoying your yard instead of working in it, let the family team at Simple Solutions take it off your plate.'),('p','From Palatka to Palm Coast, we are your local team for Standard Lawn Service, clean-ups, and more. Ready for a transformation? Contact John or Joanna Scarlett today at 386-559-1174 for a FREE estimate!')]),
]
BA={'ba-sod':('Sod installation','Bare dirt to green lawn, same day'),'ba-rock':('Rock bed','Weedy strip to edged decorative rock'),'ba-yard':('Yard cleanup','Stump-torn yard cleaned and mowed'),'ba-lot':('Lot cleanup','Overgrown lot cut down'),'ba-brush':('Brush clearing','Property line cleared'),'ba-hedge':('Hedge trimming','Overgrown shrubs shaped into a hedge'),'ba-bed':('Bed planting','New bed planted and mulched'),'ba-dock':('Dock staining','Weathered dock stained')}
GCATS=[('lawn','Standard service'),('cleanup','Clean ups'),('beds','Landscaping & mulch'),('shrubs','Shrubs & hedges'),('wash','Pressure washing & wood sealer'),('hard','Pavers & projects'),('comm','Commercial'),('gear','On the trailer')]

def area_slug(n):
  return n.lower().replace(' ','-')
AREAS=[
 # (slug, name, county, kind, photos, nearby, lead, paras)
 ('satsuma','Satsuma','Putnam','city',
  [('s-front','Front lawn · weekly service'),('fb-lawn24','Trimmed hedge · on the route'),('s-lawn33','Lakeside lawn · fresh cut')],
  ['welaka','palatka','pomona-park'],
  'Family-owned lawn care with a mailing address in Satsuma, FL, serving Putnam and Flagler Counties.',
  [
   'Simple Solutions Lawn Maintenance, Inc. is based in Satsuma, Florida. The mailing address is SSLM, Inc., P.O. Box 581, Satsuma, FL 32189. John Scarlett is Owner/Operator and Joanna Scarlett is Office Manager.',
   'For over 10 years this family-owned team has provided residential and commercial lawn care across Putnam County and into Flagler County. We proudly serve properties throughout both counties, including Satsuma, Welaka, Crescent City, Palatka, Interlachen, Florahome, and Palm Coast.',
   'A standard visit includes professional mowing, string trimming around obstacles, mechanical edging along driveways and walkways, and blowing clippings off hardscapes. Most clients choose weekly service in the peak Florida growing season and bi-weekly in the slower winter months. Estimates are free.'
  ]),
 ('welaka','Welaka','Putnam','city',
  [('fb-dock-lawn','Riverfront lawn · weekly service'),('fb-river','Dock and lawn · on the water'),('fb-palms-dock','Palms along the water')],
  ['satsuma','pomona-park','crescent-city'],
  'Lawn services in Welaka, FL, one of the Putnam County communities we proudly serve.',
  [
   'We proudly serve residential and commercial properties throughout Putnam and Flagler Counties, including Satsuma, Welaka, Crescent City, Palatka, Interlachen, Florahome, and Palm Coast.',
   'Welaka sits on the same Putnam County route as Satsuma, Pomona Park, and Crescent City. We provide reliable maintenance for properties of all sizes, from a standard weekly mow to landscape beds, hedge trimming, sod, yard cleanups, pressure washing, fence and dock staining, and gutter cleaning.',
   'You don’t need to be home. Leave the gate unlocked and pets safely inside, and we’ll take care of it while you’re at work or running errands. Call John or Joanna for a free estimate.'
  ]),
 ('palatka','Palatka','Putnam','city',
  [('fb-lawn13','Front lawn · weekly service'),('s-lawn34','Open lawn · fresh stripes'),('s-dock2','Dock after staining')],
  ['east-palatka','satsuma','interlachen'],
  'Lawn services in Palatka, FL, from a staple in the Putnam County community.',
  [
   'We are proud to be a staple in the Putnam County community, providing reliable maintenance for properties of all sizes. Lawn services in Palatka, FL are a core part of that route, alongside Satsuma, Welaka, Crescent City, Interlachen, Florahome, and the rest of the county.',
   'Growing grass from seed in regions like Palm Coast or Palatka can be a gamble. Florida’s intense sun can dry out new sprouts quickly, and sudden heavy rains can wash away seeds and topsoil before they take root. When a Palatka lawn needs a fresh start, professional sod installation is often the simpler long-term path. From Palatka to Palm Coast, we are your local team for standard lawn service, clean-ups, and more.',
   'Estimates are free. Call John at (386) 559-1174 or Joanna at (386) 503-8096, or send a route card and we’ll be in touch.'
  ]),
 ('east-palatka','East Palatka','Putnam','city',
  [('s-lawn31','Front lawn · edged walk'),('fb-lawn16','Side yard · fresh cut'),('s-dock1','Dock before staining')],
  ['palatka','pomona-park','crescent-city'],
  'Lawn services in East Palatka, FL, on the Putnam County route.',
  [
   'Lawn services in East Palatka, FL are part of the Putnam County communities we maintain. We are proud to be a staple in the Putnam County community, providing reliable maintenance for properties of all sizes.',
   'East Palatka is on the route with Palatka, Pomona Park, and Crescent City. Residential and commercial properties can get the same standard lawn visit — mowing, string trimming, mechanical edging and blowing — plus landscape beds, shrub and hedge trimming, sod installation, yard cleanups, pressure washing, fence and dock staining, and gutter cleaning.',
   'Getting a quote is simple and free. Call John or Joanna Scarlett, or fill out a route card for East Palatka.'
  ]),
 ('crescent-city','Crescent City','Putnam','city',
  [('s-lawn35','Lakefront lawn · weekly service'),('s-lawn36','Open lawn · fresh cut'),('fb-lawn18','Front bed · mulched')],
  ['pomona-park','welaka','east-palatka'],
  'Lawn services in Crescent City, FL, in Putnam County.',
  [
   'We proudly serve residential and commercial properties throughout Putnam and Flagler Counties, including Satsuma, Welaka, Crescent City, Palatka, Interlachen, Florahome, and Palm Coast.',
   'Lawn services in Crescent City, FL cover the same work we provide across the county: a thorough standard visit and the property-maintenance services listed below. We provide reliable maintenance for properties of all sizes.',
   'Most clients choose weekly service in the peak Florida growing season and bi-weekly in the slower winter months. One-time yard cleanups are available when a property needs a reset. Estimates are free.'
  ]),
 ('pomona-park','Pomona Park','Putnam','city',
  [('fb-lawn22','Front lawn · trimmed shrubs'),('s-lawn32','Front lawn · fresh cut'),('fb-lawn37','Bed and lawn · after mulch')],
  ['crescent-city','welaka','east-palatka'],
  'Lawn services in Pomona Park, FL, on the Putnam County route.',
  [
   'Lawn services in Pomona Park, FL sit on the Putnam County route with Palatka, Crescent City, East Palatka, and Welaka. We are proud to be a staple in the Putnam County community, providing reliable maintenance for properties of all sizes.',
   'Homeowners and businesses in Pomona Park can schedule residential or commercial service: standard lawn maintenance, landscape beds with mulch, pine straw or decorative rock, shrub and hedge trimming, sod installation, yard cleanups, pressure washing, fence and dock staining, and gutter cleaning.',
   'Call John or Joanna for a free estimate, or send a route card for a Pomona Park property.'
  ]),
 ('interlachen','Interlachen','Putnam','city',
  [('fb-lawn26','Front lawn · weekly service'),('s-lawn30','Wide lawn · fresh stripes'),('fb-lawn117','Hedge and lawn · sheared')],
  ['florahome','palatka','satsuma'],
  'Lawn services in Interlachen, FL, one of the Putnam County communities we proudly serve.',
  [
   'We proudly serve residential and commercial properties throughout Putnam and Flagler Counties, including Satsuma, Welaka, Crescent City, Palatka, Interlachen, Florahome, and Palm Coast.',
   'Lawn services in Interlachen, FL include the standard visit — mowing, string trimming, mechanical edging and blowing — and the full list of property services we offer across Putnam County. Interlachen is on the western side of the route, near Florahome and Palatka.',
   'You don’t need to be home for a scheduled visit. Estimates are free. Call John at (386) 559-1174 or Joanna at (386) 503-8096.'
  ]),
 ('florahome','Florahome','Putnam','city',
  [('fb-lawn56','Front lawn · crisp edges'),('fb-lawn103','Yard · after cleanup'),('fb-lawn104','Bed edge · fresh mulch')],
  ['interlachen','palatka'],
  'Lawn services in Florahome, FL, one of the Putnam County communities we proudly serve.',
  [
   'We proudly serve residential and commercial properties throughout Putnam and Flagler Counties, including Satsuma, Welaka, Crescent City, Palatka, Interlachen, Florahome, and Palm Coast.',
   'Lawn services in Florahome, FL are part of that Putnam County coverage. We provide reliable maintenance for properties of all sizes, from weekly mowing to beds, hedges, sod, cleanups, pressure washing, staining and gutter cleaning.',
   'Getting a quote is simple and free. Send a route card for a Florahome property, or call John or Joanna Scarlett directly.'
  ]),
 ('putnam-county','Putnam County','Putnam','county',
  [('s-lawn35','Lakefront lawn · weekly service'),('fb-lawn13','Front lawn · on the route'),('fb-dock-lawn','Riverfront lawn · property care')],
  ['satsuma','palatka','welaka','crescent-city','east-palatka','pomona-park','interlachen','florahome'],
  'Reliable property maintenance across Putnam County, Florida.',
  [
   'We are proud to be a staple in the Putnam County community, providing reliable maintenance for properties of all sizes. Lawn services run through Satsuma, Welaka, Palatka, East Palatka, Crescent City, Pomona Park, Interlachen, and Florahome.',
   'We proudly serve residential and commercial properties throughout Putnam and Flagler Counties. A standard visit is thorough: professional mowing, string trimming around obstacles, mechanical edging, and blowing clippings off hardscapes. We also handle landscape beds, shrub and hedge trimming, sod installation, yard cleanups, pressure washing, fence and dock staining, and gutter cleaning.',
   'The company is family-owned and based in Satsuma, with a mailing address at P.O. Box 581, Satsuma, FL 32189. For over 10 years, John and Joanna Scarlett have offered free estimates and a reliable alternative to services that fail to show up or meet your standards.'
  ]),
 ('palm-coast','Palm Coast','Flagler','city',
  [('fb-lawn132','Front lawn · weekly service'),('s-comm1','Office building · lawn and beds'),('fb-lawn133','Wide lawn · fresh cut')],
  ['bunnell','flagler-county'],
  'Lawn services in Palm Coast, FL. We also serve Flagler County.',
  [
   'We also serve Flagler County. Lawn services in Palm Coast, FL are listed alongside Bunnell and Flagler County as a whole. We proudly serve residential and commercial properties throughout Putnam and Flagler Counties, including Satsuma, Welaka, Crescent City, Palatka, Interlachen, Florahome, and Palm Coast.',
   'Growing grass from seed in regions like Palm Coast or Palatka can be a gamble. Florida’s intense sun can dry out new sprouts quickly, and heavy rains can wash seed away before it takes root. From Palatka to Palm Coast, we are your local team for standard lawn service, clean-ups, sod, and more.',
   'Commercial properties, including retail centers, office complexes, and common areas for homeowners associations, are welcome. Estimates are free. Call John or Joanna, or send a route card for a Palm Coast property.'
  ]),
 ('bunnell','Bunnell','Flagler','city',
  [('s-comm2','Commercial beds · fresh mulch'),('fb-lawn31','Front lawn · weekly service'),('fb-lawn32','Side lawn · edged')],
  ['palm-coast','flagler-county'],
  'Lawn services in Bunnell, FL, on the Flagler County route.',
  [
   'We also serve Flagler County. Lawn services in Bunnell, FL are listed with Palm Coast and Flagler County on our route.',
   'Residential and commercial properties in Bunnell can get the same thorough standard visit we provide across Northeast Florida — mowing, string trimming, mechanical edging and blowing — plus beds, hedges, sod, yard cleanups, pressure washing, fence and dock staining, and gutter cleaning.',
   'Getting a quote is simple and free. Call John at (386) 559-1174 or Joanna at (386) 503-8096, or send a route card for a Bunnell property.'
  ]),
 ('flagler-county','Flagler County','Flagler','county',
  [('fb-lawn132','Front lawn · on the route'),('s-comm1','Commercial lawn · Flagler County'),('s-comm2','Commercial beds · fresh mulch')],
  ['palm-coast','bunnell'],
  'Lawn services in Flagler County, FL, including Palm Coast and Bunnell.',
  [
   'We also serve Flagler County. Lawn services in Palm Coast, FL, lawn services in Bunnell, FL, and lawn services in Flagler County, FL are all part of the route.',
   'We proudly serve residential and commercial properties throughout Putnam and Flagler Counties, including Palm Coast. The same standard lawn visit and property-maintenance services we provide in Putnam County are available here: mowing, string trimming, mechanical edging, blowing, landscape beds, shrub and hedge trimming, sod installation, yard cleanups, pressure washing, fence and dock staining, and gutter cleaning.',
   'From Palatka to Palm Coast, we are your local team. Estimates are free. Call John or Joanna Scarlett, or send a route card.'
  ]),
]
AREAD={a[0]:a for a in AREAS}
