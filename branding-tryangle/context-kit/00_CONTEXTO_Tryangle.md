# CONTEXT KIT — Tryangle · Creative Studio

> Pega este texto en la conversación nueva y sube el ZIP `Tryangle_Context-Kit.zip`. Ahí están los logos, gradientes, paleta, tipografías y referencias visuales.

---

## 1. Quién es Tryangle

- **Estudio creativo boutique** dirigido por una sola persona (Fátima), con base en **Barquisimeto, Venezuela**. Trabaja también en **Caracas y Valencia** (de forma presencial) y tiene clientes en **Miami y Madrid**.
- **Servicios:** branding, redes sociales y creación de contenido, diseño gráfico y **papelería personalizada** (tarjeticas de puesto, tags, menús, toppers, invitaciones… para cenas, cumpleaños, reuniones y clases; nada de «organización de eventos»).
- **Instagram:** @tryangleagency
- **Contacto:** tryangleagency@gmail.com · WhatsApp +1 (407) 580-5391
- **Bio actual:** «Diseño para tu marca y tu evento, desde otro ángulo.»

## 2. Concepto de marca

- **Try-Angle = probar ángulos.** De ahí vienen la «y» y el triángulo. Lema y tono: **«Desde otro ángulo»** / «Todo depende del ángulo».
- **IMPORTANTE:** la marca **no tiene nada que ver con «play» ni con la música.** El tracklist y la barra de reproductor se pueden usar **solo como recurso visual** (índices, numeración, barras de progreso), nunca en el texto (nada de «dale play», «now playing», etc.).
- **Voz:** cercana, segura, con humor ligero y honesto, **profesional pero orgánica**. Frases cortas con punch. Español latino (venezolano neutro). Habla como marca («nosotros»), aunque se valora la cercanía.

## 3. Paleta (HEX)

| Color | HEX | Uso |
|---|---|---|
| Azul Noche | `#07112B` | Fondo · color núcleo, textos |
| Rosa Fucsia | `#EE1877` | Fondo · acción, acentos (en los archivos aparece como «Rosa Play») |
| Morado Eléctrico | `#7315A9` | Fondo |
| Azul Cielo | `#ABD5FD` | Fondo · aire |
| Blanco | `#FFFFFF` | Fondo |
| Verde Lima | `#CEF059` | **Solo chispa** (detalles, stickers, máx. ~10%) |
| Naranja Vibrante | `#FD6E27` | **Solo chispa** (detalles) |
| Rosa claro (apoyo) | `#FF7AB0` | Acentos sobre fondos oscuros |

**Reglas de color**
- Los fondos **siempre** son blanco, azul noche, azul cielo, o un **gradiente** de marca. Los fondos planos de rosa o morado se ven «de preescolar»: si va rosa o morado de fondo, que sea en gradiente.
- Lima y naranja **nunca** son fondo sólido; solo detalles o dentro de gradientes.
- **No hay crema** en la paleta (se eliminó).

## 4. Gradientes (protagonistas de la marca)

Deben verse **suaves, sedosos, sin pixelar ni bandas**. Están en `gradientes/`, en 4:5 y 9:16.

| Archivo | Colores | Para qué |
|---|---|---|
| `gradiente_fucsia` | rosa · morado · toque naranja | Portadas, campañas |
| `gradiente_noche` | azul noche · morado · rosa · toque cielo | Fondos oscuros elegantes |
| `gradiente_chispa` | naranja · rosa · toque lima | Máxima energía, ofertas |
| `gradiente_brisa` | cielo · blanco · morado · toque lima | Aire, cierres claros (texto en azul noche) |
| `gradiente_portada` | azul noche con morado y rosa | Portadas oscuras |
| `gradiente_cierre` | rosa → morado → noche | Cierres |

Aproximación en CSS (si se programa en HTML), por ejemplo Fucsia:
```css
background:
  radial-gradient(65% 95% at 18% 28%, #EE1877 0%, transparent 70%),
  radial-gradient(45% 65% at 92% 8%, #FD6E27 0%, transparent 70%),
  radial-gradient(63% 93% at 70% 92%, #7315A9 0%, transparent 70%),
  #7315A9;
```
Lo mejor es usar los JPG del kit como fondo, porque ya están suavizados.

## 5. Tipografías (en `tipografias/`)

