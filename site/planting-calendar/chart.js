
// Fill-in planting chart. Each plant: name, days from average last frost, weeks to first picking (0 = pick as it grows, -1 = flowers).
// Weeks sit inside the ranges from NC State, University of Georgia, Purdue and Maryland extension planting charts.
const PL=[['Lettuce',-14,6],['Kale',-14,7],['Swiss chard',-14,7],['Collards',-14,9],['Broccoli',-14,9],['Cabbage',-14,10],['Cauliflower',-14,9],['Brussels sprouts',-14,13],['Parsley',7,0],['Thyme',7,0],['Sage',7,0],['Oregano',7,0],['Mint',7,0],['Perennial flowers',7,-1],['Tomatoes',14,10],['Cucumbers',14,7],['Zucchini',14,7],['Basil',14,0],['Peppers',21,10],['Eggplant',21,10],['Rosemary',21,0]];
// Where each plant is sold on cloversgarden.com: a collection, or the product page when we sell one kind
const PR='/products/',BUY={'Lettuce':'greens','Kale':'greens','Swiss chard':'greens','Collards':PR+'georgia-collard-greens-two-live-plants-non-gmo-heirloom-heat-tolerant-cold-hardy-high-yield','Broccoli':PR+'broccoli-marathon-two-live-plants-non-gmo-high-yielding-cold-tolerant-mild-flavor','Cabbage':'vegetables','Cauliflower':PR+'cauliflower-amazing-two-live-plants-non-gmo-large-white-heads-crisp-delicious-easy-to-grow','Brussels sprouts':PR+'brussels-sprouts-jade-cross-two-live-plants-non-gmo-sweet-tender-cold-hardy-easy-garden-vegetable','Parsley':'herbs','Thyme':'thyme','Sage':'sage','Oregano':'oregano','Mint':'mint','Perennial flowers':'perennial-flowers-plants','Tomatoes':'tomatoes','Cucumbers':'vegetables','Zucchini':PR+'emerald-zucchini-plants-two-live-plants-non-gmo-high-yield-tender-compact-variety-perfect-for-grilling-and-sauteing','Basil':'basil','Peppers':'peppers','Eggplant':'vegetables','Rosemary':'rosemary'};
const COL=['Plant','Plant outside','First picking, about','How many','I planted it on','Notes'],ROWS=16;
let L=[];try{L=JSON.parse(localStorage.getItem('cgcal_chart')||'[]')}catch(e){}
const keep=()=>{try{localStorage.setItem('cgcal_chart',JSON.stringify(L))}catch(e){}};
const OFF=[-14,7,14,21];
// c holds the typed text for each column; anything left alone follows the ZIP code
function auto(r){const d=PL.find(x=>x[0]===r.k),z=$('z2').value,p=r.k&&plan(z);if(!d)return['','',''];if(!p||p.k!=='N')return[d[0],'',d[2]===0?'As it grows':d[2]<0?'Blooms':''];const o=p.rows[OFF.indexOf(d[1])].d;return[d[0],fs(day(o)),d[2]>0?fs(day(o+7*d[2])):d[2]?'Blooms':'As it grows']}
const cell=(r,i)=>r.c&&r.c[i]!=null?r.c[i]:auto(r)[i]||'';
function draw(){L.sort((a,b)=>(a.k?PL.findIndex(x=>x[0]===a.k):99)-(b.k?PL.findIndex(x=>x[0]===b.k):99));
$('tb').innerHTML=`<div class="tr th">${COL.map(c=>`<span>${c}</span>`).join('')}</div>`+L.map((r,n)=>`<div class="tr">${COL.map((c,i)=>`<label><b>${c}</b><input data-n="${n}" data-i="${i}" aria-label="${c}${i?', '+esc(cell(r,0)||'your plant'):''}" value="${esc(String(cell(r,i)))}"${i?'':' placeholder="Type a plant"'} maxlength="60"></label>`).join('')}</div>`).join('')+Array(Math.max(0,ROWS-L.length)).fill(`<div class="tr bl">${COL.map(()=>'<label><input tabindex="-1" aria-hidden="true" readonly></label>').join('')}</div>`).join('');
const g=L.filter(r=>BUY[r.k]);$('by').hidden=!g.length;$('bl').innerHTML=g.map(r=>`<a href="${BUY[r.k][0]==='/'?BUY[r.k]:'/collections/'+BUY[r.k]}" target="_blank" rel="noopener">${r.k}</a>`).join('');
$('ch').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',L.some(r=>r.k===b.textContent)))}
$('ch').innerHTML=PL.map(p=>`<button type="button">${p[0]}</button>`).join('');
$('ch').onclick=e=>{const b=e.target.closest('button');if(!b)return;const k=b.textContent,n=L.findIndex(r=>r.k===k);if(n<0){if(L.length>=ROWS){$('pm').textContent='Your chart is full. Print it and start another!';return}L.push({k})}else L.splice(n,1);$('pm').textContent='';keep();draw()};
$('tb').addEventListener('input',e=>{const t=e.target;if(t.dataset.n===undefined)return;const r=L[t.dataset.n];(r.c=r.c||{})[t.dataset.i]=t.value;keep()});
// Tapping a blank line starts a new plant there
const add=()=>{if(L.length>=ROWS){$('pm').textContent='Your chart is full. Print it and start another!';return}L.push({c:{0:''}});keep();draw();$('tb').querySelector(`[data-n="${L.length-1}"]`).focus()};
$('ad').onclick=add;$('tb').addEventListener('click',e=>{if(e.target.closest('.bl'))add()});
$('cl').onclick=()=>{const old=L;L=[];keep();draw();$('pm').innerHTML='Chart cleared. <a href="#" id="un">Undo</a>';$('un').onclick=e=>{e.preventDefault();L=old;keep();draw();$('pm').textContent=''}};
$('dl').onclick=()=>{const q=s=>'"'+String(s).replace(/^[=+\-@]/,"'$&").replace(/"/g,'""')+'"',a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['\ufeff'+[COL,...L.map(r=>COL.map((c,i)=>cell(r,i)))].map(r=>r.map(q).join(',')).join('\r\n')],{type:'text/csv'}));a.download='My-2027-Planting-Chart.csv';document.body.append(a);a.click();a.remove()};
$('pc').onclick=()=>{prep(['plan']);print()};$('pg').onclick=()=>{prep(['grid']);print()};
// Sketch page: 30 by 34 squares. On paper each square is a quarter inch, with a heavier line every 5 feet.
{const W=30,H=34,l=(b,w,c)=>{let d='';for(let x=0;x<=W;x++)if((x%5===0)===b)d+=`M${x*24} 0V${H*24}`;for(let y=0;y<=H;y++)if((y%5===0||y===H)===b)d+=`M0 ${y*24}H${W*24}`;return `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}"/>`};$('gb').innerHTML=`<svg class="gp" viewBox="-1 -1 ${W*24+2} ${H*24+2}" role="img" aria-label="Garden sketch grid, ${W} by ${H} feet">${l(false,1,'#C3D6B8')}${l(true,1.8,'#7FA277')}</svg>`}
draw();
