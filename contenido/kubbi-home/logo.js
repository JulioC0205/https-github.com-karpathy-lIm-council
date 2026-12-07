// Logo final de Kubbi Home: diseño del consejo de IAs (OpenAI + Gemini) con síntesis de Claude.
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();
 for(const [n,w,h] of [['logo-perfil',1080,1080],['logo-horizontal',1600,600]]){
  const p=await b.newPage({viewport:{width:w,height:h}});
  await p.setContent(`<html><body style="margin:0;background:#0B1020">${fs.readFileSync(n+'.svg','utf8')}</body></html>`);
  await p.screenshot({path:n+'.png'});}
 const p=await b.newPage({viewport:{width:100,height:100}});
 await p.setContent(`<html><body style="margin:0"><div style="width:100px;height:100px;border-radius:50%;overflow:hidden">${fs.readFileSync('logo-perfil.svg','utf8').replace('<svg','<svg width="100" height="100"')}</div></body></html>`);
 await p.screenshot({path:'/tmp/claude-0/s/825367894659/scratchpad/prueba-100px.png'});
 await b.close();})();
