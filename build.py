"""Genera la web a partir de src/.

  - index.html, en/index.html, de/index.html          portada en cada idioma
  - blog/<slug>/index.html (y en/, de/)                una página por artículo
  - feed.xml, en/feed.xml, de/feed.xml                 RSS de cada idioma

Cada artículo vive en src/posts/<slug>/: meta.json (fecha, títulos, descripciones)
y un archivo por idioma (es.html, en.html, de.html) con el cuerpo del texto.
Con "draft": true en meta.json el artículo no se publica.

Uso: python3 build.py            -> web para GitHub Pages
     python3 build.py --preview  -> además preview/ para la vista previa en Claude
"""
import html, json, os, re, sys
from datetime import date

import agent
import og

SITE = "https://luisarevalo.es"
LINKEDIN = "https://www.linkedin.com/in/luisarevalo-"
# Enlace a la página de reservas (Google Calendar, Calendly...). Vacío: no se muestra el botón.
BOOKING_URL = os.environ.get("BOOKING_URL", "")
# Temas del blog. Cada artículo lista sus temas en meta.json ("tags": [...]).
TAGS = {
    "defensa":       {"es": "Defensa", "en": "Defence", "de": "Verteidigung"},
    "aviacion":      {"es": "Aviación y MRO", "en": "Aviation and MRO", "de": "Luftfahrt und MRO"},
    "liderazgo":     {"es": "Liderazgo", "en": "Leadership", "de": "Führung"},
    "productividad": {"es": "Productividad", "en": "Productivity", "de": "Produktivität"},
    "agentes":       {"es": "Agentes de IA", "en": "AI agents", "de": "KI-Agenten"},
    "equipos":       {"es": "Equipos", "en": "Teams", "de": "Teams"},
    "producto":      {"es": "Producto", "en": "Product", "de": "Produkt"},
    "marketing":     {"es": "Marketing", "en": "Marketing", "de": "Marketing"},
    "seguridad":     {"es": "Seguridad", "en": "Safety", "de": "Sicherheit"},
    "futuro":        {"es": "Previsiones", "en": "Predictions", "de": "Prognosen"},
    "datos":         {"es": "Datos y medición", "en": "Data and measurement", "de": "Daten und Messung"},
}
FILTER_UI = {
    "es": {"label": "Filtrar por tema", "all": "Todos", "none": "Todavía no hay artículos sobre este tema."},
    "en": {"label": "Filter by topic", "all": "All", "none": "No articles on this topic yet."},
    "de": {"label": "Nach Thema filtern", "all": "Alle", "none": "Zu diesem Thema gibt es noch keine Artikel."},
}
# Primera visita a una página en español: si el navegador no está en español, se envía
# a la misma página en alemán o, por defecto, en inglés. Si el visitante ya eligió un
# idioma con el selector, se respeta. Va en el <head> para que no se vea el cambio.
LANG_REDIRECT = """<script>
(function () {
  try {
    if (!/(^|\\.)luisarevalo\\.es$/.test(location.hostname)) return;
    if (/bot|crawl|spider|slurp|facebookexternalhit|linkedinbot/i.test(navigator.userAgent)) return;
    if (localStorage.getItem('idioma')) return;
    var prefs = navigator.languages || [navigator.language || ''];
    var want = 'en';
    for (var i = 0; i < prefs.length; i++) {
      var l = String(prefs[i]).slice(0, 2).toLowerCase();
      if (l === 'es' || l === 'en' || l === 'de') { want = l; break; }
    }
    localStorage.setItem('idioma', want);
    if (want === 'es') return;
    var alt = document.querySelector('link[rel="alternate"][hreflang="' + want + '"]');
    if (alt) location.replace(alt.href + location.hash);
  } catch (e) {}
})();
</script>"""
FONTS = "https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&display=swap"
LANGS = {
    "es": {"dir": "", "label": "ES",
           "title": "Luis Arévalo · Defensa, aviación e IA",
           "desc": "Ingeniero aeroespacial entre Madrid y Múnich. Escribo sobre defensa y aviación, en especial el mantenimiento (MRO), cómo se mueve la industria europea y lo que la IA está cambiando en ella.",
           "back": "← Volver al blog", "new": "Nuevo", "latest": "Nuevo en el blog",
           "months": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"],
           "months_long": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
                           "septiembre", "octubre", "noviembre", "diciembre"],
           "short": "{d} {m} {y}", "long": "{d} de {m} de {y}",
           "locale": "es_ES", "lang_name": "Español",
           "mode": ["Humano", "Agente"], "mode_label": "Versión de la página",
           "agent_note": "Esta es la versión para agentes de IA: el mismo contenido en Markdown, sin diseño.",
           "copy": "Copiar", "copied": "Copiado",
           "book": "Reservar una reunión",
           "contact": 'Si trabajas en defensa o aviación, algo de lo que escribo te sirve o quieres comentar una idea, escríbeme por LinkedIn. Respondo a todo el mundo.',
           "contact_book": 'Si trabajas en defensa o aviación, algo de lo que escribo te sirve o quieres comentar una idea, reserva una reunión conmigo o escríbeme por LinkedIn. Respondo a todo el mundo.',
           "write_me": 'Escribirme en LinkedIn',
           "cta": "¿Quieres comentar este artículo o ver cómo aplicarlo en tu equipo? Hablemos."},
    "en": {"dir": "en/", "label": "EN",
           "title": "Luis Arévalo · Defence, aviation and AI",
           "desc": "Aerospace engineer between Madrid and Munich. I write about defence and aviation, especially maintenance (MRO), how European industry is moving and what AI is changing in it.",
           "back": "← Back to the blog", "new": "New", "latest": "New on the blog",
           "months": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
           "months_long": ["January", "February", "March", "April", "May", "June", "July", "August",
                           "September", "October", "November", "December"],
           "short": "{d} {m} {y}", "long": "{d} {m} {y}",
           "locale": "en_GB", "lang_name": "English",
           "mode": ["Human", "Agent"], "mode_label": "Page version",
           "agent_note": "This is the version for AI agents: the same content in Markdown, without design.",
           "copy": "Copy", "copied": "Copied",
           "book": "Book a meeting",
           "contact": 'If you work in defence or aviation, something I write helps you, or you want to discuss an idea, message me on LinkedIn. I reply to everyone.',
           "contact_book": 'If you work in defence or aviation, something I write helps you, or you want to discuss an idea, book a meeting with me or message me on LinkedIn. I reply to everyone.',
           "write_me": 'Message me on LinkedIn',
           "cta": "Want to discuss this article or see how to apply it in your team? Let's talk."},
    "de": {"dir": "de/", "label": "DE",
           "title": "Luis Arévalo · Verteidigung, Luftfahrt und KI",
           "desc": "Luft- und Raumfahrtingenieur zwischen Madrid und München. Ich schreibe über Verteidigung und Luftfahrt, besonders die Instandhaltung (MRO), wie sich die europäische Industrie bewegt und was KI darin verändert.",
           "back": "← Zurück zum Blog", "new": "Neu", "latest": "Neu im Blog",
           "months": ["Jan.", "Feb.", "März", "Apr.", "Mai", "Juni", "Juli", "Aug.", "Sept.", "Okt.", "Nov.", "Dez."],
           "months_long": ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
                           "September", "Oktober", "November", "Dezember"],
           "short": "{d}. {m} {y}", "long": "{d}. {m} {y}",
           "locale": "de_DE", "lang_name": "Deutsch",
           "mode": ["Mensch", "Agent"], "mode_label": "Version der Seite",
           "agent_note": "Das ist die Version für KI-Agenten: derselbe Inhalt als Markdown, ohne Design.",
           "copy": "Kopieren", "copied": "Kopiert",
           "book": "Termin buchen",
           "contact": 'Wenn du in der Verteidigung oder Luftfahrt arbeitest, dir etwas, das ich schreibe, weiterhilft oder du eine Idee besprechen möchtest, schreib mir auf LinkedIn. Ich antworte allen.',
           "contact_book": 'Wenn du in der Verteidigung oder Luftfahrt arbeitest, dir etwas, das ich schreibe, weiterhilft oder du eine Idee besprechen möchtest, buch einen Termin mit mir oder schreib mir auf LinkedIn. Ich antworte allen.',
           "write_me": 'Schreib mir auf LinkedIn',
           "cta": "Möchtest du über diesen Artikel sprechen oder sehen, wie du ihn in deinem Team anwendest? Lass uns reden."},
}


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(p, s):
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


