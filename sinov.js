// sahifa tugmalari ishlashini tekshiradi
const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});let bad=0;
p.on('pageerror',e=>{bad++;console.log('XATO',e.message)});p.on('requestfailed',r=>{if(r.url().includes('/img/')){bad++;console.log('RASM YOQ',r.url())}});
await p.goto('file://'+__dirname+'/site/index.html',{waitUntil:'load'});
for(const s of 'DABC')for(const e of '01'){await p.click(`#sw [data-s=${s}]`);await p.click(`[data-e="${e}"]`);await p.waitForFunction(()=>[...document.images].filter(i=>i.id!='big').every(i=>i.complete&&i.naturalWidth));
const v=await p.evaluate(()=>[document.querySelectorAll('#gal figure').length,document.querySelectorAll('.by:not([hidden])').length,document.getElementById('hero').getAttribute('src')]);console.log(s,e,v.join(' '))}
await p.click('#gal button');console.log('dialog',await p.evaluate(()=>document.getElementById('dlg').open));await p.click('#nx');await p.click('#cl');console.log(bad?'YOMON':'YAXSHI');await b.close()})()
