const {chromium}=require('playwright');
const items=[
 ["Estado mental","¿Dormí bien? ¿Estoy tranquilo? Si no → no opero."],
 ["Noticias del día","Reviso datos y eventos que mueven el mercado."],
 ["Niveles marcados","Soportes, resistencias y máximos/mínimos previos."],
 ["Stop definido","Sé dónde se invalida la idea ANTES de entrar."],
 ["Tamaño calculado","Mi regla: arriesgo máx. el 1 % de mi cuenta."],
 ["Mínimo 1:2","Si no gano el doble de lo que arriesgo, no entro."],
 ["Límite diario","Mi regla: si pierdo el 3 % en el día, cierro."]];
const li=items.map(([t,d])=>`<div class="it"><div class="box">✓</div><div><div class="t">${t}</div><div class="d">${d}</div></div></div>`).join('');
const html=`<html><head><meta charset="utf-8"><style>*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#0e1116;color:#f2f2f2;font-family:'DejaVu Sans',Arial,sans-serif;padding:64px 90px;position:relative}
.h{font-size:28px;color:#8a919c;margin-bottom:34px}.tag{color:#f5b400;font-size:34px;font-weight:700;letter-spacing:4px;margin-bottom:18px}
h1{font-size:64px;line-height:1.1;margin-bottom:40px}.it{display:flex;gap:30px;align-items:flex-start;margin-bottom:26px}
.box{flex:none;width:58px;height:58px;border:4px solid #2ecc71;border-radius:12px;color:#2ecc71;font-size:38px;font-weight:800;display:flex;align-items:center;justify-content:center}
.t{font-size:40px;font-weight:800;margin-bottom:6px}.d{font-size:30px;color:#c3c8cf;line-height:1.3}
.f{position:absolute;bottom:48px;left:90px;right:90px;display:flex;justify-content:space-between;font-size:26px;color:#8a919c;white-space:nowrap}.y{color:#f5b400;font-weight:700}</style></head><body>
<div class="tag">ANTES DE CADA SESIÓN</div><h1>7 preguntas antes de cada operación</h1>${li}
<div class="f"><span class="y">📌 Guárdalo</span><span>@juliocesarsumidero2013</span><span>No es asesoría financiera</span></div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});await p.setContent(html);await p.screenshot({path:'checklist.png'});await b.close();})();