def fmt_date(iso, code, long=False):
    d = date.fromisoformat(iso)
    L = LANGS[code]
    months = L["months_long"] if long else L["months"]
    return L["long" if long else "short"].format(d=d.day, m=months[d.month - 1], y=d.year)


def load_posts():
    posts = []
    base = "src/posts"
    for slug in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        meta = json.loads(read(f"{base}/{slug}/meta.json"))
        if meta.get("draft"):
            continue
        meta["slug"] = slug
        meta["body"] = {c: read(f"{base}/{slug}/{c}.html") for c in LANGS}
        posts.append(meta)
    return sorted(posts, key=lambda p: p["date"], reverse=True)


def langs_nav(cur, root, sub=""):
    links = []
    for code, L in LANGS.items():
        cur_attr = ' aria-current="true"' if code == cur else ""
        href = (root + L["dir"] + sub) or "./"
        links.append(f'<a href="{href}" hreflang="{code}" lang="{code}"{cur_attr}>{L["label"]}</a>')
    return '<span class="langs" aria-label="Idioma / Language / Sprache">' + "".join(links) + "</span>"


def posts_list(code, posts):
    # El artículo más reciente va destacado hasta que se publique el siguiente.
    items = []
    for i, p in enumerate(posts):
        t = p[code]
        cls, badge = ("post-link is-new", f'<span class="new-badge">{LANGS[code]["new"]}</span>') if i == 0 else ("post-link", "")
        tags = p.get("tags", [])
        names = " · ".join(TAGS[k][code] for k in tags)
        topics = f'<span class="topics">{names}</span>' if names else ""
        items.append(
            f'<li data-tags="{" ".join(tags)}"><a class="{cls}" href="blog/{p["slug"]}/">\n'
            f'          <span class="date">{fmt_date(p["date"], code)}</span>\n'
            f'          <span class="body">{badge}<h3>{t["title"]}</h3><p>{t["desc"]}</p>{topics}</span>\n'
            f'        </a></li>')
    return "\n        ".join(items)


