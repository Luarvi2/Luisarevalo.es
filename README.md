# luisarevalo.es

Web personal de Luis Arévalo: su historia, su experiencia y un blog sobre lo que aprende usando la IA.

Se publica con GitHub Pages en https://luisarevalo.es

## Cómo se edita

El contenido está en `src/`: un archivo por idioma (`body.es.html`, `body.en.html`, `body.de.html`), más `style.css` y `script.js`.
Los artículos del blog están en `src/posts/<slug>/`: `meta.json` (fecha, título, descripción y tiempo de lectura en cada idioma) y un archivo por idioma con el texto. Con `"draft": true` un artículo no se publica.

Después de cambiar algo, ejecuta `python3 build.py`: regenera las portadas, una página por artículo y el RSS (`feed.xml`) de cada idioma.

`build.py` también genera:

- **Versión para agentes de IA**: cada página tiene al lado su versión en Markdown (`index.html.md`), y en la raíz hay un `llms.txt` que resume la web. El interruptor "Humano / Agente" de la cabecera muestra esa versión dentro de la web. La conversión está en `agent.py`.
- **SEO**: Open Graph y Twitter cards, datos estructurados (JSON-LD), `sitemap.xml` y `robots.txt`. Las imágenes para redes (1200×630) se generan en `img/og/` con `og.py` si está instalado Pillow (`pip install pillow`).
- **Reservar una reunión**: pon el enlace de la página de citas en `BOOKING_URL` (al principio de `build.py`). Si está vacío, el botón no aparece.

`.nojekyll` hace que GitHub Pages sirva los archivos `.md` tal cual, sin convertirlos.
