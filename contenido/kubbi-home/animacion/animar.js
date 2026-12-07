// Logo 3D flotante animado, v2: 4 movimientos distintos, más rápido.
// 1) se mece a los lados  2) cabecea arriba/abajo  3) late con zoom y se ladea  4) da una vuelta completa como moneda
// Uso: node animar.js && ffmpeg ... (ver commit)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const S = 1080, FPS = 30, FASE = 2.2, NF = Math.round(FPS * FASE), N = NF * 4;
const img = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, '../3d/kubbi-3d-flotante.png')).toString('base64');
const mask = '-webkit-mask-image:radial-gradient(ellipse 46% 50% at 50% 48%,#000 72%,transparent 100%)';
const html = `<!DOCTYPE html><html><body style="margin:0;background:#040b16">
<div style="width:${S}px;height:${S}px;position:relative;overflow:hidden;perspective:1500px;
 background:radial-gradient(circle at 50% 45%,#0c2340 0%,#06121f 55%,#030810 100%)">
 <div id="lg" style="position:absolute;inset:0;transform-style:preserve-3d">
  <img src="${img}" style="position:absolute;inset:0;width:100%;height:100%;backface-visibility:hidden;${mask}">
  <img src="${img}" style="position:absolute;inset:0;width:100%;height:100%;backface-visibility:hidden;transform:rotateY(180deg);${mask}">
  <div id="sh" style="position:absolute;inset:0;mix-blend-mode:screen;backface-visibility:hidden;
   -webkit-mask-image:radial-gradient(ellipse 35% 40% at 50.3% 48.5%,#000 92%,transparent 100%)"></div>
 </div>
</div></body></html>`;
const ease = u => u < .5 ? 4 * u ** 3 : 1 - (-2 * u + 2) ** 3 / 2;
function pose(i) {
  const f = Math.floor(i / NF), u = (i % NF) / NF, s = Math.sin(2 * Math.PI * u), s2 = Math.sin(4 * Math.PI * u);
  const env = Math.sin(Math.PI * u); // empieza y termina en reposo
  const p = { ry: 0, rx: 0, rz: 0, y: -10 * Math.sin(2 * Math.PI * (i / N) * 4), sc: .92 };
  if (f === 0) p.ry = 24 * s2 * env;                         // se mece rápido a los lados
  if (f === 1) { p.rx = 14 * s2 * env; p.y += -30 * env; }   // cabecea y sube
  if (f === 2) { p.sc = .92 + .08 * env; p.rz = 7 * s2 * env; } // late y se ladea
  if (f === 3) { p.ry = 360 * ease(u); p.sc = .92 - .06 * env; } // vuelta completa de moneda
  return p;
}
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: S, height: S }, deviceScaleFactor: 1 });
  await pg.setContent(html); await pg.waitForTimeout(300);
  fs.mkdirSync(path.join(__dirname, 'frames'), { recursive: true });
  for (let i = 0; i < N; i++) {
    const p = pose(i), u = (i % NF) / NF;
    const sx = -40 + 180 * u, dir = (Math.floor(i / NF) % 2) ? 245 : 115;
    await pg.evaluate(([p, sx, dir]) => {
      document.getElementById('lg').style.transform =
        `translateY(${p.y}px) rotateY(${p.ry}deg) rotateX(${p.rx}deg) rotateZ(${p.rz}deg) scale(${p.sc})`;
      document.getElementById('sh').style.background =
        `linear-gradient(${dir}deg,transparent ${sx - 10}%,rgba(200,240,255,.55) ${sx}%,rgba(255,215,140,.25) ${sx + 4}%,transparent ${sx + 10}%)`;
    }, [p, sx, dir]);
    await pg.screenshot({ path: path.join(__dirname, 'frames', `f${String(i).padStart(4, '0')}.png`) });
  }
  await b.close();
})();