def topic_filter(code, posts):
    # Solo se muestran los temas que tienen al menos un artículo. Sin JavaScript queda oculto y se ve todo.
    counts = {}
    for p in posts:
        for k in p.get("tags", []):
            counts[k] = counts.get(k, 0) + 1
    if not counts:
        return ""
    ui = FILTER_UI[code]
    buttons = [f'<button type="button" class="topic" data-topic="" aria-pressed="true">{ui["all"]}</button>']
    for k in TAGS:
        if k in counts:
            buttons.append(f'<button type="button" class="topic" data-topic="{k}" aria-pressed="false">'
                           f'{TAGS[k][code]} <span class="count">{counts[k]}</span></button>')
    return (f'<div class="topic-filter" role="group" aria-label="{ui["label"]}" hidden>' + "".join(buttons) + "</div>\n"
            f'      <p class="topic-empty" hidden>{ui["none"]}</p>')


WEEKDAYS = {
    "es": ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"],
    "en": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
    "de": ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"],
}


def short_day(iso, code):
    d = date.fromisoformat(iso)
    return f"{WEEKDAYS[code][d.weekday()]} {d:%d/%m}"


def latest_banner(code, posts):
    if not posts:
        return ""
    p = posts[0]
    return (f'<a class="latest" href="blog/{p["slug"]}/"><span class="latest-label">{LANGS[code]["latest"]}'
            f'<span class="latest-date"> · <time datetime="{p["date"]}">{short_day(p["date"], code)}</time></span></span>'
            f'<span class="latest-title">{p[code]["title"]}&nbsp;<span aria-hidden="true">→</span></span></a>')


# Antes de pintar la página: si el visitante eligió la versión para agentes, se oculta la normal
# hasta que cargue el Markdown (así no parpadea).
MODE_EARLY = "<script>try{if(localStorage.getItem('modo')==='agente')document.documentElement.classList.add('agent')}catch(e){}</script>"


def og_image(code, slug=None):
    """Imagen para redes: la tarjeta generada en img/og/ o, si no existe, la foto."""
    name = f"img/og/{slug or 'home'}-{code}.png"
    if os.path.exists(name):
        return f"{SITE}/{name}", 1200, 630
    return f"{SITE}/foto-luis.jpg", 560, 700


