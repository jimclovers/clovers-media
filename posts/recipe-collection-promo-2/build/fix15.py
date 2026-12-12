from PIL import Image,ImageDraw,ImageFont,ImageChops
im=Image.open('/tmp/rc/p15.png').convert('RGB'); d=ImageDraw.Draw(im)
BG=(253,241,222); INK=(58,34,22); MAR=(122,30,44); WH=(255,255,255)
def font(sz,bold=False):
    f=ImageFont.truetype('/tmp/rc/fonts/Cabin.ttf',sz)
    if bold: f.set_variation_by_name('Bold')
    return f
def inkbox(box,bg):
    c=im.crop(box); diff=ImageChops.difference(c,Image.new('RGB',c.size,bg)).convert('L').point(lambda v:255 if v>60 else 0)
    b=diff.getbbox(); return (box[0]+b[0],box[1]+b[1],box[0]+b[2],box[1]+b[3])
def put(x,top,t,f,col=INK):
    d.text((x-f.getbbox(t)[0], top-f.getbbox('h')[1]),t,font=f,fill=col)
P=lambda y:int((1440-y)*2)
ob=inkbox((170,P(806),1450,P(774)),BG); print('ing',ob)
d.rectangle((170,P(806),1450,P(774)),fill=BG)
put(ob[0],ob[1],"1 large slicing cucumber, sliced 1/4 inch thick",font(43))
tb=inkbox((168,P(356),1480,P(332)),WH); l1=inkbox((168,P(326),1480,P(303)),WH); l2=inkbox((168,P(301),1480,P(278)),WH); print(tb,l1,l2)
d.rectangle((160,tb[1]-8,1484,l2[3]+4),fill=WH)
put(tb[0],tb[1],"Two harvests from your dill",font(40,True))
fb=font(37)
for (b,l) in zip((l1,l2),["Dill gives you feathery leaves until it flowers, then seeds for pickles and","baking. Slice More is a burpless slicing cucumber made for these bites."]):
    print(fb.getlength(l)); put(b[0],b[1],l,fb)
# new button under the existing one
x0,x1=120,1500; by0=P(187); by1=P(134.5)
d.rounded_rectangle((x0,by0,x1,by1),radius=(by1-by0)//2,fill=MAR)
ref=inkbox((300,P(240),1320,P(200)),MAR); print('btntext',ref)
ft=font(40,True); t="Find Slice More cucumber plants at cloversgarden.com"
w=ft.getlength(t); h=ref[3]-ref[1]
top=by0+((by1-by0)-h)//2
put((x0+x1-w)/2,top,t,ft,WH)
im.save('/tmp/rc/p15-fixed.png')
