const {chromium}=require('playwright');const jobs=require(process.argv[2]);
(async()=>{const b=await chromium.launch();for(const [h,o,w,hh] of jobs){const p=await b.newPage({viewport:{width:w,height:hh}});await p.goto('file://'+h);await p.waitForTimeout(300);await p.screenshot({path:o});await p.close();}await b.close();})();
