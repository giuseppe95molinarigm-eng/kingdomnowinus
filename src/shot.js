const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:970,height:600},deviceScaleFactor:1});
const d=process.argv[2], out=process.argv[3]; fs.mkdirSync(out,{recursive:true});
for(const f of fs.readdirSync(d).filter(f=>/_m\d\.html$/.test(f)).sort()){await p.goto('file://'+d+'/'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
await p.screenshot({path:out+'/'+f.replace('.html','.png')});}
await b.close();})();
