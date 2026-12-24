"""Builds the live page body for cloversgarden.com/pages/planting-calendar from template.html (the private preview).
Output: planting-calendar-page-body.html. CSS is scoped to #cgcal; frost data, photo and logo load from Shopify Files."""
import io,os,re,segno
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F='https://cdn.shopify.com/s/files/1/1196/4148/files/'
DATA,PHOTO,LOGO=F+'frost-dates-2027.json?v=1798122863',F+'planting-calendar-tomatoes.jpg?v=1798122862',F+'clovers-garden-logo-clear.png?v=1798122862'
s=io.BytesIO();segno.make('https://cloversgarden.com/collections/annual-flowers-plants?sort_by=best-selling&utm_source=my_calendar&utm_medium=qr',error='l').save(s,kind='svg',border=2,dark='#1F4D3A',light='#fff',xmldecl=False,omitsize=True)
h=open('template.html').read()
def sub(a,b,n=1):
    global h
    assert h.count(a)>=1,a[:70]
    h=h.replace(a,b)
css=re.search(r'<style>(.*?)</style>',h,re.S).group(1)
css=re.sub(r'@font-face\{.*?\}','',css)
def split(c):
    out=[];d=0;st=0
    for i,ch in enumerate(c):
        if ch=='{':d+=1
        elif ch=='}':
            d-=1
            if d==0:out.append(c[st:i+1].strip());st=i+1
    return out
def sel(x):
    x=x.strip()
    if x==':root' or x=='body':return '#cgcal'
    if x=='*':return '#cgcal *'
    return '#cgcal '+x
def scope(c):
    o=[]
    for r in split(c):
        a,b=r.split('{',1)
        if a.startswith('@page'):o.append(r)
        elif a.startswith('@media'):o.append(a+'{'+scope(b[:-1])+'}')
        elif '.pv' in a and '#ask' not in a:continue
        else:o.append(','.join(sel(x) for x in a.split(','))+'{'+b)
    return ''.join(o)
css=scope(css)+'''
.page-masthead{display:none}#cgcal{border-radius:18px;padding:8px 0 4px;max-width:1000px;margin:0 auto;text-align:left}
#cgcal h1,#cgcal h2,#cgcal h3{font-family:Cabin,sans-serif;font-weight:700;letter-spacing:0;text-transform:none}#cgcal p,#cgcal ul,#cgcal li{margin-top:0}#cgcal li{list-style:none}#cgcal li::before{content:none}
#cgcal .grid{margin:0!important;width:auto;max-width:none;list-style:none}#cgcal .grid::after,#cgcal .grid::before{content:none}
#cgcal .wait{text-align:center;padding:60px 20px}
#cgcal .ft h3,#cgcal .ft p,#cgcal .ft a{color:#fff!important}#cgcal .ft small{color:#DCE8D6!important}#cgcal .rw a,#cgcal .msg a,#cgcal .ft a{text-decoration:underline;text-underline-offset:3px}
@media print{#cgcal .rw a{text-decoration:none}html,body{margin:0!important;padding:0!important;background:#fff!important}.cgnp{display:none!important}.cgpa{display:block!important;margin:0!important;padding:0!important;border:0!important;width:auto!important;max-width:none!important;min-height:0!important;position:static!important;transform:none!important;overflow:visible!important}}'''
body=re.search(r'(<section id="ask">.*?</div>)\n<script id="data"',h,re.S).group(1)
body=body.replace('data:image/png;base64,@@LOGO@@',LOGO).replace('<form id="f" novalidate>','<form id="f" method="post" action="/contact#contact_form" accept-charset="UTF-8"><input type="hidden" name="form_type" value="customer"><input type="hidden" name="utf8" value="✓"><input type="hidden" name="contact[tags]" id="tg" value="newsletter,free-garden-book,planting-calendar">')
body=body.replace('id="em" type="email"','id="em" name="contact[email]" type="email" required').replace('id="zp" inputmode','id="zp" required inputmode')
fine="You'll also get our free gardening guides and a note now and then. Unsubscribe anytime."
assert fine in body
body=body.replace(fine,"By signing up you'll also get our free gardening guides and Clovers Garden emails with planting tips, new plants and special offers. Unsubscribe anytime with one click.")
body='<p class="wait" id="wait" hidden>Making your calendar...</p>'+body
js=re.search(r'</script>\n<script>\{(.*?)\n\}</script>',h,re.S).group(1)
def r(a,b):
    global js
    assert js.count(a)==1,(js.count(a),a[:80]);js=js.replace(a,b)
