// Anima el logo 3D flotante: flota, gira a un lado y al otro, y un brillo cruza el cristal.
// Uso: node animar.js  -> frames/ ; luego ffmpeg (ver README en el commit)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const S = 1080, FPS = 30, SEG = 6, N = FPS * SEG;
const img = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, '../3d/kubbi-3d-flotante.png')).toString('base64');
const html = `<!DOCTYPE html><html><body style="margin:0;background:#040b16">
<div id="st" style="width:${S}px;height:${S}px;position:relative;overflow:hidden;perspective:1600px;
 background:radial-gradient(circle at 50% 45%,#0c2340 0%,#06121f 55%,#030810 100%)">
 <div id="lg" style="position:absolute;inset:0;transform-style:preserve-3d">
  <img src="${img}" style="width:100%;height:100%;display:block;
   -webkit-mask-image:radial-gradient(ellipse 46% 50% at 50% 48%,#000 72%,transparent 100%)">
  <div id="sh" style="position:absolute;inset:0;mix-blend-mode:screen;
   -webkit-mask-image:radial-gradient(ellipse 35% 40% at 50.3% 48.5%,#000 92%,transparent 100%)"></div>
 </div>
</div></body></html>`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: S, height: S }, deviceScaleFactor: 1 });
  await p.setContent(html); await p.waitForTimeout(300);
  fs.mkdirSync(path.join(__dirname, 'frames'), { recursive: true });
  for (let i = 0; i < N; i++) {
    const t = i / N, a = 2 * Math.PI * t;
    const ry = 16 * Math.sin(a);               // gira a la derecha y luego a la izquierda
    const rx = 5 * Math.sin(2 * a);            // cabeceo suave
    const y = -18 * Math.sin(2 * a + 0.6);     // flota arriba y abajo
    const sc = 0.92 + 0.02 * Math.cos(a);
    const sx = -60 + 220 * ((t * 2) % 1);      // dos destellos por ciclo, en direcciones alternas
    const dir = (Math.floor(t * 2) % 2) ? 245 : 115;
    await p.evaluate(([ry, rx, y, sc, sx, dir]) => {
      document.getElementById('lg').style.transform = `translateY(${y}px) rotateY(${ry}deg) rotateX(${rx}deg) scale(${sc})`;
      document.getElementById('sh').style.background =
        `linear-gradient(${dir}deg,transparent ${sx - 12}%,rgba(140,220,255,.0) ${sx - 8}%,rgba(200,240,255,.55) ${sx}%,rgba(255,215,140,.25) ${sx + 4}%,transparent ${sx + 10}%)`;
    }, [ry, rx, y, sc, sx, dir]);
    await p.screenshot({ path: path.join(__dirname, 'frames', `f${String(i).padStart(4, '0')}.png`) });
  }
  await b.close();
})();
