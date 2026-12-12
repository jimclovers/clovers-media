const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:1100},deviceScaleFactor:2});
await p.goto('file:///tmp/rc/share/boxes.html');await p.waitForTimeout(300);
for(const id of ['cover','back']){const el=await p.$('#'+id);const bb=await el.boundingBox();console.log(id,JSON.stringify(bb));await el.screenshot({path:`/tmp/rc/share/${id}.png`,omitBackground:true});}
const btn=await p.$('#back div:nth-child(3)');console.log('btn',JSON.stringify(await btn.boundingBox()));await b.close();})();
