# Caso real · MAGNO (Accesorios Apple)

- `logo-vectorial/`: logo de MAGNO **reconstruido en vector** a partir de los PNG del Drive. Los originales tenían bordes irregulares porque venían de imagen. Aquí está en geometría exacta: barras a 45°, anillo concéntrico y separaciones uniformes. Va en SVG y en PNG de 3000 px, en negro y blanco: isotipo, letras, logotipo vertical y variación horizontal.
  - El anillo usa Gris Cupertino `#8E8E93` de la paleta oficial. En los PNG originales el gris variaba entre versiones.
  - «ACCESORIOS APPLE» está en Montserrat (OFL) y cada letra se alineó con el original.
- `fuente/`: motor de animación (HTML con `seek(t)` determinista), un módulo 3D (`m3d.js`, three.js) para el isotipo en metal y los scripts que generan el logo (`iso.py`, `word.py` y `logo.py`).
- `revision/`: pruebas fijas para aprobar.

Tipografías del carrusel: Barlow y Montserrat (OFL). La Apex del Drive es *Trial*, de uso personal y sin ñ ni tildes.
