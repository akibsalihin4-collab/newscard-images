const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const f of ['static','s0','s1','s2','s3','s4']){await p.goto('file://'+process.cwd()+'/'+f+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:f+'.png',omitBackground:true});}
const q=await b.newPage({viewport:{width:1080,height:1350}});await q.goto('file://'+process.cwd()+'/map.html',{waitUntil:'networkidle'});await q.evaluate(()=>document.fonts.ready);await (await q.$('.card')).screenshot({path:'map.png'});
await b.close()})();
