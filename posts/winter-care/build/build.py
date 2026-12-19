import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
W, H = 1080, 1350
BG=(253,240,221); ORANGE=(216,120,47); BROWN=(58,36,20); MAROON=(123,30,43); GOLD=(243,189,69); TXT=(54,36,24); GREEN=(62,110,58); CARD=(255,250,240)
FONT='/tmp/wc/fonts/fonts/Cabin.ttf'; IMG='/tmp/wc/img'
def F(s,w='Regular'):
    f=ImageFont.truetype(FONT,s); f.set_variation_by_name(w); return f
CROPS={'psagehealthy':(0,0,1600,1300),'tsagehealthy':(0,0,1600,1300),'hidcont':(0,0,1600,1300),'gsagecont':(0,0,1600,1300),'gsagehealthy':(0,0,1600,1300),'thymehealthy':(0,0,1600,1300),'thymecont':(0,0,1600,1300),'silvercont':(0,330,1230,1300),'silvertwo':(0,0,1600,1300),'pmhealthy':(0,0,1600,1300),'mintcont':(0,0,1600,1300),'pepready':(0,0,1600,1300),'peproots':(0,0,1600,1270),'bbqcont':(0,0,1600,1300),'bbqhealthy':(0,0,1600,1300),'trailcont':(0,0,1600,1300),'trailhealthy':(0,0,1600,1300),'roots':(0,260,1600,1600)}
def photo(n):
    im=Image.open(f'{IMG}/{n}.jpg').convert('RGB')
    if n in CROPS: im=im.crop(CROPS[n])
    return im
