import pypdf, pypdfium2 as pdfium, io
from PIL import Image, ImageDraw, ImageFilter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
SRC='/tmp/rc/new2.pdf'; OUT='/tmp/rc/new3.pdf'
CREAM=(253,241,222)
doc=pdfium.PdfDocument(SRC)
w=pypdf.PdfWriter(clone_from=SRC)
S=1080/810
log=[]
for p in list(range(3,24))+list(range(28,40)):
    im=doc[p-1].render(scale=S).to_pil().convert('RGB')
    tp=doc[p-1].get_textpage(); n=tp.count_chars()
    ys=[tp.get_charbox(i)[3] for i in range(n) if tp.get_text_range(i,1).strip()]
    top=(1440-max(ys))*S if ys else 560
    top=int(top)
    if p==15: top=505
    band=top-22
    CREAM=im.getpixel((6,700))
    # hero composited on cream with soft edges
    h=Image.open(f'/tmp/rc/hero/{p}.jpg').convert('RGB')
    cs=[h.getpixel((x,y)) for x in (10,h.width-11) for y in (10,h.height-11)]
    mean=[sum(c[i] for c in cs)/4 for i in range(3)]
    k=[CREAM[i]/max(mean[i],1) for i in range(3)]
    h=Image.merge('RGB',[ch.point(lambda v,kk=k[i]:min(255,int(v*kk))) for i,ch in enumerate(h.split())])
    m=Image.new('L',h.size,0); d=ImageDraw.Draw(m); e=int(h.width*0.025)
    d.rectangle((e,e,h.width-e,h.height-e),fill=255); m=m.filter(ImageFilter.GaussianBlur(e/2))
    c=Image.new('RGB',h.size,CREAM); c.paste(h,(0,0),m)
    c=c.resize((1200,int(1200*h.height/h.width)))
    bw=1080; bh=band-10
    sc=min(bw/c.width, bh/c.height); iw,ih=c.width*sc, c.height*sc
    ix=(1080-iw)/2; iy=10+(bh-ih)/2
    buf=io.BytesIO(); cv=canvas.Canvas(buf,pagesize=(810,1440))
    cv.setFillColorRGB(*[v/255 for v in CREAM]); cv.rect(0,1440-band/S,810,band/S,stroke=0,fill=1)
    jb=io.BytesIO(); c.save(jb,'JPEG',quality=78); jb.seek(0)
    cv.rect(650/S,1440-540/S,(1080-650)/S,(540-band)/S+1,stroke=0,fill=1)
    cv.drawImage(ImageReader(jb), ix/S, 1440-(iy+ih)/S, iw/S, ih/S)
    cv.save(); buf.seek(0)
    w.pages[p-1].merge_page(pypdf.PdfReader(buf).pages[0])
    log.append((p,top,round(iw),round(ih)))
w.write(OUT); print(log)
