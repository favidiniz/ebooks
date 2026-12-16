# Cotizador Tryangle

Página de una sola pantalla: el cliente elige servicios, ve el total y envía la cotización por WhatsApp.

## Publicarla gratis (Netlify Drop, 2 minutos)
1. Entra a https://app.netlify.com/drop y crea una cuenta gratis.
2. Arrastra la carpeta `cotizador` completa (con `index.html` y `assets`).
3. Netlify te da un link tipo `algo.netlify.app`. En *Site settings → Change site name* ponle `tryangle` → `tryangle.netlify.app`.
4. Ese link va en la bio de Instagram o en tus historias.

Dominio propio (opcional, ~€10–15/año): cómpralo en Namecheap, Porkbun o en el mismo Netlify (*Domain management → Add a domain*) y sigue los pasos que te muestra.

## Cambiar precios o el WhatsApp
Abre `index.html` con cualquier editor de texto y busca `CONFIGURACIÓN`:
- `WHATSAPP = '14075805391'` → el número que recibe las cotizaciones (solo números, con código de país).
- `CATALOGO` → cada servicio tiene `label` (nombre) y `price` (precio). `price:null` muestra "A consultar".
Guardas y vuelves a arrastrar la carpeta a Netlify (Deploys → arrastrar).
