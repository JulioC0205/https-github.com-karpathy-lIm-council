const {chromium}=require('playwright');
// Icono: casa cuyo interior es un organizador de 4 cubículos (cubbies)
const icon=(c1,c2,acc)=>`<svg viewBox="0 0 200 190" width="100%" height="100%">
 <path d="M100 8 L192 84 Q196 88 190 88 L176 88 L176 172 Q176 182 166 182 L34 182 Q24 182 24 172 L24 88 L10 88 Q4 88 8 84 Z" fill="${c1}"/>
 <rect x="44" y="96" width="52" height="34" rx="7" fill="${c2}"/>
 <rect x="104" y="96" width="52" height="34" rx="7" fill="${acc}"/>
 <rect x="44" y="138" width="52" height="34" rx="7" fill="${acc}"/>
 <rect x="104" y="138" width="52" height="34" rx="7" fill="${c2}"/>
 <circle cx="100" cy="60" r="10" fill="${c2}"/></svg>`;
const verde='#1f6f6b', crema='#fff6ea', coral='#f2836b';
const pages={
 // Para la foto de perfil de la tienda (se recorta en círculo)
 'logo-perfil':`<body style="margin:0;width:1080px;height:1080px;background:${verde};display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:'DejaVu Sans',sans-serif">
  <div style="width:400px;height:380px">${icon(crema,verde,coral)}</div>
  <div style="color:${crema};font-size:150px;font-weight:800;letter-spacing:-3px;line-height:1;margin-top:30px">kubbi</div>
  <div style="color:${coral};font-size:52px;font-weight:700;letter-spacing:22px;margin-top:10px;padding-left:22px">HOME</div></body>`,
 // Versión horizontal sobre fondo claro (banner, etiquetas)
 'logo-horizontal':`<body style="margin:0;width:1600px;height:600px;background:${crema};display:flex;align-items:center;justify-content:center;gap:50px;font-family:'DejaVu Sans',sans-serif">
  <div style="width:300px;height:285px">${icon(verde,crema,coral)}</div>
  <div><div style="color:${verde};font-size:190px;font-weight:800;letter-spacing:-4px;line-height:.9">kubbi</div>
  <div style="color:${coral};font-size:64px;font-weight:700;letter-spacing:30px;margin-top:14px">HOME</div></div></body>`,
};
(async()=>{const b=await chromium.launch();
 for(const [n,h] of Object.entries(pages)){const [w,ht]=n==='logo-perfil'?[1080,1080]:[1600,600];
  const p=await b.newPage({viewport:{width:w,height:ht}});await p.setContent('<html><head><meta charset="utf-8"></head>'+h+'</html>');await p.screenshot({path:n+'.png'});}
 await b.close();})();