def person():
    return {"@type": "Person", "name": "Luis Arévalo", "url": f"{SITE}/", "image": f"{SITE}/foto-luis.jpg",
            "jobTitle": "Aerospace engineer", "knowsAbout": ["Defence programmes", "Aviation", "Aircraft maintenance (MRO)", "European defence industry", "Artificial intelligence"], "sameAs": [LINKEDIN], "knowsLanguage": ["es", "en", "de"]}


def json_ld(data):
    return ('<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(",", ":"))
            .replace("</", "<\\/") + "</script>")


def head(code, title, desc, path, og_type="website", post=None):
    L = LANGS[code]
    alt = "\n".join(f'<link rel="alternate" hreflang="{c}" href="{SITE}/{X["dir"]}{path}">' for c, X in LANGS.items())
    feed = f'{SITE}/{L["dir"]}feed.xml'
    url = f'{SITE}/{L["dir"]}{path}'
    img, iw, ih = og_image(code, post["slug"] if post else None)
    img_alt = html.escape(post[code]["title"] if post else f"Luis Arévalo · {desc}")
    locales = "\n".join(f'<meta property="og:locale:alternate" content="{X["locale"]}">' for c, X in LANGS.items() if c != code)
    t, d = html.escape(title), html.escape(desc)
    # En redes y buscadores el artículo va con su título, sin " · Luis Arévalo" (ya lo dice og:site_name).
    st = html.escape(post[code]["title"]) if post else t
    if post:
        ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": post[code]["title"], "description": desc,
              "datePublished": post["date"], "inLanguage": code, "url": url, "mainEntityOfPage": url,
              "image": img, "author": person(), "keywords": [TAGS[k][code] for k in post.get("tags", [])]}
        extra = f'\n<meta property="article:published_time" content="{post["date"]}">\n<meta property="article:author" content="Luis Arévalo">'
    else:
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "WebSite", "name": "Luis Arévalo", "url": url, "inLanguage": code, "description": desc},
            dict(person(), description=desc)]}
        extra = ""
    return f"""<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="author" content="Luis Arévalo">
<link rel="canonical" href="{url}">
{alt}
<link rel="alternate" hreflang="x-default" href="{SITE}/en/{path}">
<link rel="alternate" type="application/rss+xml" title="Luis Arévalo" href="{feed}">
<link rel="alternate" type="text/markdown" title="Markdown" href="{url}index.html.md">
<meta property="og:site_name" content="Luis Arévalo">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="{L["locale"]}">
{locales}
<meta property="og:title" content="{st}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="{iw}">
<meta property="og:image:height" content="{ih}">
<meta property="og:image:alt" content="{img_alt}">{extra}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{st}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{img}">
<meta name="twitter:image:alt" content="{img_alt}">
{json_ld(ld)}
{MODE_EARLY}
{LANG_REDIRECT if code == "es" else ""}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">"""


def document(code, head_html, body, css, js):
    return f"""<!doctype html>
<html lang="{code}">
<head>
{head_html}
<style>
html {{ -webkit-text-size-adjust: 100%; }}
body {{ margin: 0; }}
img {{ max-width: 100%; }}
[hidden] {{ display: none !important; }}
{css}</style>
</head>
<body>
{body}
<script>
{js}</script>
<script data-goatcounter="https://luisarevalo.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</body>
</html>
"""


def mode_switch(code):
    # Interruptor "Humano / Agente". Sin JavaScript, "Agente" abre el Markdown directamente.
    L = LANGS[code]
    return (f'<span class="mode" role="group" aria-label="{L["mode_label"]}" data-note="{html.escape(L["agent_note"])}" '
            f'data-copy="{L["copy"]}" data-copied="{L["copied"]}">'
            f'<a href="./" data-mode="humano" aria-current="true">{L["mode"][0]}</a>'
            f'<a href="index.html.md" data-mode="agente" type="text/markdown">{L["mode"][1]}</a></span>')


def booking_button(code, cls="btn primary"):
    if not BOOKING_URL:
        return ""
    return (f'<a class="{cls} book" href="{html.escape(BOOKING_URL)}" target="_blank" rel="noopener">'
            f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 2h2v2h6V2h2v2h3a1 1 0 0 1 1 1v15a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h3V2zm12 8H5v9h14v-9zM5 6v2h14V6H5z"/></svg>'
            f'{LANGS[code]["book"]}</a>')


