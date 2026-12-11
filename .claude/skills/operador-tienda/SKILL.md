---
name: operador-tienda
description: Manual de operación de la tienda Kubbi Home (TikTok Shop + CJ). Úsala cuando la tienda se pare, falle una publicación, haya que entrar a TikTok Seller Center, conectar almacenes, publicar productos, subir videos o revisar pedidos. Contiene todo lo que se hizo el 11 dic 2026, dónde está cada cosa y cómo se entró.
---

# Operador de la tienda Kubbi Home

Lee también `LECCIONES.md` y la skill `contador-tienda` (ganancia mínima del 25%).

## Datos de la tienda (comprobados el 11 dic 2026)
- Tienda: **Kubbi Home**, TikTok Shop US. Id en CJ: `2612112101453531200` (tiktok_us, USD).
- **Correo para entrar a TikTok Seller: juliocesarsumidero2013@gmail.com.** Ahí llegan todos los correos de TikTok Shop.
  (juliocesarre2020@gmail.com NO tiene cuenta de TikTok Shop: TikTok responde "We couldn't find an account".)
- Gmail conectado (herramienta Gmail) = la cuenta sumidero2013: sirve para leer códigos y avisos de TikTok.
- Almacén actual en TikTok: "U.S Pickup Warehouse" (id 7716365832365541133) = casa de Julio en West Palm Beach. También es el almacén de devoluciones.
- Pagos de TikTok: cada lunes. El banco lo pone **solo Julio** (My Account > Account Setting > Bank Accounts, según la ayuda oficial de TikTok US). Nunca pedir, guardar ni escribir números de banco.

## Herramientas y cómo se entra
1. **CJ (MCP `mcp__Cj__*`)**: buscar productos, calcular envío, publicar a TikTok (`publish_product_async`, luego `query_publish_status` cada ≥5 s). Límite: 1 llamada por segundo.
   - Solo se publican productos `ORDINARY_PRODUCT`; los `SUPPLIER_SHIPPED_PRODUCT` (p. ej. Vevor) dan "Unavailable product type".
   - Formato que funciona para variantes: `{variantId, price, shippingCost, image, options:[{optionName:"Color", optionValue:"Black"}]}`, con `needUploadImgOptionName:"Color"`, `productOptionNameList:["Color"]`, `sourceCountryCode:"US"`, `logisticsWay:"USPS+"`.
   - No hay herramienta CJ para enlazar almacenes ("Inventory Sync Settings"); `get_inventory_sync_settings` solo lee.
2. **TikTok Seller Center**: ninguna herramienta conectada entra. Se entra con **Hyperbrowser** (Composio, cuenta instantánea):
   - `HYPERBROWSER_CREATE_SESSION` con `timeout_minutes:60`, `profile:{id:"80ee452e-ce55-4dcc-9bf0-8d0435f0a10c.aD7jL1X62VAqf", persist_changes:true}` (el perfil guarda la entrada de Julio), `enable_web_recording:false`, `use_stealth:true`. Cuesta $0.10 por hora (lo cobra Composio).
   - Devuelve `liveUrl` (Julio lo abre y escribe su clave él mismo) y `wsEndpoint` (yo lo manejo con Playwright).
   - **Error que cerró la primera sesión:** si el script se desconecta (process.exit), Hyperbrowser cierra el navegador. Usar `hb_keep.js` (en esta carpeta) en segundo plano: se queda conectado ~57 min, escribe la página actual en `hb_state.txt` y ejecuta el código que se ponga en `hb_cmd.js` (variables `p`, `ctx`, `fs`). Escribir resultados a un archivo nuevo con `fs.writeFileSync`.
   - Las coordenadas de las capturas no son las de la página: hacer clic por elemento, no por píxel.
   - Para ver una sesión cerrada: `HYPERBROWSER_GET_SESSION_DETAILS` con el id completo (con el sufijo tras el punto).
3. **Videos**: TikTok no está conectado en Composio (0 cuentas). No está comprobado que se puedan subir desde Hyperbrowser. Los guantes no traen video en CJ.

## Páginas útiles de TikTok Seller (US)
- Almacenes: `https://seller-us.tiktok.com/logistics/warehouse-setting?shop_region=US`
  ("Add warehouse" > "United States" abre el formulario: nombre, contacto, teléfono de 10 dígitos, dirección (35 caracteres), estado/ciudad (lista "Please select"), ZIP, regiones de envío).
- Otras: `/logistics/shipping-template`, `/order/shipping-settings`, `/logistics/fulfillment-setting`, `/profile/account-setting/warehouse`.

## Problema principal y estado (11 dic 2026, 22:25 UTC)
- Publicar desde CJ falla con: **"The store warehouse is not bound. Please configure the CJ warehouse in the TikTok Shop backend"**.
- Solución según el soporte de CJ: crear en TikTok un almacén con la **dirección exacta del almacén de CJ**, copiada carácter por carácter (no aceptar la dirección "estandarizada" que sugiere TikTok). Después, en My CJ > Store Authorization > TikTok-US > Inventory Sync Settings, enlazarlo y pulsar "Sync and Save Now". El almacén Chino está desactivado; usar Ontario.
- Almacén de CJ elegido: **US Ontario Warehouse** (id `57d5ba2de9904039af38f04948900fea`), que tiene los guantes (2447 unidades):
  1800 S. Archibald Ave.DOCK 1-10, Ontario, California 91761. Contacto ZHANGWEI, +1 626 550 6571.
- **Hecho (22:30 UTC):** almacén creado en TikTok: "CJ US Ontario Warehouse", **Warehouse ID 7718154640484501262**, con la dirección exacta de CJ (se eligió "Current address", no la sugerida). Estado/ciudad: California - Ontario. No es almacén de devoluciones.
- **Siguiente paso:** reintentar `publish_product_async` de los guantes. Si sigue el error de almacén no enlazado, el enlace se hace en CJ: menú izquierdo Apps > TikTok Shop US > menú "…" al final de la fila de Kubbi Home > Inventory Sync Setting > bloque "Connect US Ontario Warehouse" (ruta comprobada en la guía oficial de CJ con fotos, 11 dic 2026; la página /mine/authorize/authorizeList/undefined sale vacía) (sitio web de CJ. OJO: desde Hyperbrowser CJ queda trabado en la verificación de Cloudflare; hacerlo Julio en su propia computadora), luego "Sync and Save Now".

## Producto listo para publicar
- Guantes con calefacción USB, pid `2411260317241602700`. Variantes: Black `2411260317241602800`, Pink `2411260317241603000`.
- Costo $6.97 + envío USPS+ $6.96 (3–7 días). Precio de venta $27.99: según el contador queda ~$7.03 (25%).
- Categoría TikTok `1367440` (padres 605248 > 905224 > 906120).
- Julio lo aprobó ("si adelante"). Fotos: las de `get_product_detail`.

## Otros datos
- Saldo de CJ: $0 y pago automático apagado. Antes de la primera venta, Julio tiene que decidir cómo se le paga a CJ; no recargar sin su "sí".
- Proyectos pausados el 11 dic: bolsa, competencia y Kalshi (tareas programadas apagadas).
