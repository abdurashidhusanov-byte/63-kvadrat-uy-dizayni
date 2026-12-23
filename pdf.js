const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1587,height:1122}});await p.goto('file://'+__dirname+'/album.html',{waitUntil:'load'});
console.log('sahifadan oshgan:',await p.evaluate(()=>[...document.querySelectorAll('section')].map((s,i)=>[i+1,s.scrollHeight-s.clientHeight]).filter(x=>x[1]>1)));
await p.pdf({path:'kvartira-63m2-albom.pdf',preferCSSPageSize:true,printBackground:true});await b.close()})()