def rounded(im,size,r,centering=(0.5,0.5),contain=False):
    if contain=='blur':
        from PIL import ImageFilter, ImageEnhance
        bg=ImageOps.fit(im,size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(28)); bg=ImageEnhance.Brightness(bg).enhance(0.9)
        c=im.copy(); c.thumbnail(size,Image.LANCZOS); bg.paste(c,((size[0]-c.width)//2,(size[1]-c.height)//2)); im=bg
    elif contain:
        bg=Image.new('RGB',size,(255,255,255)); c=im.copy(); c.thumbnail(size,Image.LANCZOS)
        bg.paste(c,((size[0]-c.width)//2,(size[1]-c.height)//2)); im=bg
    else:
        im=ImageOps.fit(im,size,Image.LANCZOS,centering=centering)
    m=Image.new('L',size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,size[0]-1,size[1]-1),r,fill=255); return im,m
def wrap(d,text,font,maxw):
    out=[]
    for para in text.split('\n'):
        cur=''
        for w in para.split():
            t=(cur+' '+w).strip()
            if d.textlength(t,font=font)<=maxw: cur=t
            else: out.append(cur); cur=w
        out.append(cur)
    return out
def spaced(d,xy,text,font,fill,sp):
    ws=[d.textlength(c,font=font) for c in text]; x=xy[0]-(sum(ws)+sp*(len(text)-1))/2
    for c,w in zip(text,ws): d.text((x,xy[1]),c,font=font,fill=fill); x+=w+sp
def logo(img,cx,y,w=240):
    lg=Image.open('/tmp/wc/logo.png').convert('RGBA'); h=int(lg.height*w/lg.width); lg=lg.resize((w,h),Image.LANCZOS); img.paste(lg,(cx-w//2,y),lg)
def footer(d,txt):
    d.text((W/2,1290),txt,font=F(30,'Medium'),fill=ORANGE,anchor='ma')

def cover(s):
    img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
    if s.get('split'):
        a,b=s['split']
        for i,(nm,lab,col) in enumerate([(a,s['labels'][0],MAROON),(b,s['labels'][1],GREEN)]):
            p,m=rounded(photo(nm),(470,600),30,(0.5,0.4)); x=60+i*490; img.paste(p,(x,60),m)
            lf=F(34,'Bold'); lw=d.textlength(lab,font=lf)
            d.rounded_rectangle((x+20,600,x+20+lw+40,650),25,fill=col); d.text((x+40+lw/2,625),lab,font=lf,fill='white',anchor='mm')
    else:
        p,m=rounded(photo(s['photo']),(960,600),36,(0.5,0.35),s.get('contain',False)); img.paste(p,(60,60),m)
    # kicker pill on photo
    kf=F(30,'Bold'); k=s['kicker']; kw=d.textlength(k,font=kf)+30*len(k)*0
    spaced(d,(W/2,705),k,F(34,'SemiBold'),ORANGE,5)
    f=F(74,'SemiBold'); lines=wrap(d,s['head'],f,960); y=760
    for ln in lines: d.text((W/2,y),ln,font=f,fill=BROWN,anchor='ma'); y+=86
    y+=14; bf=F(40)
    for ln in wrap(d,s['sub'],bf,900): d.text((W/2,y),ln,font=bf,fill=TXT,anchor='ma'); y+=52
    assert y<1240,y
    sf=F(38,'Medium'); st=s.get('swipe','Swipe for 6 steps'); sw=d.textlength(st,font=sf); x0=W/2-(sw+70)/2
    d.text((x0,1255),st,font=sf,fill=ORANGE); ax=x0+sw+18; ay=1280
    d.line((ax,ay,ax+44,ay),fill=ORANGE,width=5); d.polygon([(ax+52,ay),(ax+34,ay-13),(ax+34,ay+13)],fill=ORANGE)
    return img

def steps(s,idx,total):
    img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
    p,m=rounded(photo(s['photo']),(960,560),36,s.get('center',(0.5,0.5)),s.get('contain',False)); img.paste(p,(60,50),m)
    y=665
    for n,title,body in s['steps']:
        r=40; cx=60+r; cy=y+r
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=MAROON); d.text((cx,cy),str(n),font=F(46,'Bold'),fill='white',anchor='mm')
        tf=F(56,'SemiBold'); tx=160
        for ln in wrap(d,title,tf,860): d.text((tx,y+6),ln,font=tf,fill=BROWN); y+=62
        y+=10; bf=F(40)
        for ln in wrap(d,body,bf,860): d.text((tx,y),ln,font=bf,fill=TXT); y+=52
        y+=40
    assert y<1270,(idx,y)
    footer(d,f'{idx} of {total}')
    return img

def diag(s,idx,total):
    img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
    spaced(d,(W/2,60),'QUICK CHECK',F(34,'SemiBold'),ORANGE,5)
    d.text((W/2,112),s['head'],font=F(66,'SemiBold'),fill=BROWN,anchor='ma')
    L=s.get('col_labels',('TOO WET','TOO DRY')); cols=[(L[0],MAROON,s['wet']),(L[1],GREEN,s['dry'])]
    for i,(lab,col,items) in enumerate(cols):
        x0=60+i*490; x1=x0+470; y0=230; y1=880
        d.rounded_rectangle((x0,y0,x1,y1),30,fill=CARD,outline=col,width=5)
        d.rounded_rectangle((x0,y0,x1,y0+90),30,fill=col); d.rectangle((x0,y0+60,x1,y0+90),fill=col)
        d.text(((x0+x1)/2,y0+45),lab,font=F(44,'Bold'),fill='white',anchor='mm')
        y=y0+125; bf=F(38)
        for it in items:
            d.ellipse((x0+30,y+14,x0+46,y+30),fill=col)
            for ln in wrap(d,it,bf,370): d.text((x0+62,y),ln,font=bf,fill=TXT); y+=48
            y+=24
        assert y<y1,(lab,y)
    p,m=rounded(photo(s.get('diag_photo','roots')),(340,340),24,(0.5,0.4)); img.paste(p,(60,915),m)
    y=925; tf=F(46,'SemiBold'); bf=F(38)
    for ln in wrap(d,s['roots_t'],tf,600): d.text((430,y),ln,font=tf,fill=BROWN); y+=56
    y+=6
    for ln in wrap(d,s['roots_b'],bf,600): d.text((430,y),ln,font=bf,fill=TXT); y+=50
    assert y<1270,y
    footer(d,f'{idx} of {total}')
    return img

def cta(s):
    img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
    p,m=rounded(photo(s['photo']),(960,520),36,(0.5,0.5)); img.paste(p,(60,60),m)
    spaced(d,(W/2,630),'WANT MORE GARDEN HELP?',F(34,'SemiBold'),ORANGE,5)
    f=F(68,'SemiBold'); y=685
    for ln in s.get('head2',['Get our free','gardening guides']): d.text((W/2,y),ln,font=f,fill=BROWN,anchor='ma'); y+=80
    y+=14; bf=F(38)
    for ln in wrap(d,s['body'],bf,900): d.text((W/2,y),ln,font=bf,fill=TXT,anchor='ma'); y+=50
    y+=30; pf=F(52,'SemiBold'); t='cloversgarden.com/freebook'; tw=d.textlength(t,font=pf)
    d.rounded_rectangle((W/2-tw/2-50,y,W/2+tw/2+50,y+90),45,fill=GOLD); d.text((W/2,y+45),t,font=pf,fill=BROWN,anchor='mm')
    d.text((W/2,y+115),'Save this so you have it all winter',font=F(34,'Medium'),fill=ORANGE,anchor='ma')
    logo(img,W//2,1225,240)
    return img

if __name__=='__main__':
    import importlib.util; spec=importlib.util.spec_from_file_location('s',sys.argv[1]); S=importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
    out=sys.argv[2]; os.makedirs(out,exist_ok=True)
    sl=S.SLIDES; total=len(sl)-2; imgs=[]
    for i,s in enumerate(sl):
        t=s['type']
        im=cover(s) if t=='cover' else cta(s) if t=='cta' else diag(s,i,total) if t=='diag' else steps(s,i,total)
        im.save(f'{out}/{i+1}.jpg',quality=92); imgs.append(im)
    # contact sheet
    th=[im.resize((360,450)) for im in imgs]; sh=Image.new('RGB',(360*min(4,len(th))+10*3,450*((len(th)+3)//4)+10),(255,255,255))
    for i,im in enumerate(th): sh.paste(im,((i%4)*370,(i//4)*460))
    sh.save(f'{out}/preview.jpg',quality=88); print('ok')