r("const D=JSON.parse(document.getElementById('data').textContent),$=","const $=")
r("const ST=D.s","let ST=[];const ZM=new Map(),load=D=>{ST=D.s")
r(",ZM=new Map();let zz=0;",";let zz=0;")
r("ZM.set(zz,[b/100,-c/100])}","ZM.set(zz,[b/100,-c/100])}};")
r(",U='?utm_source=planting_calendar&utm_medium=web&utm_campaign=my_calendar'","")
r('${C+c+U}','${C+c}')
r("LOGO=document.querySelector('#ask img').src,PHOTO='data:image/jpeg;base64,@@PHOTO@@'",f"LOGO='{LOGO}',PHOTO='{PHOTO}'")
r('@@QR@@',s.getvalue().decode().strip())
i=js.index('let member=false;')
js=js[:i]+r'''let member=false,ready=false;const store=(k,v)=>{try{return v===undefined?sessionStorage.getItem(k):sessionStorage.setItem(k,v)}catch(e){return null}};
// Keeps the guides pop-up away while someone is making a calendar (same storage key as snippets/cg-signup-popup.liquid)
const quiet=j=>{try{const s=JSON.parse(localStorage.getItem('cgpop_v1')||'{}');if(j)s.joined=1;s.until=Math.max(s.until||0,Date.now()+36e5);localStorage.setItem('cgpop_v1',JSON.stringify(s))}catch(e){}};quiet();
const TAGS=$('tg').value;
$('f').addEventListener('submit',e=>{const z=$('zp').value.trim(),t=!ready?'One moment, the frost dates are still loading. Please try again.':bad(z);$('er').textContent=t;if(t||member){e.preventDefault();e.stopImmediatePropagation();if(!t)show(z);return}$('tg').value=TAGS+',zip-'+z;store('cgcal_zip',z);wait()});
// Shopify's spam check can swallow the first tap while it loads, so try once more if nothing has happened
let tries=0,tm=0;const btn=document.querySelector('#f button'),puzzle=()=>[...document.querySelectorAll('iframe[title*="aptcha"]')].some(f=>f.offsetWidth>100&&getComputedStyle(f).visibility!=='hidden');
function wait(){btn.textContent='Making your calendar...';clearTimeout(tm);tm=setTimeout(function again(){if(puzzle()){tm=setTimeout(again,4000);return}if(tries++<2)$('f').requestSubmit();else{tries=0;btn.textContent='Make my calendar';$('er').textContent='That took too long. Please tap the button once more.'}},4500)}
$('cz').onsubmit=e=>{e.preventDefault();const z=$('z2').value.trim(),t=bad(z);if(t)$('e2').textContent=t;else show(z)};
const LINK='https://cloversgarden.com/pages/planting-calendar?utm_source=friend&utm_medium=share&utm_campaign=my_calendar',MSG='I made a planting calendar for my garden. Here is where you can make yours!';
$('sh').onclick=async()=>{if(navigator.share){navigator.share({title:'Make your own 2027 planting calendar',text:MSG,url:LINK}).catch(()=>{});return}try{await navigator.clipboard.writeText(LINK);$('pn').textContent='Link copied! Paste it into an email or text to a friend.'}catch(e){$('pn').textContent='Send your friend this link: cloversgarden.com/pages/planting-calendar'}};
// Print only the calendar sheet: everything outside it is hidden on paper
const prep=()=>{let n=$('sheet');while(n&&n!==document.body){for(const c of n.parentNode.children)if(c!==n&&c.tagName!=='STYLE')c.classList.add('cgnp');n=n.parentNode;if(n!==document.body)n.classList.add('cgpa')}},undo=()=>document.querySelectorAll('.cgnp,.cgpa').forEach(e=>e.classList.remove('cgnp','cgpa'));
addEventListener('beforeprint',()=>{if(!$('out').hidden)prep()});addEventListener('afterprint',undo);
$('pr').onclick=()=>{prep();print()};
// Emailed links end in #z=60559, or in #m when we have no ZIP. Everyone else gets the ZIP and email form.
const start=()=>{const h=/^#z=(\d{5})/.exec(location.hash),posted=/customer_posted=true/.test(location.search),z=h?h[1]:posted?store('cgcal_zip'):'';if(posted)quiet(1);member=!!h||posted||/^#(m|z)/.test(location.hash);if(z&&plan(z))show(z);else ask(member)};
if(/^#z=\d{5}/.test(location.hash)||/customer_posted=true/.test(location.search)){$('ask').hidden=true;$('wait').hidden=false}else ask(/^#(m|z)/.test(location.hash));
addEventListener('hashchange',()=>{if(ready&&/^#(m|z)/.test(location.hash))start()});
fetch(''' + "'"+DATA+"'" + r''').then(x=>x.json()).then(D=>{load(D);ready=true;$('wait').hidden=true;if(!$('ask').hidden){member=/^#(m|z)/.test(location.hash);return}start()}).catch(()=>{$('wait').hidden=true;ask(true);$('er').textContent='The frost dates did not load. Please refresh the page and try again.'});'''
js=js.replace('scrollTo(0,0)}',"const y=$('cgcal').getBoundingClientRect().top+scrollY-90;if(scrollY>y)scrollTo(0,y)}")
js=js.replace("$('eb').hidden=$('fn').hidden=member;","member=m;$('eb').hidden=$('fn').hidden=m;$('em').required=!m;").replace('function ask(member)','function ask(m)')
# Fill-in planting chart (chart.css, chart.js)
css+='\n'+open('chart.css').read()
body=body.replace('<article id="sheet"></article></div>','<article id="sheet"></article><section id="plan"><img class="lg" src="'+LOGO+'" alt="Clovers Garden"><h2>My 2027 planting chart</h2><p class="hint">Tap the plants you want to grow, and we\'ll fill in the dates. Change anything you like, and add your own notes.</p><div class="chips" id="ch"></div><div class="tb" id="tb"></div><div id="by" hidden><h3>See the plants on your chart</h3><p>Tap one to see the kinds we have. Pre-order now, and we\'ll ship them in spring.</p><div id="bl"></div></div><div class="pb"><button id="pc" type="button">Print my chart</button><button id="ad" type="button">Add another plant</button><button id="dl" type="button">Download a spreadsheet</button><button id="cl" type="button">Start over</button></div><p id="pm" role="status"></p><p class="fine">Your chart is saved on this phone or computer. Picking dates are a guide and vary with the variety and the weather.</p><div class="pf"><span>Helping folks garden since 1957</span><span>cloversgarden.com</span></div></section><section id="grid"><h2>Sketch your garden</h2><p class="hint">Print this full page and grab a pencil. Each square is one foot, and the darker lines mark every 5 feet.</p><button id="pg" type="button">Print the sketch page</button><div class="wr"><span>Garden:</span><span>Year:</span><span>Which way is north?</span></div><div id="gb"></div><p class="key"><b>Each square is one foot.</b> Leave 2 to 3 feet for each tomato and about 18 inches for each pepper. Put tall plants on the north side so they don\'t shade the short ones.</p></section></div>').replace('>Print my calendar<','>Print all 3 pages<')
assert 'id="plan"' in body
def r2(a,b):
    global js
    assert js.count(a)==1,(js.count(a),a);js=js.replace(a,b)
