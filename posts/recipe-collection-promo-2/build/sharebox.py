import pypdf,io
from reportlab.pdfgen import canvas
from pypdf.generic import DictionaryObject,NameObject,ArrayObject,FloatObject,TextStringObject,NumberObject
S=1080/810
w=pypdf.PdfWriter(clone_from='/tmp/rc/new3.pdf')
def overlay(pi,png,x,y,wpx,hpx,link=None):
    buf=io.BytesIO(); cv=canvas.Canvas(buf,pagesize=(810,1440))
    cv.drawImage(png,x/S,1440-(y+hpx)/S,wpx/S,hpx/S,mask='auto'); cv.save(); buf.seek(0)
    pg=w.pages[pi]; pg.merge_page(pypdf.PdfReader(buf).pages[0])
    if link:
        (lx,ly,lw,lh),url=link
        a=DictionaryObject({NameObject('/Type'):NameObject('/Annot'),NameObject('/Subtype'):NameObject('/Link'),
          NameObject('/Rect'):ArrayObject([FloatObject(lx/S),FloatObject(1440-(ly+lh)/S),FloatObject((lx+lw)/S),FloatObject(1440-ly/S)]),
          NameObject('/Border'):ArrayObject([NumberObject(0)]*3),
          NameObject('/A'):DictionaryObject({NameObject('/S'):NameObject('/URI'),NameObject('/URI'):TextStringObject(url)})})
        if '/Annots' not in pg: pg[NameObject('/Annots')]=ArrayObject()
        pg['/Annots'].append(w._add_object(a))
U='https://cloversgarden.com/pages/recipe-collection?utm_source=recipe_collection&utm_medium=pdf&utm_campaign=recipe_signup&utm_content='
ch=182.27; bh=395.09
overlay(0,'/tmp/rc/share/cover.png',120,1560,840,ch,((120,1560,840,ch),U+'share_cover'))
import json,sys
bt=json.loads(sys.argv[1])
overlay(39,'/tmp/rc/share/back.png',80,1305,920,bh,((80+bt['x'],1305+bt['y']-400,bt['width'],bt['height']),U+'share_back'))
# open one page at a time, fit to window
w._root_object[NameObject('/PageLayout')]=NameObject('/SinglePage')
w._root_object[NameObject('/OpenAction')]=ArrayObject([w.pages[0].indirect_reference,NameObject('/Fit')])
w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
w.write('/tmp/rc/new4.pdf')
