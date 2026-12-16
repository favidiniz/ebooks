# Web de Tryangle (con cotizador)

La página tiene: inicio animado, servicios, la banda "Conversemos", un cotizador por pestañas, trabajos (galería), testimonios y contacto.
El cliente elige servicios y te manda su pedido por WhatsApp (sin precios).
Todos los botones de WhatsApp van al +1 (407) 580-5391.

## Paso a paso para ponerla en línea (gratis, unos 10 minutos)

Hazlo desde una **computadora**. Desde el teléfono no se puede arrastrar la carpeta.

1. **Descarga** `Tryangle_Web.zip`.
2. **Descomprímelo**:
   - Mac: doble clic.
   - Windows: clic derecho → *Extraer todo*.

   Te queda una carpeta `cotizador` con `index.html`, `assets` y este LEEME.
3. **Pruébala en tu compu (opcional):** doble clic en `index.html` y se abre en tu navegador. Así se verá.
4. **Crea tu cuenta en Netlify:** entra a **https://app.netlify.com/drop**. Puedes registrarte con Google, con el correo de la agencia.
5. **Sube la web:** arrastra la **carpeta `cotizador` completa** al recuadro que dice *Drag and drop your site output folder here*.
   - Arrastra la carpeta, no el .zip y no solo el index.html.
   - En unos segundos te da un link tipo `https://nombre-raro-123.netlify.app`. Tu web ya está en línea.
6. **Ponle un nombre bonito:** en tu sitio ve a *Site configuration → Site details → Change site name*. Escribe `tryangle` (o `tryangleagency` si ese ya está tomado) → **Save**. Tu link queda `https://tryangle.netlify.app`.
7. **Pruébala en tu teléfono:** abre el link y toca:
   - el botón verde de arriba *¿Dudas sobre algún paquete?*;
   - *Pulsa aquí para escribirnos*;
   - el botón flotante verde;
   - *Preguntar* dentro de cada pestaña;
   - arma un pedido y toca *Enviar por WhatsApp*.

   Todos deben abrir WhatsApp con el mensaje ya escrito, dirigido a tu número.
8. **Compártela:**
   - Instagram → *Editar perfil → Enlaces → Agregar enlace externo* → pega el link.
   - Úsala también en historias (sticker de enlace), en tu estado de WhatsApp y en tu firma de correo.

## Cuando quieras cambiar algo

1. Pídeme el cambio por el chat. Te doy un ZIP nuevo.
2. Descomprímelo.
3. En Netlify entra a tu sitio → pestaña **Deploys**.
4. Arrastra la nueva carpeta `cotizador` al recuadro de abajo (*Need to update your site? Drag and drop…*).

El link sigue siendo el mismo.

## Dominio propio (opcional, ~€10–15/año)

Por ejemplo `tryangle.studio` o `tryangleagency.com`.

- Cómpralo directo en Netlify: *Domain management → Add a domain → Register*.
- O cómpralo en Namecheap o Porkbun y conéctalo en Netlify con *Add a domain you already own*. Netlify te dice qué copiar.

El certificado de seguridad (https) es automático.

## Actualización automática (opcional, avanzado)

Puedes conectar el sitio al repositorio de GitHub y se actualiza solo con cada cambio:

1. En Netlify: *Add new site → Import an existing project → GitHub*.
2. Elige el repo y la rama `claude/sleepy-noether-d6w0ii`.
3. En *Base directory* pon `branding-tryangle/web/cotizador`. Deja vacío el build command.

## Cambiar cosas por tu cuenta

Abre `index.html` con cualquier editor de texto y busca `CONFIGURACIÓN`:

- `WHATSAPP` → el número que recibe los mensajes. Solo números, con código de país (`14075805391`).
- `ASK` → los mensajes de los botones "Conversemos / Preguntar" (general, redes, branding, papeleria, contenido).
- `TABS` → las pestañas del cotizador y sus servicios (`label` = nombre, `sub` = descripción).
- `TRABAJOS` → tus proyectos. Para agregar uno:
  1. Crea una carpeta en `assets/trabajos/`, por ejemplo `assets/trabajos/boda-ana/`.
  2. Pon las fotos numeradas: `01.jpg`, `02.jpg`, `03.jpg`… La 01 es la portada. Mejor verticales 4:5, máx. 1300 px.
  3. Agrega una línea: `{cat:'papeleria', title:'Boda de Ana', sub:'Invitaciones y mesa', dir:'boda-ana', n:3},`
     `cat` puede ser `redes`, `branding`, `papeleria` o `contenido`.

Guarda y vuelve a subir la carpeta en *Deploys*.