i=js.index("const prep=");j=js.index("undo=()=>")
js=js[:i]+"""const prep=ids=>{undo();ids=ids||['sheet','plan','grid'];const o=$('out');[...o.children].forEach(c=>{if(!ids.includes(c.id))c.classList.add('cgnp')});$(ids[ids.length-1]).classList.add('last');let n=o;while(n&&n!==document.body){if(n!==o)for(const c of n.children)if(!c.classList.contains('cgpa')&&c.tagName!=='STYLE')c.classList.add('cgnp');n.classList.add('cgpa');n=n.parentNode}for(const c of document.body.children)if(!c.classList.contains('cgpa')&&c.tagName!=='STYLE')c.classList.add('cgnp')},"""+js[j:]
js=js.replace("document.querySelectorAll('.cgnp,.cgpa').forEach(e=>e.classList.remove('cgnp','cgpa'))","document.querySelectorAll('.cgnp,.cgpa,#cgcal .last').forEach(e=>e.classList.remove('cgnp','cgpa','last'))")
i=js.index('<section class="sk">');j=js.index('</section>',i)
js=js[:i]+'<section class="nt"><h2>Garden notes</h2><p><b>Cold night coming?</b> Drape an old sheet over your plants at dusk and lift it off in the morning.</p><div class="ls"></div>'+js[j:]
r2("addEventListener('beforeprint',()=>{if(!$('out').hidden)prep()})","addEventListener('beforeprint',()=>{if(!$('out').hidden&&!document.querySelector('.cgnp'))prep()})")
r2("$('pn').textContent=$('e2').textContent='';","$('pn').textContent=$('e2').textContent='';draw();")
r2("fetch('",open('chart.js').read()+"fetch('")
out=f'<style>{css}</style>\n<div id="cgcal">\n{body}\n</div>\n<script>{{{js}\n}}</script>\n'
assert '@@' not in out and 'claude' not in out.lower() and 'inF' not in out
open('planting-calendar-page-body.html','w').write(out);print(len(out))
# Split for the live site: the CSS and script live in Shopify Files, the page body stays short.
open('planting-calendar-v4.css','w').write(css);open('planting-calendar-v4.js','w').write(f'{{{js}\n}}\n')
open('page-body-short.html','w').write(f'<link rel="stylesheet" href="@@CSS@@">\n<div id="cgcal">\n{body}\n</div>\n<script src="@@JS@@"></script>\n')