def contact(code):
    # Con enlace de reservas, el botón principal es reservar y LinkedIn queda como segunda opción.
    L = LANGS[code]
    li = f'href="{LINKEDIN}" target="_blank" rel="noopener">{L["write_me"]}</a>'
    if BOOKING_URL:
        return (f'<p>{L["contact_book"]}</p>\n      <div class="actions">{booking_button(code)}'
                f'<a class="btn ghost out" {li}</div>')
    return f'<p>{L["contact"]}</p>\n      <div class="actions"><a class="btn primary" {li}</div>'


def fill(body, code):
    return body.replace("{{MODE}}", mode_switch(code)).replace("{{CONTACT}}", contact(code))


def home_body(code, posts):
    root = "../" if LANGS[code]["dir"] else ""
    body = fill(read(f"src/body.{code}.html"), code)
    return (body.replace("{{LANGS}}", langs_nav(code, root))
                .replace("{{ROOT}}", root)
                .replace("{{FILTER}}", topic_filter(code, posts))
                .replace("{{POSTS}}", posts_list(code, posts))
                .replace("{{LATEST}}", latest_banner(code, posts)))


def post_body(code, post):
    L = LANGS[code]
    root = "../../" + ("../" if L["dir"] else "")
    home = "../../"
    src = read(f"src/body.{code}.html")
    header = src[src.index('<header class="top">'):src.index("</header>") + 9]
    footer = src[src.index("<footer>"):src.index("</footer>") + 9]
    header = re.sub(r'href="#', f'href="{home}#', header)
    header = fill(header.replace("{{LANGS}}", langs_nav(code, root, f'blog/{post["slug"]}/')), code)
    t = post[code]
    cta = ""
    if BOOKING_URL:
        cta = (f'<aside class="post-cta"><p>{L["cta"]}</p><div class="actions">{booking_button(code)}'
               f'<a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></div></aside>\n      ')
    return f"""{header}

<main>
<article class="post">
  <section>
    <div class="wrap">
      <a class="back" href="{home}#blog">{L["back"]}</a>
      <span class="label">{fmt_date(post["date"], code, long=True)} · {t["read"]}</span>
      <h1 class="post-title">{t["title"]}</h1>
      {post["body"][code].strip()}
      {cta}<a class="back" href="{home}#blog">{L["back"]}</a>
    </div>
  </section>
</article>
</main>

{footer}"""


def feed(code, posts):
    L = LANGS[code]
    base = f'{SITE}/{L["dir"]}'
    items = []
    for p in posts:
        t = p[code]
        link = f'{base}blog/{p["slug"]}/'
        pub = date.fromisoformat(p["date"]).strftime("%a, %d %b %Y 08:00:00 +0000")
        items.append(f"""  <item>
    <title>{html.escape(t["title"])}</title>
    <link>{link}</link>
    <guid>{link}</guid>
    <pubDate>{pub}</pubDate>
    <description>{html.escape(t["desc"])}</description>
  </item>""")
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>
  <title>Luis Arévalo</title>
  <link>{base}</link>
  <description>{html.escape(L["desc"])}</description>
  <language>{code}</language>
{chr(10).join(items)}
</channel>
</rss>
"""


def page_md(code, page, url, title, desc, post=None):
    md = agent.to_markdown(agent.main_of(page), url)
    if post:
        md = agent.strip_title(md, title)
    return agent.front(title, url, LANGS[code]["lang_name"], desc, post["date"] if post else None) + md


def llms_txt(posts):
    """Resumen de la web para agentes (https://llmstxt.org), con enlaces a la versión Markdown."""
    en = LANGS["en"]
    out = ["# Luis Arévalo", "",
           "> Aerospace engineer with an MBA (Madrid – Munich) who worked on the Tornado and Eurofighter programmes. Luis writes about "
           "defence and aviation, especially aircraft maintenance (MRO), European defence programmes and industry, and what AI is changing in them, plus AI in operations and teams. "
           "Only public sources are used. The site is in Spanish, English and German.", "",
           "Every page has a Markdown version at the same URL plus `index.html.md`. Articles are written by Luis Arévalo.", "",
           "## Home", ""]
    for code, L in LANGS.items():
        out.append(f'- [{L["title"]}]({SITE}/{L["dir"]}index.html.md): {L["desc"]}')
    for code, L in LANGS.items():
        out += ["", f'## Blog ({L["lang_name"]})', ""]
        for p in posts:
            out.append(f'- [{p[code]["title"]}]({SITE}/{L["dir"]}blog/{p["slug"]}/index.html.md): {p[code]["desc"]}')
    out += ["", "## Contact", "", f"- [LinkedIn]({LINKEDIN}): the best way to write to Luis."]
    if BOOKING_URL:
        out.append(f"- [{en['book']}]({BOOKING_URL}): book a call with Luis.")
    out += ["", "## Optional", "", f"- [RSS feed (English)]({SITE}/en/feed.xml)", f"- [Sitemap]({SITE}/sitemap.xml)"]
    return "\n".join(out) + "\n"


def sitemap(posts):
    def entry(path, lastmod=None):
        alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{c}" href="{SITE}/{L["dir"]}{path}"/>' for c, L in LANGS.items())
        alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/en/{path}"/>'
        mod = f"\n    <lastmod>{lastmod}</lastmod>" if lastmod else ""
        return "".join(f"  <url>\n    <loc>{SITE}/{L['dir']}{path}</loc>{mod}{alts}\n  </url>\n" for L in LANGS.values())
    body = entry("", posts[0]["date"] if posts else None) + "".join(entry(f'blog/{p["slug"]}/', p["date"]) for p in posts)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            f"{body}</urlset>\n")


