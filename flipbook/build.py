import json, sys
CDN="https://cdn.shopify.com/s/files/1/1196/4148/files/wings2-p%02d.jpg"
base = sys.argv[1] if len(sys.argv)>1 else None
U="?utm_source=guide&utm_medium=web&utm_campaign=pollinator_guide"
P="https://cloversgarden.com/products/"
links={11:[(60,1712,960,140,P+"purple-coneflower-flowering-plants-two-live-plants-non-gmo-perennial-flower-pollinator-favorite","Pre-order Purple Coneflower")],
12:[(60,1520,960,120,P+"white-coneflower-echinacea-primadonna-white-plants-two-live-plants-hardy-flowering-perennial","Pre-order Primadonna White"),(60,1680,960,120,P+"primadonna-deep-rose-coneflower-echinacea-plants-two-live-plants-hardy-flowering-perennial","Pre-order Primadonna Deep Rose")],
13:[(60,1712,960,140,P+"black-eyed-susan-rudbeckia","Pre-order Black-Eyed Susan")]}
N=13
slides=[]
for i in range(1,N+1):
    src=(base%i) if base else (CDN.replace("wings2","wings4")%i if i in (5,12) else CDN.replace("wings2","wings3")%i if i in (2,10) else CDN%i)
    a="".join('<a class="cgf-link" href="%s%s" style="left:%.3f%%;top:%.3f%%;width:%.3f%%;height:%.3f%%" aria-label="%s"></a>'%(url,U,x/10.8,y/19.2,w/10.8,h/19.2,lab) for (x,y,w,h,url,lab) in links.get(i,[]))
    slides.append('<div class="cgf-slide"><div class="cgf-page"><img src="%s" alt="A Garden Full of Wings, page %d" %s draggable="false">%s</div></div>'%(src,i,'' if i<=2 else 'loading="lazy"',a))
end='''<div class="cgf-slide"><div class="cgf-page cgf-end"><p class="cgf-k">THAT'S THE SAMPLE</p><h2>Want the whole guide?</h2><p>All 69 pages: plants, garden plans, recipes and more. It's free.</p><a class="cgf-btn" href="/freebook?utm_source=guide&utm_medium=web&utm_campaign=pollinator_guide">Get the free guide</a><button class="cgf-again" type="button">Start over</button></div></div>'''
html=open('tpl.html').read().replace('%%SLIDES%%',"".join(slides)+end).replace('%%TOTAL%%',str(N+1))
print(html)
