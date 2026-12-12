import pypdf,io
from PIL import Image
from pypdf.generic import DictionaryObject,NameObject,ArrayObject,FloatObject,TextStringObject,NumberObject
im=Image.open('/tmp/rc/p15-fixed.png').convert('RGB')
buf=io.BytesIO(); im.save(buf,'PDF',resolution=144,quality=85); buf.seek(0)
newp=pypdf.PdfReader(buf).pages[0]
w=pypdf.PdfWriter(clone_from='/tmp/rc/new.pdf')
old=w.pages[14]
newp_w=w.insert_page(newp,14) if False else None
# replace content of old page with image page content
pg=w.pages[14]
imgpage=w.add_page(newp); w.remove_page(len(w.pages)-1)  # register objects
pg[NameObject('/Resources')]=imgpage['/Resources']
pg.replace_contents(imgpage.get_contents())
pg.mediabox=imgpage.mediabox
print(pg.mediabox)
url='https://cloversgarden.com/products/cucumber-slice-more-two-live-plants-non-gmo-burpless-high-yield-disease-resistant?utm_source=recipe_collection&utm_medium=pdf&utm_campaign=recipe_signup&utm_content=dill-smoked-salmon-cucumber-bites'
a=DictionaryObject({NameObject('/Type'):NameObject('/Annot'),NameObject('/Subtype'):NameObject('/Link'),
 NameObject('/Rect'):ArrayObject([FloatObject(60),FloatObject(134.5),FloatObject(750),FloatObject(187)]),
 NameObject('/Border'):ArrayObject([NumberObject(0),NumberObject(0),NumberObject(0)]),
 NameObject('/A'):DictionaryObject({NameObject('/S'):NameObject('/URI'),NameObject('/URI'):TextStringObject(url)})})
pg['/Annots'].append(w._add_object(a))
w.write('/tmp/rc/new2.pdf')
