import pypdf,io,sys
from PIL import Image
r=pypdf.PdfReader(sys.argv[1]); w=pypdf.PdfWriter(clone_from=r)
for p in w.pages:
    for img in p.images:
        im=img.image
        if im.mode in('RGBA','P','LA'): im=im.convert('RGB')
        if max(im.size)>1400: im.thumbnail((1400,1400))
        img.replace(im,quality=72)
w.compress_identical_objects(remove_duplicates=True,remove_unreferenced=True)
w.write(sys.argv[2])
