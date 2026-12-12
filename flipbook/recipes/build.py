# Clovers Recipe Book reader: python3 build.py [local]  (local = preview with file:// images)
import json,sys
local=len(sys.argv)>1
links={int(k):v for k,v in json.load(open('/tmp/rb/links.json')).items()}
N=max(links)
V=sys.argv[2] if len(sys.argv)>2 else '1'
B='file:///tmp/rb/pages/recipes-p' if local else 'https://cdn.shopify.com/s/files/1/1196/4148/files/recipes-p'
PDF='https://cdn.shopify.com/s/files/1/1196/4148/files/Clovers-Holiday-Recipe-Collection-2026.pdf?v=1797088367'
L={i:[[l[0],l[1],l[2],l[3],l[4].replace('utm_source=recipe_collection','utm_source=recipe_book')] for l in v] for i,v in links.items()}
gen='''<script>
(function(){var B="%s",N=%d,L=%s,h="";
function e(s){return String(s).replace(/&/g,"&amp;").replace(/"/g,"&quot;").replace(/</g,"&lt;")}
for(var i=1;i<=N;i++){var p=(i<10?"0":"")+i,a="",l=L[i]||[];for(var j=0;j<l.length;j++){var q=l[j];a+='<a class="cgf-link" href="'+e(q[4])+'" style="left:'+(q[0]/10.8)+'%%;top:'+(q[1]/19.2)+'%%;width:'+(q[2]/10.8)+'%%;height:'+(q[3]/19.2)+'%%" aria-label="link"></a>';}
h+='<div class="cgf-slide"><div class="cgf-page"><img src="'+B+p+'.jpg" alt="Clovers Holiday Recipe Collection, page '+i+'"'+(i>3?' loading="lazy"':'')+' draggable="false">'+a+'</div></div>';}
document.querySelector("#cgflip .cgf-track").insertAdjacentHTML("afterbegin",h);})();
</script>
'''%(B,N,json.dumps(L,separators=(',',':')))
end='''<div class="cgf-slide"><div class="cgf-page cgf-end"><p class="cgf-k">HAPPY COOKING!</p><h2>Love these recipes?</h2><p>Share the book with a friend who loves to cook. They'll get their own copy and a new garden recipe every week.</p><button class="cgf-btn cgf-share" type="button">Share with a friend</button><a class="cgf-btn cgf-alt" href="%s" target="_blank" rel="noopener">Save or print the PDF</a><a class="cgf-btn cgf-alt" href="/?utm_source=recipe_book&amp;utm_medium=web&amp;utm_campaign=recipe_signup&amp;utm_content=end">Grow the ingredients</a><button class="cgf-again" type="button">Back to the start</button></div></div>'''%PDF
t=open('/tmp/rb/tpl.html').read()
t=t.replace('%%SLIDES%%',end)
t=t.replace('<a class="cgf-close" href="/"','<a class="cgf-close" href="/blogs/recipes"')
# colors: maroon book, gold bars, cream pages
t=t.replace('background:#173f35;font-family','background:#4a1219;font-family').replace('background:#f5f0e3;box-shadow','background:#fdf1de;box-shadow')
t=t.replace('color:#173f35;font-size:26px','color:#7a1e2c;font-size:26px')
t=t.replace('#cgflip .cgf-end{display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:0 9%;color:#173f35;background:#f5f0e3}','#cgflip .cgf-end{display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:0 9%;color:#3a2216;background:#fdf1de}')
t=t.replace('#cgflip .cgf-end h2{font-size:clamp(26px,5vh,44px);margin:0 0 12px;color:#173f35','#cgflip .cgf-end h2{font-size:clamp(26px,5vh,44px);margin:0 0 12px;color:#3a2216')
t=t.replace('#cgflip .cgf-btn{display:block;width:100%;background:#173f35;color:#f5f0e3;','#cgflip .cgf-btn{display:block;width:100%;border:0;cursor:pointer;font-family:inherit;background:#7a1e2c;color:#fff;')
t=t.replace('#cgflip .cgf-again{background:none;border:0;color:#173f35','#cgflip .cgf-alt{background:#fff;color:#7a1e2c;box-shadow:inset 0 0 0 2px #7a1e2c}\n#cgflip .cgf-again{background:none;border:0;color:#7a1e2c')
t=t.replace('#cgflip .cgf-end .cgf-k{color:#d9692a','#cgflip .cgf-end .cgf-k{color:#d9661f')
# single progress bar (40+ pages)
old1="for(var i=0;i<n;i++){var bi=document.createElement('i');bi.appendChild(document.createElement('b'));bars.appendChild(bi);}"
assert old1 in t; t=t.replace(old1,"var bi=document.createElement('i'),bb=document.createElement('b');bi.appendChild(bb);bars.appendChild(bi);")
old2="var b=bars.children;for(var j=0;j<n;j++)b[j].className=j<=k?'on':'';"
assert old2 in t; t=t.replace(old2,"bb.style.width=((k+1)/n*100)+'%';")
# internal links (#pN) jump inside the reader; share button
old3="root.querySelector('.cgf-again').onclick=function(){go(0)};"
assert old3 in t
t=t.replace(old3,old3+"""
t.addEventListener('click',function(e){var a=e.target.closest('a[href^="#p"]');if(!a)return;e.preventDefault();go(parseInt(a.getAttribute('href').slice(2),10)-1);});
root.querySelector('.cgf-share').onclick=function(){var u='https://cloversgarden.com/pages/recipe-collection?utm_source=share&utm_medium=web&utm_campaign=recipe_signup',d={title:'The Clovers Holiday Recipe Collection',text:'37 free garden recipes from Clovers Garden. Sign up and the whole book opens right away:',url:u};if(navigator.share){navigator.share(d).catch(function(){});}else{try{navigator.clipboard.writeText(u);this.textContent='Link copied! Paste it in a text or email';}catch(x){location.href='mailto:?subject='+encodeURIComponent(d.title)+'&body='+encodeURIComponent(d.text+' '+u);}}};""")
i=t.index('<script>'); t=t[:i]+gen+t[i:]
t=t.replace('Swipe or tap the edge to turn the page','Swipe to turn the page')
head='<meta name="robots" content="noindex">' 
open('/tmp/rb/reader%s.html'%('-local' if local else ''),'w').write(t)
print(len(t))
