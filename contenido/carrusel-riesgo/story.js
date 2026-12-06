const {chromium}=require('playwright');const fs=require('fs');
const img='data:image/png;base64,'+fs.readFileSync('slide-01.png').toString('base64');
const html=`<html><head><meta charset="utf-8"><style>*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:linear-gradient(180deg,#0e1116,#1b2230);color:#f2f2f2;font-family:'DejaVu Sans',Arial,sans-serif;display:flex;flex-direction:column;align-items:center;padding:150px 80px}
.tag{background:#f5b400;color:#0e1116;font-weight:800;font-size:44px;padding:18px 40px;border-radius:60px;margin-bottom:60px}
.t{font-size:72px;font-weight:800;text-align:center;line-height:1.2;margin-bottom:70px}
img{width:720px;border-radius:28px;box-shadow:0 20px 60px rgba(0,0,0,.6);border:4px solid #2a3240}
.cta{margin-top:80px;font-size:54px;text-align:center;line-height:1.4}.y{color:#f5b400;font-weight:800}
.foot{position:absolute;bottom:90px;font-size:30px;color:#8a919c;text-align:center;left:80px;right:80px}</style></head><body>
<div class="tag">🆕 NUEVO POST</div><div class="t">Las 5 reglas de riesgo que te mantienen en el juego</div>
<img src="${img}"><div class="cta">Míralo en mi perfil 👆<br><span class="y">y guárdalo 📌</span></div>
<div class="foot">Contenido educativo. No es asesoría financiera.</div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.setContent(html);await p.screenshot({path:'story-01.png'});await b.close();})();
