# Cotizador Tryangle

Página de una sola pantalla: el cliente elige servicios y te envía su pedido por WhatsApp (sin precios).

## Publicarla gratis (Netlify Drop, 2 minutos)
1. Entra a https://app.netlify.com/drop y crea una cuenta gratis.
2. Arrastra la carpeta `cotizador` completa (con `index.html` y `assets`).
3. Netlify te da un link tipo `algo.netlify.app`. En *Site settings → Change site name* ponle `tryangle` → `tryangle.netlify.app`.
4. Ese link va en la bio de Instagram o en tus historias.

Dominio propio (opcional, ~€10–15/año): cómpralo en Namecheap, Porkbun o en el mismo Netlify (*Domain management → Add a domain*) y sigue los pasos que te muestra.

## Cambiar servicios o el WhatsApp
Abre `index.html` con cualquier editor de texto y busca `CONFIGURACIÓN`:
- `WHATSAPP = '14075805391'` → el número que recibe las cotizaciones (solo números, con código de país).
- `CATALOGO` → cada servicio tiene `label` (nombre) y `sub` (descripción). Puedes agregar, quitar o renombrar servicios. No se muestran precios: el cliente te envía su selección y tú le respondes con el presupuesto.
Guardas y vuelves a arrastrar la carpeta a Netlify (Deploys → arrastrar).
