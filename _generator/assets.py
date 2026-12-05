# photo plan: key -> (source, alt, category)  categories: lawn, beds, shrubs, cleanup, wash, hard, gear, comm
import os, json
from PIL import Image, ImageFilter, ImageDraw, ImageOps
P='/workspace/simplesolutions/photos/'
S=P+'site/2026_0'; G=P+'google/'; F=P+'fb/'
PHOTOS={
 'hero-lake':(G+'g10.jpg','Freshly mowed lakefront lawn running down to the St. Johns River','lawn'),
 'house-stripes':(G+'g14.jpg','Mowed and edged front lawn of a stucco home with palms','lawn'),
 'pool-rock':(G+'g07.jpg','Pool deck framed by fresh decorative rock beds and trimmed palms','beds'),
 'fountain':(G+'g08.jpg','Round paver fountain circle with manicured lawn and trimmed hedges','beds'),
 'shrub-mulch':(G+'g09.jpg','Rounded shrub trimmed tight over a fresh bed of red mulch','shrubs'),
 'forsale-lawn':(G+'g11.jpg','Mowed lawn and cleaned-up driveway edge at a ranch home','lawn'),
 'fence-stain':(G+'g12.jpg','Wood privacy fence freshly stained a warm cedar tone','wash'),
 'hedge-wall':(G+'g13.jpg','Long privacy hedge sheared flat and square','shrubs'),
 'mobile-lawn':(G+'g15.jpg','Cleared and mowed lot in front of a manufactured home','cleanup'),
 'topiary':(G+'g16.jpg','Shaped tree and clipped shrubs in front of a two-story home','shrubs'),
 'cream-house':(G+'g18.jpg','Red mulch beds and new plantings along a cream-colored home','beds'),
 'cream-side':(G+'g19.jpg','Side yard of a cream-colored home with fresh mulch beds','beds'),
 'shutters-bed':(G+'g20.jpg','New flower bed with red mulch along a white house with black shutters','beds'),
 'mulch-curve':(G+'g21.jpg','Curved red mulch bed with new plants beside a walkway','beds'),
 's-stripes':(S+'4_20180905-185529_orig.jpg','Striped, freshly mowed backyard lawn with a fence line','lawn'),
 's-lake':(S+'4_20180911-170343_orig.jpg','Lakefront lawn mowed down to the water','lawn'),
 's-pool':(S+'4_20181010-101228_orig.jpg','Mowed lawn beside a pool deck and white fence','lawn'),
 's-whitefence':(S+'4_20190907-100520_orig.jpg','Wide mowed lawn with trees along a white fence','lawn'),
 's-twostory':(S+'4_20190916-143122_orig.jpg','Mowed lawn behind two-story lakeside homes','lawn'),
 's-ranch':(S+'4_20190916-143129_orig.jpg','Mowed back lawn of a two-story home with a picket fence','lawn'),
 's-front':(S+'4_20190916-143136_orig.jpg','Edged front lawn and driveway of a two-story home','lawn'),
 's-mulch-drive':(S+'4_20210315-132842_orig.jpg','Fresh red mulch bed with tropical plants along a driveway','beds'),
 's-mulch-trop':(S+'4_20210315-134839_orig.jpg','Red mulch bed with ti plants and palms by a front walk','beds'),
 's-path':(S+'4_20210326-170440_orig.jpg','Large mowed lawn with a paved path','lawn'),
 's-house':(S+'4_20210529-120839_orig.jpg','Mowed front lawn with trimmed shrubs at a brick home','lawn'),
 's-field':(S+'4_20210608-114504_orig.jpg','Wide open lawn mowed short under palms','lawn'),
 's-hedge1':(S+'4_20210717-100922_orig.jpg','Tall hedge trimmed into a clean straight wall','shrubs'),
 's-hedge2':(S+'4_20210717-130548_orig.jpg','Hedge row sheared square along a lawn','shrubs'),
 's-comm1':(S+'4_20210911-114226_orig.jpg','Commercial office building with mowed lawn and red mulch beds','comm'),
 's-comm2':(S+'4_20210911-114300_orig.jpg','Shrub beds and mulch along a commercial building','comm'),
 's-palm':(S+'4_20211008-142127_orig.jpg','Mowed lawn with a palm tree under storm clouds','lawn'),
 's-hedge-drive':(S+'4_20220505-091809_orig.jpg','Overgrown driveway hedges trimmed back','shrubs'),
 's-hedge-tall':(S+'4_20220505-105806_orig.jpg','Tall driveway hedge trimmed flat','shrubs'),
 's-fountain2':(S+'5_20190914_135645.jpg','Fountain circle, mowed lawn and trimmed hedges at a large home','beds'),
 's-paver1':(S+'5_20210507_134834.jpg','Compacting the base for a backyard paver patio','hard'),
 's-paver2':(S+'5_20210508_150221.jpg','Laying pavers for a backyard patio','hard'),
 's-paver3':(S+'5_20210515_162403.jpg','Finished paver patio with a gazebo','hard'),
 's-lawn22':(S+'5_20210722_102414.jpg','Mowed front lawn with trimmed shrubs','lawn'),
 's-lawn23':(S+'5_20210804_141651.jpg','Mowed lawn and palms in front of a home','lawn'),
 's-fence':(S+'5_20220109_152405.jpg','Wood shadowbox fence after staining','wash'),
 's-dock1':(S+'5_20220207_122325.jpg','Wooden dock on the river before staining','wash'),
 's-dock2':(S+'5_20220207_165838.jpg','Wooden dock after staining','wash'),
 's-lawn30':(S+'5_20220330_093302.jpg','Mowed corner lot lawn','lawn'),
 's-lawn31':(S+'5_20220409_162457.jpg','Open field mowed short','lawn'),
 's-lawn32':(S+'5_20220418_111329.jpg','Mowed lawn in front of a blue two-story home','lawn'),
 's-lawn33':(S+'5_20220510_171959-rotated.jpg','Lakeside lawn mowed down to a boat lift','lawn'),
 's-lawn34':(S+'5_20220511_112810.jpg','Mowed front lawn at a newer home','lawn'),
 's-lawn35':(S+'5_20220519_141623.jpg','Lakefront lawn with a flag and walkway','lawn'),
 's-lawn36':(S+'5_20220608_133035.jpg','Edged front lawn of a stucco home','lawn'),
 # before/after pairs
 'ba-sod-b':(S+'4_20200303-125607_orig.jpg','Fenced yard of bare dirt before sod','pair'),
 'ba-sod-a':(S+'4_20200303-161112_orig.jpg','The same fenced yard after new sod was laid','pair'),
 'ba-rock-b':(S+'4_20200222-104242_orig.jpg','Weedy bed beside a screened porch before','pair'),
 'ba-rock-a':(S+'4_20200222-143756_orig.jpg','The same spot finished with edging and decorative rock','pair'),
 'ba-yard-b':(S+'4_20191017-104043_orig.jpg','Back yard with a fresh stump and torn-up ground','pair'),
 'ba-yard-a':(S+'4_20191017-122343_orig.jpg','The same back yard cleaned up and mowed','pair'),
 'ba-lot-b':(S+'5_20210918_100013-rotated.jpg','Overgrown lot with tall weeds','pair'),
 'ba-lot-a':(S+'5_20210918_135542-rotated.jpg','The same lot cut down and cleared','pair'),
 'ba-brush-b':(S+'5_20211209_093921.jpg','Overgrown brush along a property line','pair'),
 'ba-brush-a':(S+'5_20211209_115854.jpg','The same property line cleared of brush','pair'),
 'ba-hedge-b':(S+'4_20220527-100225_orig.jpg','Overgrown shrubs against a gray house','pair'),
 'ba-hedge-a':(S+'4_20220527-120132_orig.jpg','The same shrubs trimmed into a neat hedge','pair'),
 'ba-bed-b':(S+'5_20210619_093003.jpg','Front bed being planted beside a white house','pair'),
 'ba-bed-a':(S+'5_20210619_190949.jpg','The same front bed finished with red mulch','pair'),
 # facebook
 'fb-sign':(F+'f039.jpg','Simple Solutions trailer sign: commercial and residential, free estimates','gear'),
 'fb-mower':(F+'f040.jpg','Commercial stand-on mower loaded on the trailer','gear'),
 'fb-bobcat':(F+'f033.jpg','Skid steer loading tree debris into a dump trailer','cleanup'),
 'fb-tree':(F+'f051.jpg','Cutting up a fallen tree trunk during a cleanup','cleanup'),
 'fb-climb':(F+'f052.jpg','Crew member taking down a dead tree in sections','cleanup'),
 'fb-debris':(F+'f034.jpg','Uprooted palm and debris ready for haul-off','cleanup'),
 'fb-lot':(F+'f009.jpg','Cleared lot after a brush cleanup','cleanup'),
 'fb-dock-lawn':(F+'f036.jpg','Lawn mowed down to a long dock on the river','lawn'),
 'fb-lake-palms':(F+'f043.jpg','Riverfront lawn with palms and a boat house','lawn'),
 'fb-river':(F+'f112.jpg','Riverfront lawn mowed down to the dock','lawn'),
 'fb-flagstone':(F+'f131.jpg','Flagstone path and trimmed beds on a riverfront lawn','beds'),
 'fb-palms-dock':(F+'f115.jpg','Palms and mowed lawn along the river','lawn'),
 'fb-paver-walk':(F+'f041.jpg','Paver walkway and fresh mulch bed at a front porch','hard'),
 'fb-pavers':(F+'f045.jpg','Square concrete pavers set in pea gravel along a house','hard'),
 'fb-wisteria':(F+'f057.jpg','Wisteria in bloom in a cared-for yard','beds'),
 'fb-azalea':(F+'f058.jpg','Pink azalea in a fresh bed beside a home','beds'),
 'fb-ring':(F+'f060.jpg','New shrub in a round mulch ring','beds'),
 'fb-pathbed':(F+'f066.jpg','Paver path with new plants and dark mulch','beds'),
 'fb-bed118':(F+'f118.jpg','Fresh mulch bed with plants and a garden statue','beds'),
 'fb-bed120':(F+'f120.jpg','Red-leaf plants in a fresh mulch bed by a driveway','beds'),
 'fb-bed123':(F+'f123.jpg','Mulch bed with new plants along a walkway','beds'),
 'fb-bed125':(F+'f125.jpg','Newly planted side-yard bed with landscape lights','beds'),
 'fb-bed128':(F+'f128.jpg','Shrub trimmed round over a dark mulch bed','shrubs'),
 'fb-bed129':(F+'f129.jpg','Palm in a fresh mulch ring and curved bed','beds'),
 'fb-bed130':(F+'f130.jpg','Low plantings in a mulch bed under a window','beds'),
 'fb-hedge135':(F+'f135.jpg','Tall hedge trimmed square beside a shed','shrubs'),
 'fb-hedge138':(F+'f138.jpg','Sheared hedges framing a brick path','shrubs'),
 'fb-hedge100':(F+'f100.jpg','Trimmed hedge along a side yard','shrubs'),
 'fb-lawn13':(F+'f013.jpg','Mowed front lawn at a gray stucco home','lawn'),
 'fb-lawn16':(F+'f016.jpg','Mowed lawn at a tan ranch home','lawn'),
 'fb-lawn18':(F+'f018.jpg','Fresh-cut stripes on a front lawn','lawn'),
 'fb-lawn22':(F+'f022.jpg','Mowed lawn with a sprinkler head and two homes','lawn'),
 'fb-lawn24':(F+'f024.jpg','Mowed lawn and trimmed hedge at a brick home','lawn'),
 'fb-lawn26':(F+'f026.jpg','Mowed back lawn with a storage shed','lawn'),
 'fb-lawn31':(F+'f031.jpg','Mowed lawn along a curved walkway','lawn'),
 'fb-lawn32':(F+'f032.jpg','Edged walkway through a mowed lawn','lawn'),
 'fb-lawn37':(F+'f037.jpg','Mowed front lawn of a stucco home','lawn'),
 'fb-lawn56':(F+'f056.jpg','Wide mowed lawn at a brick ranch home','lawn'),
 'fb-lawn103':(F+'f103.jpg','Mowed lawn with a mailbox at a ranch home','lawn'),
 'fb-lawn104':(F+'f104.jpg','Mowed lawn at a green-roof home','lawn'),
 'fb-lawn117':(F+'f117.jpg','Edged walkway and mowed lawn with palms','lawn'),
 'fb-lawn132':(F+'f132.jpg','Curved sidewalk and edged lawn','lawn'),
 'fb-lawn133':(F+'f133.jpg','Edged driveway through a mowed lawn','lawn'),
}
OUT='site/assets/img'
def prep(k,src):
  im=ImageOps.exif_transpose(Image.open(src)).convert('RGB')
  if k=='fb-sign':
    w,h=im.size; s=w/819
    box=(0,int(370*s),int(110*s),int(475*s)); reg=im.crop(box).filter(ImageFilter.GaussianBlur(14)); im.paste(reg,box)
  if k=='forsale-lawn':
    w,h=im.size; im=im.crop((int(w*0.06),0,w,h))
  if k=='fb-bobcat':
    w,h=im.size; s=w/752
    box=(int(488*s),int(362*s),int(552*s),int(408*s)); reg=im.crop(box).filter(ImageFilter.GaussianBlur(10)); im.paste(reg,box)
  return im
def export():
  os.makedirs(OUT,exist_ok=True); SIZES={}
  for k,(src,alt,cat) in PHOTOS.items():
    im=prep(k,src); W,H=im.size; ws=[]
    for tw in (640,1200,2000):
      if tw>W and ws: break
      t=min(tw,W); r=im.resize((t,round(H*t/W)),Image.LANCZOS) if t<W else im
      r.save(f'{OUT}/{k}-{t}.webp',quality=80,method=5); ws.append(t)
      if t==W: break
    SIZES[k]=(ws,W,H)
  return SIZES
if __name__=='__main__':
  s=export(); json.dump(s,open('sizes.json','w')); print(len(s))
