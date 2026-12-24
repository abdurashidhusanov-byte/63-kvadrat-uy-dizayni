const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1587,height:1122}});await p.goto('file://'+__dirname+'/ish.html',{waitUntil:'load'});
console.log('sahifadan oshgan:',await p.evaluate(()=>[...document.querySelectorAll('.in')].map((s,i)=>[i+1,s.scrollHeight-s.clientHeight,s.scrollWidth-s.clientWidth]).filter(x=>x[1]>1||x[2]>1)));
await p.pdf({path:'ish-chizmalari-premium.pdf',preferCSSPageSize:true,printBackground:true});await b.close()})()
