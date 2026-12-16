# Web de Tryangle (con cotizador)

Página completa: inicio animado, servicios, cotizador por pestañas, trabajos (galería), testimonios y contacto.
El cliente elige servicios y te envía su pedido por WhatsApp (sin precios).

## Publicarla gratis (Netlify Drop, 2 minutos)
1. Entra a https://app.netlify.com/drop y crea una cuenta gratis.
2. Arrastra la carpeta `cotizador` completa (con `index.html` y `assets`).
3. Netlify te da un link tipo `algo.netlify.app`. En *Site configuration → Change site name* ponle `tryangle` → `tryangle.netlify.app`.
4. Ese link va en la bio de Instagram y en tus historias.

Dominio propio (opcional, ~€10–15/año): cómpralo en Namecheap, Porkbun o en el mismo Netlify (*Domain management → Add a domain*).

## Cambiar cosas
Abre `index.html` con cualquier editor de texto y busca `CONFIGURACIÓN`:
- `WHATSAPP` → el número que recibe los pedidos (solo números, con código de país).
- `TABS` → las pestañas del cotizador y sus servicios (`label` = nombre, `sub` = descripción).
- `TRABAJOS` → tus proyectos. Para agregar uno:
  1. Crea una carpeta en `assets/trabajos/`, por ejemplo `assets/trabajos/boda-ana/`.
  2. Pon las fotos numeradas: `01.jpg`, `02.jpg`, `03.jpg`… (la 01 es la portada; mejor verticales 4:5, máx. 1300 px).
  3. Agrega una línea: `{cat:'papeleria', title:'Boda de Ana', sub:'Invitaciones y mesa', dir:'boda-ana', n:3},`
     (`cat` puede ser `redes`, `branding`, `papeleria` o `contenido`).
Guardas y vuelves a arrastrar la carpeta a Netlify (Deploys → arrastrar).
