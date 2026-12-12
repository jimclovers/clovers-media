const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const html=require('fs').readFileSync('/tmp/rb/reader-local.html','utf8');
const doc='<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+html+'</body></html>';
require('fs').writeFileSync('/tmp/rb/prev.html',doc);
for(const [name,vp] of [['phone',{width:390,height:844}],['desktop',{width:1440,height:900}]]){
 const p=await b.newPage({viewport:vp});await p.goto('file:///tmp/rb/prev.html');await p.waitForTimeout(1200);
 await p.screenshot({path:`/tmp/rb/${name}-1.png`});
 // tap contents link to page 4 from page 2
 await p.evaluate(()=>{location.hash='';});
 await p.keyboard.press('ArrowRight');await p.waitForTimeout(900);await p.screenshot({path:`/tmp/rb/${name}-2.png`});
 const links=await p.$$('.cgf-slide:nth-child(2) a[href="#p4"]');if(links[0]){await links[0].click();await p.waitForTimeout(1200);}
 await p.screenshot({path:`/tmp/rb/${name}-3.png`});
 console.log(name, await p.evaluate(()=>location.hash));
}
await b.close();})();
