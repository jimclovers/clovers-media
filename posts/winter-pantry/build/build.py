import sys; sys.path.insert(0,'/tmp/wcb')
from build import *
from PIL import Image, ImageDraw
D='/tmp/wp/d'
def drawing(n,size,r=24):
    im=Image.open(f'{D}/{n}.png').convert('RGB')
    return rounded(im,size,r,contain='blur')
def wrapw(d,t,f,w):
    out=[];cur=''
    for wd in t.split():
        tt=(cur+' '+wd).strip()
        if d.textlength(tt,font=f)<=w: cur=tt
        else: out.append(cur); cur=wd
    out.append(cur); return out
ROWS=[('cone','Purple Coneflower','Goldfinches pick the seeds from the spiky cones all winter. Small native bees can nest in the old stems.'),
 ('bes','Black-Eyed Susan','The dark seed heads are a winter snack for finches and other seed-eating birds.'),
 ('sedum','Sedum Autumn Joy','Big rusty seed heads catch frost and snow and look good right through winter.'),
 ('beebalm','Bee Balm','Small carpenter bees nest inside the stems. If the leaves had powdery mildew, cut those and toss them.'),
 ('rsage','Russian Sage','Silver stems hold snow that helps insulate the plant. Prune in spring when new buds show.')]
def infographic(Wd,Ht,top,rowh,imgw,tsize,bsize,tip=True):
    img=Image.new('RGB',(Wd,Ht),BG); d=ImageDraw.Draw(img)
    spaced(d,(Wd/2,top),"DON'T CUT THESE BACK YET",F(30,'SemiBold'),ORANGE,5)
    d.text((Wd/2,top+44),"Your Garden's Winter Pantry",font=F(int(Wd*0.062),'SemiBold'),fill=BROWN,anchor='ma')
    d.text((Wd/2,top+44+int(Wd*0.062)+22),"Food for birds, homes for bees, beauty in the frost",font=F(32,'Medium'),fill=MAROON,anchor='ma')
    y=top+44+int(Wd*0.062)+22+70; ih=int(imgw*9/16); m=40
    for n,name,fact in ROWS:
        d.rounded_rectangle((m,y,Wd-m,y+rowh-14),26,fill=CARD)
        p,mk=drawing(n,(imgw,ih)); py=y+(rowh-14-ih)//2; img.paste(p,(m+12,py),mk)
        tx=m+12+imgw+26; tw=Wd-m-18-tx
        nf=F(tsize,'SemiBold'); bf=F(bsize)
        lines=wrapw(d,fact,bf,tw); th=tsize+10+len(lines)*(bsize+8)
        ty=y+(rowh-14-th)//2
        d.text((tx,ty),name,font=nf,fill=ORANGE); ty+=tsize+10
        for ln in lines: d.text((tx,ty),ln,font=bf,fill=TXT); ty+=bsize+8
        assert ty<y+rowh-14,(name,ty)
        y+=rowh
    if tip:
        d.rounded_rectangle((m,y,Wd-m,y+86),43,fill=GREEN)
        d.text((Wd/2,y+43),"Spring tip: leave 12 to 24 inches of stem for nesting bees",font=F(30,'SemiBold'),fill=(255,255,255),anchor='mm')
        y+=86
    return img,d,y
# slide 1
img,d,y=infographic(W,H,46,186,300,34,25)
logo(img,W//2,y+16,150); print('s1 y',y); img.save('/tmp/wp/out/1.jpg',quality=92)
# slide 2: spring how-to
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
p,mk=drawing('beebalm',(960,540),36); img.paste(p,(60,60),mk)
spaced(d,(W/2,650),'WHEN SPRING COMES',F(32,'SemiBold'),ORANGE,5)
d.text((W/2,700),'Cut back the bee-friendly way',font=F(56,'SemiBold'),fill=BROWN,anchor='ma')
steps_=[('1','Wait until late winter or early spring to cut.'),('2','Cut stems back to 12 to 24 inches tall.'),('3','Leave the stubs. Small bees nest in them, and new leaves soon hide them.')]
yy=800; bf=F(36)
for num,t in steps_:
    d.ellipse((90,yy,150,yy+60),fill=MAROON); d.text((120,yy+30),num,font=F(36,'SemiBold'),fill=(255,255,255),anchor='mm')
    ls=wrapw(d,t,bf,820)
    for i,ln in enumerate(ls): d.text((180,yy+8+i*48),ln,font=bf,fill=TXT)
    yy+=max(60,len(ls)*48)+34
print('s2 y',yy); assert yy<1170
logo(img,W//2,1240,200); img.save('/tmp/wp/out/2.jpg',quality=92)
# slide 3: CTA
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
p,mk=drawing('cone',(960,540),36); img.paste(p,(60,60),mk)
spaced(d,(W/2,650),'PLANT FOR BIRDS AND BEES',F(32,'SemiBold'),ORANGE,5)
f=F(66,'SemiBold'); yy=700
for ln in ['Get A Garden Full of Wings','free with 3 more guides']: d.text((W/2,yy),ln,font=f if ln[0]=='G' else F(50,'Medium'),fill=BROWN,anchor='ma'); yy+=82
yy+=6
for ln in wrapw(d,'Pollinator plants, seed starting, peppers and mosquito plants. Enter your email and all four open right away.',F(36),900): d.text((W/2,yy),ln,font=F(36),fill=TXT,anchor='ma'); yy+=48
yy+=26; pf=F(52,'SemiBold'); t='cloversgarden.com/freebook'; tw=d.textlength(t,font=pf)
d.rounded_rectangle((W/2-tw/2-50,yy,W/2+tw/2+50,yy+90),45,fill=GOLD); d.text((W/2,yy+45),t,font=pf,fill=BROWN,anchor='mm')
d.text((W/2,yy+112),'Save this for your spring cleanup',font=F(34,'Medium'),fill=ORANGE,anchor='ma')
print('s3 y',yy+150); logo(img,W//2,1250,200); img.save('/tmp/wp/out/3.jpg',quality=92)
# pin 1000x1500
img,d,y=infographic(1000,1500,50,210,340,34,26)
yy=y+22; t='Free garden guides: cloversgarden.com/freebook'; d.text((500,yy),t,font=F(32,'SemiBold'),fill=BROWN,anchor='ma')
logo(img,500,1452,140); print('pin y',yy); img.save('/tmp/wp/out/pin.jpg',quality=92)
# Facebook single image (FB crops multi-photo posts): infographic + guides link
img,d,y=infographic(W,H,44,178,285,34,25)
d.text((W/2,y+18),'Free garden guides: cloversgarden.com/freebook',font=F(34,'SemiBold'),fill=BROWN,anchor='ma')
logo(img,W//2,y+72,140); print('fb y',y); img.save('/tmp/wp/out/fb-single.jpg',quality=92)
