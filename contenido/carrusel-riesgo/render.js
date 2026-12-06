const {chromium}=require('playwright');const fs=require('fs');
const slides=JSON.parse(fs.readFileSync('slides.json','utf8'));
const css=`*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#0e1116;color:#f2f2f2;font-family:'DejaVu Sans',Arial,sans-serif;display:flex;flex-direction:column;justify-content:center;padding:110px 96px;position:relative}
.tag{color:#f5b400;font-size:38px;font-weight:700;letter-spacing:4px;margin-bottom:40px}.title{font-size:78px;font-weight:800;line-height:1.15;margin-bottom:56px}.body{font-size:54px;line-height:1.45;color:#d0d4da}
.red{color:#ff5a5f}.green{color:#2ecc71}.foot{position:absolute;bottom:80px;left:96px;right:96px;font-size:30px;color:#8a919c}.n{position:absolute;top:70px;right:96px;font-size:30px;color:#8a919c}.h{position:absolute;top:70px;left:96px;font-size:30px;color:#8a919c}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=0;i<slides.length;i++){const s=slides[i];
await p.setContent(`<html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="h">@juliocesarsumidero2013</div><div class="n">${i+1}/${slides.length}</div>${s.tag?`<div class="tag">${s.tag}</div>`:''}<div class="title">${s.title}</div><div class="body">${s.body}</div>${s.foot?`<div class="foot">${s.foot}</div>`:''}</body></html>`);
await p.screenshot({path:`slide-${String(i+1).padStart(2,'0')}.png`});}
await b.close();})();
