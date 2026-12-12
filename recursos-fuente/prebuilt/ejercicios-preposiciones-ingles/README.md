# Ejercicios de preposiciones (from, for, with, to, about, by)

Hecho fuera de `build.py` (diseño propio con secciones por niveles), por eso en `src/data/recursos.json` lleva `"prebuilt": true`.

- `content.py`: los ejercicios y sus respuestas.
- `build.py`: monta el HTML. Baraja el orden de las preguntas y rechaza cualquier orden en el que las respuestas se repitan más de dos veces seguidas o sigan un patrón (for, by, to, for, by...).
- `render.py`: lo pasa a PDF con Playwright y pone el fondo crema en los márgenes.

`SITE=1 python3 build.py && SITE=1 python3 render.py` genera la versión de la web (pie con profedeenglish.com, bloque "Deja de bloquearte en 90 días" con enlace UTM y el foro mencionado solo para miembros). Sin `SITE=1` sale la versión para la comunidad de Skool. Las rutas apuntan a `/home/claude/`; cámbialas si lo generas en otro sitio.