ROBOTS = f"""User-agent: *
Allow: /

Sitemap: {SITE}/sitemap.xml
"""


def build(out="", css="", js="", posts=()):
    pages = {}
    for code, L in LANGS.items():
        page = document(code, head(code, L["title"], L["desc"], ""), home_body(code, posts), css, js)
        pages[f'{L["dir"]}index.html'] = page
        pages[f'{L["dir"]}index.html.md'] = page_md(code, page, f'{SITE}/{L["dir"]}', L["title"], L["desc"])
        pages[f'{L["dir"]}feed.xml'] = feed(code, posts)
        for p in posts:
            t = p[code]
            path = f'blog/{p["slug"]}/'
            page = document(code, head(code, f'{t["title"]} · Luis Arévalo', t["desc"], path, "article", p),
                            post_body(code, p), css, js)
            pages[f'{L["dir"]}{path}index.html'] = page
            pages[f'{L["dir"]}{path}index.html.md'] = page_md(code, page, f'{SITE}/{L["dir"]}{path}', t["title"], t["desc"], p)
    pages["llms.txt"] = llms_txt(posts)
    pages["sitemap.xml"] = sitemap(posts)
    pages["robots.txt"] = ROBOTS
    # Sin Jekyll: GitHub Pages sirve los .md tal cual en vez de convertirlos en HTML.
    pages[".nojekyll"] = ""
    for path, content in pages.items():
        write(os.path.join(out, path), content)
    return pages


def preview_fix(s):
    # El visor de Claude necesita enlaces relativos con index.html explícito.
    def fix(m):
        path, anchor = m.group(1), m.group(2) or ""
        if not path:
            return m.group(0)
        path = "" if path == "./" else path
        return f'href="{path}index.html{anchor}"'
    return re.sub(r'href="((?:\./|(?:\.\./)+)?(?:[a-z0-9-]+/)*)(#[\w-]*)?"', fix, s)


if __name__ == "__main__":
    css, js = read("src/style.css"), read("src/script.js")
    posts = load_posts()
    if og.available():
        og.build_images(LANGS, posts, TAGS)
    else:
        print("aviso: sin Pillow no se regeneran las imágenes de img/og/ (pip install pillow)")
    build("", css, js, posts)
    if "--preview" in sys.argv:
        pages = build("preview", css, js, posts)
        for path in pages:
            if path.endswith(".html"):
                p = os.path.join("preview", path)
                s = preview_fix(read(p))
                if path == "index.html":
                    # La página principal se publica sin esqueleto: Claude lo añade.
                    body = s[s.index("<body>") + 6:s.index("</body>")]
                    style = s[s.index("<style>"):s.index("</style>") + 8]
                    s = (f'<title>Luis Arévalo</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
                         f'<link rel="stylesheet" href="{FONTS}">\n{style}\n{body}')
                write(p, s)
    print("ok:", len(posts), "artículos")
