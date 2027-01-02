const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({colorScheme:'light',viewport:{width:390,height:844}});
await p.goto('file://'+__dirname+'/review.html');
const r=await p.evaluate(()=>[getComputedStyle(document.body).backgroundColor,document.body.scrollWidth]);
console.log(r[0]==='rgb(13, 17, 23)'&&r[1]<=390?'DARK_OK':'BAD '+r);await b.close()})();
