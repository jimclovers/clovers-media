import json,os,subprocess
from PIL import Image
H='/tmp/rc/hi'; O='/tmp/rc/out'; os.makedirs(O,exist_ok=True)
for p in ['33','37','27','39','28','31']:
    im=Image.open(f'{H}/q-{p}.jpg'); im.crop((0,0,1238,900)).save(f'{H}/top-{p}.jpg',quality=92)
CSS="""@font-face{font-family:Cabin;src:url(file:///tmp/rc/fonts/Cabin.ttf)}
*{margin:0;padding:0;box-sizing:border-box}body{font-family:Cabin;color:#3a2418}
.pg{position:absolute;border-radius:22px;box-shadow:0 14px 34px rgba(80,40,20,.28);object-fit:cover;object-position:top}
.lab{color:#e07a2e;font-weight:700;letter-spacing:4px;text-transform:uppercase}
.pill{display:inline-block;background:#7a1e2c;color:#fff;border-radius:60px;font-weight:700}"""
def page(w,h,inner): return f"<html><head><style>{CSS}</style></head><body><div style='position:relative;width:{w}px;height:{h}px;background:#fdf1de;overflow:hidden'>{inner}</div></body></html>"
URL='cloversgarden.com/recipebook'
V={
'e':dict(lab="New in the free collection",h1="12 new recipes<br>from the garden",s1=[('33',-5),('35',0),('36',5)],
  h2="A cheese board tree, baked ziti and Santa hats",s2=['34','37'],
  sub2="Every new recipe uses an herb, pepper or tomato you can grow.",
  h3="37 recipes now, one free download",
  items=['Christmas Tree Cheese Board','Holiday Baked Ziti','Strawberry Santa Hats','Fresh Peppermint Whipped Cream','Cranberry Habanero Glaze','Rajas con Crema','Red and Green Stuffed Peppers'],
  more="...plus 4 dill pickle recipes", dish='33', pin="12 New Recipes From the Garden", pins=['33','36'],
  pinsub="A cheese board tree, baked ziti, Santa hats and more, each made with a plant you can grow."),
'g':dict(lab="Free recipe collection",h1="Eat more from<br>your garden in 2027",s1=[('19',-5),('27',0),('39',5)],
  h2="Every recipe tells you what to grow",s2=['12','19'],
  sub2="Each page ends with a grow-your-own tip and the plant to look for this spring.",
  h3="Fresh, colorful and free",
  items=['Black-Eyed Pea Texas Caviar','Fennel and Orange Salad','Red and Green Stuffed Peppers','Roasted Red Pepper Dip','Dilly Cherry Tomatoes'],
  more="...plus 32 more garden recipes", dish='27', pin="Fresh Recipes to Grow in 2027", pins=['19','39'],
  pinsub="Salads, dips and stuffed peppers, each with a tip on growing the plant behind it."),
'f':dict(lab="Free recipe collection",h1="Quick dill pickles,<br>no canning",s1=[('28',-5),('29',0),('30',5)],
  h2="Pack a jar tonight, snack in a day or two",s2=['31','28'],
  sub2="Cucumbers, cucamelons, cherry tomatoes and pepper rings, all kept in the fridge.",
  h3="All 4 pickle recipes, free",
  items=['Classic Fresh Dill Pickles','Pickled Cucamelons','Dilly Cherry Tomatoes','Dill Pickled Pepper Rings'],
  more="...plus 33 more garden recipes", dish='28', pin="4 Quick Fridge Pickles From the Garden", pins=['28','30'],
  pinsub="Dill pickles, cucamelons, cherry tomatoes and pepper rings. No canning needed."),
}
jobs=[]
for k,v in V.items():
    os.makedirs(f'{O}/{k}',exist_ok=True)
    imgs=''.join(f"<img class='pg' src='file://{H}/q-{s}.jpg' style='top:{400 if r==0 else 430}px;left:{[25,350,675][i]}px;width:380px;height:676px;transform:rotate({r}deg);z-index:{2 if r==0 else 1}'>" for i,(s,r) in enumerate(v['s1']))
    s1=page(1080,1350,f"""<div style='position:absolute;top:70px;width:100%;text-align:center' class='lab'><span style='font-size:30px'>{v['lab']}</span></div>
<div style='position:absolute;top:120px;left:40px;right:40px;text-align:center;font-size:76px;font-weight:700;line-height:1.04'>{v['h1']}</div>{imgs}
<div style='position:absolute;bottom:50px;width:100%;text-align:center;font-size:36px;color:#7a1e2c;font-weight:700'>The Clovers Holiday Recipe Collection</div>""")
    a,b=v['s2']
    s2=page(1080,1350,f"""<div style='position:absolute;top:70px;width:100%;text-align:center' class='lab'><span style='font-size:30px'>What's inside</span></div>
<div style='position:absolute;top:120px;left:80px;right:80px;text-align:center;font-size:56px;font-weight:700;line-height:1.08'>{v['h2']}</div>
<img class='pg' src='file://{H}/q-{a}.jpg' style='top:330px;left:90px;width:420px;height:747px;transform:rotate(-2deg)'>
<img class='pg' src='file://{H}/q-{b}.jpg' style='top:360px;left:570px;width:420px;height:747px;transform:rotate(2deg)'>
<div style='position:absolute;bottom:60px;left:80px;right:80px;text-align:center;font-size:34px;line-height:1.3'>{v['sub2']}</div>""")
    li=''.join(f"<div style='font-size:36px;margin-top:14px'><span style='color:#f4b93e'>&#9679;</span>&nbsp; {x}</div>" for x in v['items'])
    s3=page(1080,1350,f"""<div style='position:absolute;top:80px;left:90px;right:90px'><div class='lab' style='font-size:30px'>Get it free</div>
<div style='font-size:66px;font-weight:700;line-height:1.05;margin-top:14px'>{v['h3']}</div>
<div style='margin-top:26px'>{li}<div style='font-size:36px;margin-top:14px;color:#8a6a55'>{v['more']}</div></div></div>
<img src='file://{H}/top-{v['dish']}.jpg' style='position:absolute;right:60px;top:{770 if len(v['items'])>5 else 700}px;width:420px;height:305px;object-fit:cover;border-radius:20px;box-shadow:0 8px 20px rgba(80,40,20,.2)'>
<div style='position:absolute;bottom:80px;width:100%;text-align:center'><div class='pill' style='font-size:40px;padding:28px 56px'>Sign up and download it free</div>
<div style='font-size:36px;margin-top:22px;color:#7a1e2c;font-weight:700'>{URL}</div></div>""")
    p1,p2=v['pins']
    pin=page(1000,1500,f"""<div style='position:absolute;top:60px;width:100%;text-align:center' class='lab'><span style='font-size:30px'>Free download</span></div>
<div style='position:absolute;top:110px;left:50px;right:50px;text-align:center;font-size:{80 if len(v['pin'])<34 else 66}px;font-weight:700;line-height:1.02'>{v['pin']}</div>
<img class='pg' src='file://{H}/q-{p1}.jpg' style='top:390px;left:70px;width:420px;height:747px;transform:rotate(-2deg)'>
<img class='pg' src='file://{H}/q-{p2}.jpg' style='top:410px;left:510px;width:420px;height:747px;transform:rotate(2deg)'>
<div style='position:absolute;bottom:60px;left:60px;right:60px;text-align:center'><div style='font-size:34px;line-height:1.3'>{v['pinsub']}</div>
<div class='pill' style='font-size:34px;padding:22px 44px;margin-top:22px'>Get the free collection</div></div>""")
    for n,h,w,hh in [('1',s1,1080,1350),('2',s2,1080,1350),('3',s3,1080,1350),('pin',pin,1000,1500)]:
        open(f'{O}/{k}/{n}.html','w').write(h); jobs.append([f'{O}/{k}/{n}.html',f'{O}/{k}/{n}.png',w,hh])
json.dump(jobs,open(f'{O}/jobs.json','w'))
