const { chromium } = require('playwright');
const fs=require('fs');
(async()=>{const b=await chromium.connectOverCDP(process.argv[2]);
const ctx=b.contexts()[0]||await b.newContext();
const p=ctx.pages()[0]||await ctx.newPage();
await p.goto('https://seller-us.tiktok.com/',{waitUntil:'domcontentloaded',timeout:60000});
for(let i=0;i<340;i++){ // ~57 min
  try{const pages=ctx.pages();const cur=pages[pages.length-1];
  fs.writeFileSync('hb_state.txt',new Date().toISOString()+' '+pages.map(x=>x.url()).join(' | '));
  if(fs.existsSync('hb_cmd.js')){const code=fs.readFileSync('hb_cmd.js','utf8');fs.unlinkSync('hb_cmd.js');
    try{const r=await (new Function('p','ctx','fs',`return (async()=>{${code}})()`))(cur,ctx,fs);fs.writeFileSync('hb_out.txt',String(r));}catch(e){fs.writeFileSync('hb_out.txt','ERR '+e.message);}}
  }catch(e){fs.writeFileSync('hb_state.txt','ERR '+e.message);}
  await new Promise(r=>setTimeout(r,10000));}
})().catch(e=>{fs.writeFileSync('hb_state.txt','FATAL '+e.message);});
