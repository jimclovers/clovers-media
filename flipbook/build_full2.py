import json,re
links={int(k):v for k,v in json.load(open('links_full.json')).items()}
N=69
def short(u):
    u=u.split('?')[0].replace('https://cloversgarden.com','').replace('http://cloversgarden.com','')
    return u
L={}
for i,v in links.items():
    L[i]=[[round(l['box'][0]),round(l['box'][1]),round(l['box'][2]),round(l['box'][3]),short(l['url']),l['label']] for l in v]
for v in L.values():
    for l in v: assert l[4].startswith('/'), l
gen='''<script>
(function(){var B="https://cdn.shopify.com/s/files/1/1196/4148/files/wings",V={50:6,52:6,54:6},U="utm_source=guide&utm_medium=web&utm_campaign=pollinator_guide",N=%d,L=%s,h="";
function e(s){return String(s).replace(/&/g,"&amp;").replace(/"/g,"&quot;").replace(/</g,"&lt;")}
for(var i=1;i<=N;i++){var p=(i<10?"0":"")+i,a="",l=L[i]||[];for(var j=0;j<l.length;j++){var q=l[j];a+='<a class="cgf-link" href="'+e(q[4]+(q[4].indexOf("?")<0?"?":"&")+U)+'" style="left:'+(q[0]/10.8)+'%%;top:'+(q[1]/19.2)+'%%;width:'+(q[2]/10.8)+'%%;height:'+(q[3]/19.2)+'%%" aria-label="'+e(q[5])+'"></a>';}
h+='<div class="cgf-slide"><div class="cgf-page"><img src="'+B+(V[i]||5)+'-p'+p+'.jpg" alt="A Garden Full of Wings, page '+i+'"'+(i>2?' loading="lazy"':'')+' draggable="false">'+a+'</div></div>';}
document.querySelector("#cgflip .cgf-track").insertAdjacentHTML("afterbegin",h);})();
</script>
'''%(N,json.dumps(L,separators=(',',':')))
end='''<div class="cgf-slide"><div class="cgf-page cgf-end"><p class="cgf-k">HAPPY GARDENING!</p><h2>Ready to plant for pollinators?</h2><p>Every plant in this guide is available now for spring pre-order.</p><a class="cgf-btn" href="/collections/butterfly-gardening?utm_source=guide&amp;utm_medium=web&amp;utm_campaign=pollinator_guide">Shop pollinator plants</a><button class="cgf-again" type="button">Start over</button></div></div>'''
t=open('tpl.html').read()
t=t.replace('%%SLIDES%%',end).replace('%%TOTAL%%',str(N+1))
t=t.replace('<a class="cgf-close" href="/"','<a class="cgf-close" href="/pages/get-a-free-guide"')
old1="for(var i=0;i<n;i++){var bi=document.createElement('i');bi.appendChild(document.createElement('b'));bars.appendChild(bi);}"
assert old1 in t
t=t.replace(old1,"var bi=document.createElement('i'),bb=document.createElement('b');bi.appendChild(bb);bars.appendChild(bi);")
old2="var b=bars.children;for(var j=0;j<n;j++)b[j].className=j<=k?'on':'';"
assert old2 in t
t=t.replace(old2,"bb.style.width=((k+1)/n*100)+'%';")
i=t.index('<script>')
t=t[:i]+gen+t[i:]
open('wings-full.html','w').write(t)
json.dump({"page":{"title":"A Garden Full of Wings","handle":"garden-full-of-wings","body":t,"isPublished":True,"templateSuffix":"full-width"}},open('create.json','w'))
print(len(t))
