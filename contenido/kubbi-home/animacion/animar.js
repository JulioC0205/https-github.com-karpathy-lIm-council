// Logo Kubbi Home animado v3: aparece y desaparece con estilos distintos.
// Secuencia (14 s, en bucle): aparece girando desde lejos con destello -> se mece -> se cierra/abre en círculo
// -> falla digital (glitch) -> doble vuelta de moneda -> se va/vuelve en franjas -> late -> sale disparado
// y entra por el otro lado -> se encoge en un punto de luz y estalla.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const S = 1080, FPS = 30, T = 14, N = FPS * T;
const img = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, '../3d/kubbi-3d-flotante.png')).toString('base64');
const html = `<!DOCTYPE html><html><head><style>
body{margin:0;background:#030810}
#st{width:${S}px;height:${S}px;position:relative;overflow:hidden;background:radial-gradient(circle at 50% 45%,#0c2340 0%,#06121f 55%,#030810 100%)}
.full{position:absolute;inset:0}
#mk{perspective:1500px}
#lg{transform-style:preserve-3d}
.face{position:absolute;inset:0;width:100%;height:100%;backface-visibility:hidden;-webkit-mask-image:radial-gradient(ellipse 46% 50% at 50% 48%,#000 72%,transparent 100%)}
#sh{mix-blend-mode:screen;backface-visibility:hidden;-webkit-mask-image:radial-gradient(ellipse 35% 40% at 50.3% 48.5%,#000 92%,transparent 100%)}
.sl{position:absolute;left:0;width:100%;background-image:url(${img});background-size:${S}px ${S}px}
#gl{-webkit-mask-image:radial-gradient(ellipse 46% 50% at 50% 48%,#000 72%,transparent 100%)}
#fl{background:radial-gradient(circle at 50% 48%,rgba(255,240,200,.95),rgba(217,164,65,.5) 18%,transparent 45%);opacity:0}
#rg{left:50%;top:48%;width:400px;height:400px;margin:-200px 0 0 -200px;border-radius:50%;border:10px solid #e8b75a;box-shadow:0 0 40px #e8b75a,inset 0 0 40px #7fd8ff;opacity:0}
</style></head><body><div id="st">
 <div id="mk" class="full"><div id="lg" class="full">
  <img class="face" src="${img}"><img class="face" src="${img}" style="transform:rotateY(180deg)">
  <div id="sh" class="full"></div></div></div>
 <div id="gl" class="full" style="display:none"></div>
 <div id="rg" style="position:absolute"></div>
 <div id="fl" class="full"></div>
</div>
<script>
const S=${S};
const gl=document.getElementById('gl');
const NS=12;
for(let k=0;k<NS;k++){const d=document.createElement('div');d.className='sl';d.style.top=(k*S/NS)+'px';d.style.height=(S/NS+1)+'px';d.style.backgroundPosition='0 '+(-k*S/NS)+'px';gl.appendChild(d)}
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const seg=(t,a,b)=>cl((t-a)/(b-a));
const eio=u=>u<.5?4*u**3:1-(-2*u+2)**3/2;
const eout=u=>1-(1-u)**3;
const back=u=>{const c=1.9;return 1+(c+1)*(u-1)**3+c*(u-1)**2};
let seed=1;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
window.render=function(t){
  let ry=0,rx=0,rz=0,x=0,y=-10*Math.sin(2*Math.PI*t/1.75),sc=.92,op=1,blur=0,mask='none',fl=0,rgO=0,rgS=1,glitch=false;
  // 1 aparece girando desde lejos (0-1.2)
  if(t<1.2){const u=eout(seg(t,0,1.0));sc=.12+.8*u;rz=-200*(1-u);blur=24*(1-u);op=u;
    const f=seg(t,.85,1.2);fl=Math.sin(Math.PI*f)*.9;rgO=(1-f)*(f>0);rgS=.6+1.6*f}
  // 2 se mece (1.2-3.0)
  else if(t<3.0){const u=seg(t,1.2,3.0);ry=26*Math.sin(4*Math.PI*u)*Math.sin(Math.PI*u)}
  // 3 se cierra en circulo y se abre (3.0-4.2)
  else if(t<4.2){const r=t<3.6?(1-eio(seg(t,3.0,3.6))):eio(seg(t,3.6,4.2));const R=10+r*720;
    mask='radial-gradient(circle at 50% 48%,#000 '+R+'px,transparent '+(R+25)+'px)';
    if(t>=3.6){const f=seg(t,3.6,4.1);rgO=(1-f);rgS=.3+1.5*f}}
  // 4 glitch (4.2-5.4)
  else if(t<5.4){if(t>4.6&&t<5.3)glitch=true; if(t>4.6&&t<5.3&&Math.floor(t*30)%7===3)op=0}
  // 5 doble vuelta de moneda (5.4-7.2)
  else if(t<7.2){const u=seg(t,5.4,7.2);ry=720*eio(u);sc=.92-.1*Math.sin(Math.PI*u);y-=40*Math.sin(Math.PI*u)}
  // 6 franjas: se va y vuelve (7.2-8.6)
  else if(t<8.6){const p=t<7.9?1-eio(seg(t,7.2,7.9)):eio(seg(t,7.9,8.6));const w=72,a=t<7.9?90:0;
    mask='repeating-linear-gradient('+a+'deg,#000 0 '+(p*w)+'px,transparent '+(p*w)+'px '+w+'px)'}
  // 7 late y se ladea (8.6-10.2)
  else if(t<10.2){const u=seg(t,8.6,10.2);sc=.92+.09*Math.abs(Math.sin(3*Math.PI*u));rz=8*Math.sin(2*Math.PI*u);rx=10*Math.sin(4*Math.PI*u)}
  // 8 sale disparado a la izquierda y entra por la derecha (10.2-11.6)
  else if(t<11.6){if(t<10.7){const u=seg(t,10.2,10.7)**2;x=-1300*u;blur=20*u;ry=-35*u}
    else{const u=seg(t,10.7,11.6);x=1300*(1-back(u));blur=20*(1-cl(u*2));ry=30*(1-back(u))}}
  // 9 flota (11.6-12.9)
  else if(t<12.9){const u=seg(t,11.6,12.9);rx=-12*Math.sin(2*Math.PI*u);ry=12*Math.sin(2*Math.PI*u)}
  // 10 se encoge en un punto de luz (12.9-14)
  else{const u=eio(seg(t,12.9,13.6));sc=.92*(1-u)+.01;op=1-seg(t,13.4,13.6);rz=180*u;fl=Math.sin(Math.PI*seg(t,13.3,13.9))*.95}
  const lg=document.getElementById('lg'),mk=document.getElementById('mk');
  lg.style.transform='translate('+x+'px,'+y+'px) rotateY('+ry+'deg) rotateX('+rx+'deg) rotateZ('+rz+'deg) scale('+sc+')';
  mk.style.opacity=glitch?0:op; mk.style.filter=blur?'blur('+blur+'px)':'none';
  mk.style.webkitMaskImage=mask;
  const sx=-40+180*((t/1.75)%1),dir=(Math.floor(t/1.75)%2)?245:115;
  document.getElementById('sh').style.background='linear-gradient('+dir+'deg,transparent '+(sx-10)+'%,rgba(200,240,255,.55) '+sx+'%,rgba(255,215,140,.25) '+(sx+4)+'%,transparent '+(sx+10)+'%)';
  gl.style.display=glitch?'block':'none';
  if(glitch){seed=Math.floor(t*30)*97+13;gl.style.opacity=op;
    for(const d of gl.children){const off=(rnd()<.45)?(rnd()-.5)*160:0;d.style.transform='translateX('+off+'px) scale(.92)';d.style.transformOrigin='50% '+(540-parseFloat(d.style.top))+'px';
      d.style.filter=rnd()<.3?'hue-rotate('+(rnd()<.5?140:-60)+'deg) saturate(2)':'none'}}
  document.getElementById('fl').style.opacity=fl;
  const rg=document.getElementById('rg');rg.style.opacity=rgO;rg.style.transform='scale('+rgS+')';
};
</script></body></html>`;
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: S, height: S }, deviceScaleFactor: 1 });
  await pg.setContent(html); await pg.waitForTimeout(400);
  fs.mkdirSync(path.join(__dirname, 'frames'), { recursive: true });
  for (let i = 0; i < N; i++) {
    await pg.evaluate(t => window.render(t), i / FPS);
    await pg.screenshot({ path: path.join(__dirname, 'frames', `f${String(i).padStart(4, '0')}.png`) });
  }
  await b.close();
})();
