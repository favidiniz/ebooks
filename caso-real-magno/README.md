# Caso real · MAGNO (Accesorios Apple)

- `logo-vectorial/`: logo de MAGNO **reconstruido en vector** a partir de los PNG del Drive. Los originales tenían bordes irregulares porque venían de imagen. Aquí está en geometría exacta: barras a 45°, anillo concéntrico y separaciones uniformes. Va en SVG y en PNG de 3000 px, en negro y blanco: isotipo, letras, logotipo vertical y variación horizontal.
  - El anillo usa Gris Cupertino `#8E8E93` de la paleta oficial. En los PNG originales el gris variaba entre versiones.
  - «ACCESORIOS APPLE» está en Montserrat (OFL) y cada letra se alineó con el original.
- `fuente/`: motor de animación (HTML con `seek(t)` determinista), un módulo 3D (`m3d.js`, three.js) para el isotipo en metal y los scripts que generan el logo (`iso.py`, `word.py` y `logo.py`).
- `revision/`: pruebas fijas para aprobar.
- `entrega/`: MP4 (1080×1350, 30 fps, H.264, CRF 15) y PNG del último cuadro de cada lámina, más la vista previa completa.

## Cómo renderizar
```
cd fuente && WORK=/ruta/temporal ./renderall.sh 01:6.5 02:7 03:6 04:7 05:6 06:6.5 07:6.5 08:7 09:7.5 10:6.5
```
Cada lámina es un HTML con `seek(t)` determinista. Las láminas 3D (01, 04, 06, 08 y 09) usan three.js con
desenfoque de movimiento por acumulación de subcuadros (`makeAccum` en `m3d.js`).
Los mockups (letrero, caja, bolsa, papelería, web y cargador) están modelados en 3D con el logo vectorial real:
no hay imágenes generadas por IA.

## Láminas
| # | Idea | Efecto | Relación con la marca |
|---|---|---|---|
| 01 | Portada · «Una marca que encaja» | Las piezas del isotipo, en plata, se atraen y hacen *snap* magnético con ondas de carga; después, un giro rápido sobre su eje | MagSafe: imanes que encajan |
| 02 | Punto de partida | El gradiente de la portada se retira hacia el borde; letras que caen y cotas técnicas que se trazan | Precisión de producto |
| 03 | El logo | El anillo se carga de 0 a 100 %, se vuelve la O y la M sale desde detrás; el logotipo se graba con una línea de luz | Indicador de carga MagSafe |
| 04 | Anatomía | Vista desglosada en 3D con etiquetas: la M y la O (MagSafe) | Un accesorio que se acopla |
| 05 | Versiones | El logo se reacomoda (isotipo → horizontal → vertical) y las fichas encajan | Piezas que encajan |
| 06 | Paleta | Esferas con el acabado real de cada color que caen, rebotan y se acomodan | Los materiales de la propia paleta |
| 07 | Tipografía | «Aa» cortados con láser y alfabetos grabados en ráster sobre una placa de aluminio | Grabado sobre producto |
| 08 | Señalética | Letrero de acero: el MagSafe se carga y la luz recorre las letras de derecha a izquierda | La maqueta de fachada de la marca |
| 09 | Aplicaciones | Composición vista desde arriba: cada pieza cae y encaja en su sitio | Encaje magnético |
| 10 | Cierre | Lista que se carga y se marca; botón del CTA que se carga y hace «clic» | Carga completa |

Tipografías del carrusel: Barlow y Montserrat (OFL). La Apex del Drive es *Trial*, de uso personal y sin ñ ni tildes.
