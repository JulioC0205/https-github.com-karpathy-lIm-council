// Logo oficial de Kubbi Home (propuesta de Gemini en el consejo de IAs), exportado en HD.
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();
 for(const [n,w,h,bg] of [['logo-hexagono',1080,1080,'transparent'],['logo-hexagono-horizontal',1800,600,'#0B1020']]){
  const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});
  await p.setContent(`<html><body style="margin:0;background:${bg}">${fs.readFileSync(n+'.svg','utf8')}</body></html>`);
  await p.screenshot({path:n+'.png',omitBackground:bg==='transparent'});}
 await b.close();})();
