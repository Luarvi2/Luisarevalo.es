"""Versión para agentes de IA: convierte el HTML de cada página a Markdown.

Cada página de la web tiene al lado su versión en texto, en <página>/index.html.md
(la convención de llms.txt), y en la raíz hay un /llms.txt que la resume con enlaces.
El interruptor "Humano / Agente" de la cabecera muestra esa versión dentro de la web.
"""
import html
import re
from html.parser import HTMLParser
from urllib.parse import urljoin

BLOCKS = {"p", "h1", "h2", "h3", "h4", "li", "blockquote", "figcaption", "div", "figure", "section", "article", "ul", "ol", "main"}
VOID = {"img", "br", "meta", "link", "input", "hr", "source"}


class _MD(HTMLParser):
    def __init__(self, base):
        super().__init__(convert_charrefs=True)
        self.base = base
        self.out = []          # bloques terminados
        self.buf = ""          # texto del bloque actual
        self.prefix = ""       # "## ", "- ", "> "...
        self.lists = []        # pila de listas: ["ul"|"ol", contador]
        self.skip = 0          # profundidad dentro de un elemento que no se exporta
        self.stack = []        # (tag, skip?, extra) para cerrar bien
        self.links = []        # href pendiente de cada <a> abierto
        self.card = None       # artículo de la lista del blog: se escribe en una sola línea
        self.quote = False

    # Bloques -----------------------------------------------------------
    def flush(self):
        text = re.sub(r"[ \t\r\n]+", " ", self.buf).strip()
        if text:
            line = self.prefix + text
            if self.quote and not line.startswith(">"):
                line = "> " + line
            self.out.append(line)
        self.buf, self.prefix = "", ""

    # Parser ------------------------------------------------------------
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get("class") or "").split()
        hide = (self.skip or "hidden" in a or a.get("aria-hidden") == "true" or tag in ("svg", "script", "style", "button", "nav")
                or {"topic-filter", "topic-empty", "photo", "langs", "mode", "step-n", "agent-view", "new-badge"} & set(cls)
                or (tag == "a" and "back" in cls))
        if self.skip:
            if tag not in VOID:
                self.stack.append((tag, False))
            return
        if tag not in VOID:
            self.stack.append((tag, bool(hide)))
        if hide:
            if tag not in VOID:
                self.skip = 1
            return
        if self.card is not None:
            self.card["depth"] += 1
            if cls or tag in ("h3", "p"):
                self.card["cur"] = cls[0] if cls else tag
            return
        if "post-link" in cls or "latest" in cls:
            self.flush()
            self.card = {"url": urljoin(self.base, a["href"]) if a.get("href") else None, "depth": 1, "cur": None, "parts": {},
                         "item": "post-link" in cls}
            self.stack[-1] = (tag, False, "card")
            return
        if tag in BLOCKS:
            self.flush()
        if tag == "ol" and "timeline" in cls:
            self.stack[-1] = (tag, False, "plain")
            self.lists.append(["plain", 0])
            return
        if tag == "li" and self.lists and self.lists[-1][0] == "plain":
            return
        if tag in ("h1", "h2", "h3", "h4"):
            self.prefix = "#" * int(tag[1]) + " "
        elif tag in ("ul", "ol"):
            self.lists.append([tag, 0])
        elif tag == "li" and self.lists:
            lst = self.lists[-1]
            lst[1] += 1
            indent = "   " * (len(self.lists) - 1)
            self.prefix = indent + (f"{lst[1]}. " if lst[0] == "ol" else "- ")
        elif tag == "blockquote":
            self.quote = True
        elif tag == "figcaption":
            self.buf += "_"
        elif tag in ("strong", "b"):
            self.buf += "**"
        elif tag in ("em", "i"):
            self.buf += "*"
        elif tag == "a":
            self.links.append(urljoin(self.base, a.get("href", "")))
            self.buf += "["
        elif tag == "img":
            self.flush()
            self.out.append(f'![{a.get("alt", "")}]({urljoin(self.base, a.get("src", ""))})')
        elif tag == "br":
            self.buf += " "
        elif "label" in cls:
            self.flush()
            self.stack[-1] = (tag, False, "block")

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        # Cierra hasta encontrar la etiqueta (HTML mal anidado no rompe la salida).
        while self.stack:
            t, hid, *extra = self.stack.pop()
            if hid:
                self.skip = 0
            elif not self.skip:
                self._close(t, extra)
            if t == tag:
                break

    def _close(self, tag, extra):
        if extra == ["card"]:
            self._card()
            return
        if self.card is not None:
            self.card["depth"] -= 1
            return
        if extra == ["plain"]:
            self.flush()
            self.lists.pop()
            return
        if tag in ("strong", "b"):
            self.buf += "**"
        elif tag in ("em", "i"):
            self.buf += "*"
        elif tag == "a" and self.links:
            self.buf += f"]({self.links.pop()})"
        elif tag == "figcaption":
            self.buf += "_"
        if tag in BLOCKS or extra == ["block"]:
            self.flush()
        if tag in ("ul", "ol") and self.lists:
            self.lists.pop()
        elif tag == "blockquote":
            self.quote = False

    def handle_data(self, data):
        if self.skip:
            return
        if self.card is not None:
            key = self.card["cur"] or "text"
            self.card["parts"][key] = self.card["parts"].get(key, "") + data
            return
        self.buf += data

    def _card(self):
        c, self.card = self.card, None
        P = {k: re.sub(r"\s+", " ", v).strip() for k, v in c["parts"].items()}
        title = P.get("h3") or P.get("latest-title", "").rstrip("→ ").strip()
        title = f"[{title}]({c['url']})" if c["url"] else title
        if not c["item"]:
            label = (P.get("latest-label", "") + " " + P.get("latest-date", "")).strip()
            self.out.append(f"**{label}:** {title}")
            return
        line = f"**{title}**" + (f" ({P['date']})" if P.get("date") else "")
        if P.get("p"):
            line += f": {P['p']}"
        if P.get("topics"):
            line += f" _{P['topics']}_"
        if P.get("soon"):
            line += f" _({P['soon']})_"
        self.buf, self.prefix = line, self.prefix or "- "
        self.flush()

    def result(self):
        self.flush()
        md, prev = [], None
        for line in self.out:
            is_item = bool(re.match(r"\s*(- |\d+\. )", line))
            # Los elementos de una lista van seguidos; el resto, separados por una línea en blanco.
            if md and not (is_item and prev):
                md.append("")
            md.append(line)
            prev = is_item
        return "\n".join(md).strip() + "\n"


def to_markdown(fragment, base):
    p = _MD(base)
    p.feed(fragment)
    p.close()
    md = p.result()
    md = md.replace("** **", " ").replace("****", "")
    md = re.sub(r"\[\s+", "[", re.sub(r"\s+\]\(", "](", md))
    return re.sub(r"\[\s*\]\([^)]*\)", "", md)


def main_of(page):
    return page[page.index("<main"):page.index("</main>") + 7]


def front(title, url, lang, desc, date=None):
    lines = [f"# {title}", "", f"> {desc}", "", f"- URL: {url}", f"- Idioma / Language: {lang}", "- Autor / Author: Luis Arévalo"]
    if date:
        lines.append(f"- Fecha / Date: {date}")
    return "\n".join(lines) + "\n\n"


def strip_title(md, title):
    # El cuerpo del artículo repite el título como h1: ya va en la cabecera del .md.
    return re.sub(r"^# " + re.escape(html.unescape(title)) + r"\n+", "", md, count=1, flags=re.M)
