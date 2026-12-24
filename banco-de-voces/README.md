# Banco de voces

Voces aprobadas para reutilizar en otros proyectos. En `muestras/` se oye cada una con un texto neutro.

| Voz | Cómo es | Estado |
|---|---|---|
| `varon_1` | La más masculina y natural, suena mayor | Favorita |
| `varon_2` | La misma, apenas más joven | Aprobada |
| `varon_3` | Niño de 10 a 12 años, sereno | Aprobada |
| `nino_7` | La `varon_1` llevada a unos 7 años | Por aprobar |

Para usar una: `python3 generar_voz.py nino_7 guion.txt salida.wav`

- Cada generación sale un poco distinta: hacer dos o tres tomas y elegir.
- Para que no suene sobreactuada, escribir el guion sin signos de exclamación.
- No subir más el tono: ahí aparece el efecto ardilla.