- **Outfit**: títulos en ExtraBold (800) con tracking negativo (-2 a -4 px en títulos grandes), textos en Regular o Light, rótulos en SemiBold, MAYÚSCULAS y con mucho tracking (0.2–0.3 em).
- **Instrument Serif *Italic***: la palabra o frase emocional dentro del título, en rosa (o en blanco o rosa claro sobre fondos oscuros). Ejemplo: **Spoiler:** *les gustó.* / **Tu marca,** *tu evento.*
- Esa mezcla de sans bold + serif cursiva es la firma tipográfica de la marca.

## 6. Logo (en `logos/`, SVG y PNG)

- `tryangle_principal_color`: horizontal, «tryangle» en azul noche con el triángulo rosa. Para fondos claros.
- `tryangle_negativo_transparente`: horizontal en blanco con el triángulo rosa. Para fondos oscuros o gradientes.
- `tryangle_monocromo_blanco` / `_azul-noche`: una sola tinta.
- `_con-claim`: incluye «CREATIVE STUDIO» debajo. Úsalo en cierres.
- `tryangle_vertical_*`: versión apilada «try / angle». Es la de la foto de perfil.
- `isotipo_solido_*`: el triángulo solo. **Úsalo poco y nunca como logo principal**, porque solo parece un botón de play. Mejor como detalle.
- No deformar, no recolorear fuera de la paleta, no poner efectos al logo.

## 7. Lenguaje visual que le gusta (estilo brand book)

- **Gradientes** suaves como fondo protagonista.
- **Tarjetas de vidrio** (glass): blancas translúcidas, con borde fino claro y desenfoque de fondo.
- **Triángulos gruesos con brillo** (glow difuso) o rellenos de gradiente. **Siempre equiláteros, con esquinas redondeadas y trazo uniforme**: ningún lado más grueso que otro. **Nada de triángulos de línea fina.**
- **Mockups realistas y extra limpios**: mano con teléfono, primeros planos, papelería sobre la mesa, rótulos.
- **Bento grids**, mucho aire, jerarquía clara y alineación precisa.
- **Stickers** tipo píldora (por ejemplo, lima con texto azul noche), **flechas a mano alzada** y **emojis de iPhone (iOS)**: nunca los de Android o Samsung.
- **Numeración** tipo tracklist («01 / 06») y barra de progreso como recurso gráfico.
- Lo **orgánico y cercano** (capturas reales, humor) pero siempre **muy profesional**.

**Lo que NO le gusta:** fondos planos y aburridos (rosa o morado planos), diseños genéricos o «de plantilla», triángulos finos, gradientes pixelados, cualquier referencia a «play», y lo estereotípico («¡estamos de vuelta!», cuentas regresivas).

## 8. Cómo le gustan los carruseles

- **Formato:** 1080×1350 (4:5). Para historias, 1080×1920 (9:16) con márgenes seguros arriba y abajo (unos 250 px).
- **Portada con punch:** una frase corta e ingeniosa, no descriptiva (por ejemplo, «Spoiler: les gustó.» en vez de «Comentarios de clientes»). Debe incluir un elemento visual fuerte y un «Desliza →».
- Logo pequeño arriba a la izquierda en cada lámina, y pie con @tryangleagency y la numeración.
- **Una idea por lámina**, títulos cortos y un detalle de humor o un sticker.
- **Cierre con CTA:** «¿La próxima… es la tuya?» y «Cotiza en el enlace de la bio ↗», con el logo con claim.
- Preferiblemente sin numerar las láminas si se van a reordenar; si se numeran, en el orden final.
- Si se puede, también en versión **animada** (MP4): título que se revela, tarjetas que caen con rebote, stickers con pop, flechas que se dibujan.
- **Casos reales de clientes:** el carrusel puede adoptar el mundo visual del cliente (sus colores y tipografías). Tryangle firma de forma sutil, con el logo en la portada y en el cierre y una píldora de «Caso real». Ver la referencia `06_carrusel-caso-real_portada`.

## 9. Archivos del ZIP

- `logos/`: SVG y PNG de las versiones clave.
- `gradientes/`: 6 gradientes en 4:5 y 9:16.
- `paleta/`: lámina de la paleta (JPG), más `.css` y `.json` con todos los HEX y tintes.
- `tipografias/`: Outfit (Light a ExtraBold) e Instrument Serif (Regular e Italic), con licencia OFL.
- `referencias/`: piezas ya aprobadas, para que veas el estilo: brand book, plantilla de planes, carrusel de testimonios, caso real y perfil de Instagram.
