"""Imágenes para redes sociales (Open Graph, 1200x630) en img/og/.

Una para la portada de cada idioma y una por artículo e idioma, con el título.
build.py las genera si está instalado Pillow (pip install pillow); si no, usa las
que ya existan.
"""
import os

W, H = 1200, 630
NAVY, ORANGE, LIGHT, MUTED = (15, 31, 51), (221, 90, 18), (242, 245, 249), (151, 166, 184)
FONT_R = "src/og/InstrumentSans-Regular.ttf"
FONT_B = "src/og/InstrumentSans-SemiBold.ttf"
PHOTO = "foto-luis.jpg"


def available():
    try:
        import PIL  # noqa: F401
        return os.path.exists(FONT_B)
    except ImportError:
        return False


def _font(path, size):
    from PIL import ImageFont
    return ImageFont.truetype(path, size)


def _wrap(draw, text, font, width):
    lines, line = [], ""
    for word in text.split():
        test = (line + " " + word).strip()
        if draw.textlength(test, font=font) <= width or not line:
            line = test
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def _fit(draw, text, width, max_lines, sizes):
    for size in sizes:
        font = _font(FONT_B, size)
        lines = _wrap(draw, text, font, width)
        if len(lines) <= max_lines:
            return font, lines, size
    return font, lines[:max_lines], size


def _photo(size, round_=True):
    from PIL import Image, ImageDraw
    im = Image.open(PHOTO).convert("RGB")
    w, h = im.size
    side = min(w, h)
    top = int((h - side) * 0.2)
    im = im.crop(((w - side) // 2, top, (w - side) // 2 + side, top + side)).resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size * 4, size * 4), fill=255)
    return im, mask.resize((size, size), Image.LANCZOS)


def card(out, title, kicker, footer, big_photo=False):
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, 14, H), fill=ORANGE)
    pad = 84
    if big_photo:
        size = 300
        ph, mask = _photo(size)
        img.paste(ph, (W - pad - size, (H - size) // 2), mask)
        text_w = W - pad * 2 - size - 60
    else:
        size = 96
        ph, mask = _photo(size)
        img.paste(ph, (pad, H - pad - size + 18), mask)
        text_w = W - pad * 2
    d.text((pad, pad), kicker, font=_font(FONT_B, 30), fill=ORANGE)
    font, lines, fs = _fit(d, title, text_w, 4, (68, 60, 54, 48, 44))
    y = pad + 64
    for ln in lines:
        d.text((pad, y), ln, font=font, fill=LIGHT)
        y += int(fs * 1.18)
    if big_photo:
        d.text((pad, H - pad), footer[1], font=_font(FONT_R, 28), fill=MUTED, anchor="ls")
    else:
        x, base = pad + size + 24, H - pad + 18 - size // 2
        d.text((x, base - 4), footer[0], font=_font(FONT_B, 30), fill=LIGHT, anchor="ls")
        d.text((x, base + 34), footer[1], font=_font(FONT_R, 26), fill=MUTED, anchor="ls")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out, optimize=True)


def build_images(langs, posts, tags):
    """Devuelve {clave: ruta} con las imágenes generadas. Clave: (slug|None, idioma)."""
    for code, L in langs.items():
        card(f"img/og/home-{code}.png", L["desc"], "Luis Arévalo", ("", "luisarevalo.es"), big_photo=True)
        for p in posts:
            names = " · ".join(tags[k][code] for k in p.get("tags", [])[:2]) or "Blog"
            card(f'img/og/{p["slug"]}-{code}.png', p[code]["title"], names, ("Luis Arévalo", "luisarevalo.es"))
