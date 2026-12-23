const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const o='preview/';
const go=async(w,n,dark)=>{const p=await b.newPage({viewport:{width:w,height:900},colorScheme:dark?'dark':'light'});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/site/index.html',{waitUntil:'load',timeout:30000}).catch(e=>console.log(e.message));
console.log(w,await p.evaluate(()=>document.documentElement.scrollWidth));await p.screenshot({path:o+n+'.png',fullPage:true});await p.close()};
await Promise.all([go(1280,'d'),go(390,'m',true)]);await b.close()})()
