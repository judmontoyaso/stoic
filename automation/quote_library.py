"""
Biblioteca de imágenes con frases de StoiCom.

Combina frases de los guiones curados (marca StoiCom) y citas estoicas clásicas
(traducciones propias de textos de dominio público) sobre las imágenes de escena,
en tres formatos: post 4:5, historia 9:16 y cuadrado 1:1.

Uso:
  py automation/quote_library.py            # genera en output/biblioteca_frases
  py automation/quote_library.py --subir    # además sube a Supabase + catálogo
"""

import os
import re
import sys
import json
import argparse
import unicodedata

from PIL import Image, ImageDraw, ImageFont, ImageEnhance

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "output", "biblioteca_frases")
FONT_DIR = os.path.join(HERE, "assets", "fonts")
CINZEL = os.path.join(FONT_DIR, "Cinzel-Variable.woff2")
INTER = os.path.join(FONT_DIR, "Inter-Variable.woff2")
SCENES = os.path.join(os.path.expanduser("~"), "Downloads", "Imagenes_Estoicas")
SCENES_11_20 = os.path.join(HERE, "output", "lote_11_20")

FORMATS = {
    "post_4x5": (1080, 1350),
    "historia_9x16": (1080, 1920),
    "cuadrado_1x1": (1080, 1080),
}
BONE = (240, 233, 220)
GOLD = (215, 168, 84)

# (texto, autor, fuente, imagen de fondo: (día, escena))
FRASES_MARCA = [
    ("Hablar plano te hace invisible.", 11, (11, 4)),
    ("Tú no escuchas a quien tienes enfrente: escuchas la etiqueta que le pusiste.", 16, (16, 2)),
    ("Cuando alguien te ataque molesto, jamás te justifiques.", 17, (17, 4)),
    ("Nadie te va a decir que interrumpes. Simplemente te cuentan menos cada vez.", 21, (21, 2)),
    ("Di tu frase más importante y cállate.", 22, (22, 1)),
    ("La muletilla necesita tu boca abierta.", 23, (23, 1)),
    ("Nadie recuerda el medio de tu presentación.", 27, (27, 1)),
    ("Lo que más te costó este mes te delata.", 29, (29, 1)),
    ("No ganes el punto. Baja la temperatura.", 32, (32, 2)),
    ("Quien se siente escuchado deja de atacar.", 32, (32, 4)),
    ("Espejo sin silencio es solo eco.", 33, (33, 1)),
    ("En una conversación difícil, el orden es la técnica.", 34, (34, 1)),
    ("Una técnica que no registras no la estás entrenando.", 35, (35, 1)),
    ("Nombra la emoción y se desarma.", 36, (36, 2)),
    ("Si nombrar lo negativo lo desarma, nombrar lo positivo lo multiplica.", 37, (37, 2)),
    ("Lo no dicho funciona como artillería en tu contra. Dicho por ti, se vuelve puente.", 38, (38, 4)),
    ("«Buen trabajo» no significa nada.", 39, (39, 1)),
    ("Tu primer párrafo desarma o dispara.", 40, (40, 1)),
]

FRASES_CLASICAS = [
    ("No nos perturban las cosas, sino las opiniones que tenemos sobre ellas.", "Epicteto", "Enquiridión, 5", (14, 3)),
    ("Guarda silencio la mayor parte del tiempo, o di solo lo necesario, y en pocas palabras.", "Epicteto", "Enquiridión, 33", (22, 2)),
    ("Primero dite a ti mismo quién quieres ser. Después haz lo que tengas que hacer.", "Epicteto", "Disertaciones, III, 23", (25, 4)),
    ("Tenemos dos oídos y una sola boca para escuchar más y hablar menos.", "Zenón de Citio", "Diógenes Laercio, VII, 23", (19, 2)),
    ("Es mejor tropezar con los pies que con la lengua.", "Zenón de Citio", "Diógenes Laercio, VII, 26", (26, 3)),
    ("Habla, para que te vea.", "Sócrates", "según Apuleyo, Florida", (31, 4)),
    ("No es que tengamos poco tiempo, es que perdemos mucho.", "Séneca", "Sobre la brevedad de la vida, I", (24, 1)),
    ("Sufrimos más en la imaginación que en la realidad.", "Séneca", "Cartas a Lucilio, 13", (12, 3)),
    ("Como es la vida de un hombre, así es su manera de hablar.", "Séneca", "Cartas a Lucilio, 114", (13, 4)),
    ("Mientras enseñamos, aprendemos.", "Séneca", "Cartas a Lucilio, 7", (35, 4)),
    ("Ningún viento es favorable para quien no sabe a qué puerto se dirige.", "Séneca", "Cartas a Lucilio, 71", (20, 3)),
    ("La mejor manera de vengarte es no parecerte a quien te hizo daño.", "Marco Aurelio", "Meditaciones, VI, 6", (12, 4)),
    ("Si no conviene, no lo hagas; si no es verdad, no lo digas.", "Marco Aurelio", "Meditaciones, XII, 17", (18, 4)),
    ("Lo que se interpone en el camino se convierte en el camino.", "Marco Aurelio", "Meditaciones, V, 20", (34, 1)),
    ("Deja ya de discutir cómo debe ser un hombre bueno, y sé uno.", "Marco Aurelio", "Meditaciones, X, 16", (39, 4)),
    ("Acostúmbrate a no distraerte cuando otro habla, y entra, en lo posible, en el alma de quien habla.", "Marco Aurelio", "Meditaciones, VI, 53", (16, 4)),
    ("El alma se tiñe del color de sus pensamientos.", "Marco Aurelio", "Meditaciones, V, 16", (36, 3)),
]


# Ampliación (octubre 2026). Va al final para no renumerar las 35 frases originales.
# El fondo puede ser (día, escena) o el nombre de un fotograma de assets/fotogramas (videos cine).
FRASES_EXTRA = [
    ("marca", "El espejo abre, la etiqueta valida y la pregunta dirige.", "StoiCom", "Día 41 de 90", "dia_41_clip_4.jpg"),
    ("marca", "La misma frase, en dos bocas distintas, suena a cuidado o suena a manipulación.", "StoiCom", "Día 42 de 90", "dia_42_clip_1.jpg"),
    ("marca", "Bajo presión no usas lo que entiendes. Usas lo que tienes automatizado.", "StoiCom", "Día 43 de 90", "dia_43_clip_1.jpg"),
    ("marca", "Quien piensa contigo, construye contigo.", "StoiCom", "Día 43 de 90", "dia_43_clip_4.jpg"),
    ("marca", "El porqué acusa aunque no quieras.", "StoiCom", "Día 44 de 90", "dia_43_clip_3.jpg"),
    ("marca", "La calma es contagiosa: regula al otro antes que cualquier argumento.", "StoiCom", "Día 44 de 90", "dia_43_clip_2.jpg"),
    ("marca", "Perseguir el sí pone al otro a la defensiva.", "StoiCom", "Día 45 de 90", "dia_41_clip_2.jpg"),
    ("marca", "Nadie quiere que su silencio sea un portazo.", "StoiCom", "Día 45 de 90", "dia_31_clip_4.jpg"),
    ("clasica", "Es imposible aprender lo que uno cree que ya sabe.", "Epicteto", "Disertaciones, II, 17", "dia_31_clip_2.jpg"),
    ("clasica", "Si te cuentan que alguien habla mal de ti, no te defiendas. Responde: no conocía mis otros defectos, si no habría mencionado más.", "Epicteto", "Enquiridión, 33", "dia_42_clip_2.jpg"),
    ("clasica", "Si algo externo te aflige, no es la cosa lo que te perturba, sino tu juicio sobre ella.", "Marco Aurelio", "Meditaciones, VIII, 47", (21, 4)),
    ("clasica", "Recibe sin orgullo, suelta sin apego.", "Marco Aurelio", "Meditaciones, VIII, 33", (24, 4)),
    ("clasica", "Mira hacia dentro. Dentro está la fuente del bien.", "Marco Aurelio", "Meditaciones, VII, 59", (33, 4)),
    ("clasica", "A veces, incluso vivir es un acto de valentía.", "Séneca", "Cartas a Lucilio, 78", (30, 4)),
    ("clasica", "Elige a alguien cuya vida, palabras y rostro te inspiren, y tenlo siempre presente.", "Séneca", "Cartas a Lucilio, 11", (35, 4)),
    ("clasica", "Mientras la aplazamos, la vida se nos escapa.", "Séneca", "Cartas a Lucilio, 1", (21, 3)),
]
FRAMES = os.path.join(HERE, "assets", "fotogramas")


def slug(text: str) -> str:
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:48].rstrip("-")


def scene_path(day: int, scene: int) -> str:
    for base in (os.path.join(SCENES, f"Dia_{day}"), os.path.join(SCENES_11_20, f"dia_{day:02d}")):
        p = os.path.join(base, f"scene_{scene}.jpg")
        if os.path.exists(p):
            return p
    raise FileNotFoundError(f"No hay imagen para día {day} escena {scene}")


def font(path: str, size: int, weight: int) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(path, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:  # noqa: BLE001
        pass
    return f


def cover(img: Image.Image, w: int, h: int, focus_y: float = 0.4) -> Image.Image:
    scale = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    left = (img.width - w) // 2
    top = int((img.height - h) * focus_y)
    return img.crop((left, top, left + w, top + h))


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        trial = f"{cur} {wd}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def fit_text(draw, text, max_w, max_h, start, minimum):
    size = start
    while size >= minimum:
        fnt = font(CINZEL, size, 600)
        lines = wrap(draw, text, fnt, max_w)
        lh = int(size * 1.32)
        if lh * len(lines) <= max_h:
            return fnt, lines, lh
        size -= 4
    fnt = font(CINZEL, minimum, 600)
    return fnt, wrap(draw, text, fnt, max_w), int(minimum * 1.32)


def render(text, credit, bg_path, w, h, out_path):
    base = cover(Image.open(bg_path).convert("RGB"), w, h)
    base = ImageEnhance.Brightness(base).enhance(0.62)

    # velo oscuro detrás del texto: más denso en el centro, sin cortes duros
    veil = Image.new("L", (1, h))
    for y in range(h):
        d = abs(y - h * 0.5) / (h * 0.5)
        veil.putpixel((0, y), int(170 * max(0.0, 1 - d ** 1.6)))
    veil = veil.resize((w, h))
    base = Image.composite(Image.new("RGB", (w, h), (0, 0, 0)), base, veil)

    draw = ImageDraw.Draw(base)
    margin = int(w * 0.11)
    max_w = w - 2 * margin
    max_h = int(h * (0.42 if h > w else 0.5))
    start = 84 if len(text) < 45 else 70 if len(text) < 80 else 60
    if h > w * 1.5:  # historia: hay mucho alto libre, el texto puede crecer
        start = int(start * 1.3)
    fnt, lines, lh = fit_text(draw, text, max_w, max_h, start, 40)

    credit_f = font(INTER, 30, 500)
    block_h = lh * len(lines) + 40 + 34 + 50
    y = (h - block_h) // 2

    # filete dorado superior
    draw.line([(w // 2 - 40, y), (w // 2 + 40, y)], fill=GOLD, width=3)
    y += 50
    for line in lines:
        lw = draw.textlength(line, font=fnt)
        draw.text(((w - lw) / 2, y), line, font=fnt, fill=BONE)
        y += lh
    y += 30
    credit = credit.upper()
    spaced = " ".join(credit)  # tracking amplio, como en los créditos de la marca
    cw = draw.textlength(spaced, font=credit_f)
    if cw > max_w:
        spaced, cw = credit, draw.textlength(credit, font=credit_f)
    draw.text(((w - cw) / 2, y), spaced, font=credit_f, fill=GOLD)

    mark_f = font(INTER, 26, 600)
    mark = "S T O I C O M . A P P"
    mw = draw.textlength(mark, font=mark_f)
    draw.text(((w - mw) / 2, h - int(h * 0.06) - 26), mark, font=mark_f, fill=(200, 192, 180))

    base.save(out_path, "JPEG", quality=92, optimize=True)


def build() -> list:
    items = []
    for text, day, (bd, bs) in FRASES_MARCA:
        items.append({"tipo": "marca", "texto": text, "autor": "StoiCom", "fuente": f"Día {day} de 90",
                      "credito": f"StoiCom · Día {day}", "fondo": scene_path(bd, bs)})
    for text, author, source, (bd, bs) in FRASES_CLASICAS:
        items.append({"tipo": "clasica", "texto": text, "autor": author, "fuente": source,
                      "credito": f"{author} · {source}", "fondo": scene_path(bd, bs)})
    for tipo, text, author, source, bg in FRASES_EXTRA:
        fondo = scene_path(*bg) if isinstance(bg, tuple) else os.path.join(FRAMES, bg)
        credito = f"StoiCom · {source.replace(' de 90', '')}" if tipo == "marca" else f"{author} · {source}"
        items.append({"tipo": tipo, "texto": text, "autor": author, "fuente": source,
                      "credito": credito, "fondo": fondo})

    for i, it in enumerate(items, 1):
        it["id"] = f"{i:02d}_{slug(it['texto'])}"
        it["archivos"] = {}
        for fmt, (w, h) in FORMATS.items():
            d = os.path.join(OUT_DIR, fmt)
            os.makedirs(d, exist_ok=True)
            p = os.path.join(d, f"{it['id']}.jpg")
            render(it["texto"], it["credito"], it["fondo"], w, h, p)
            it["archivos"][fmt] = p
        print(f"   ✓ {it['id']}")
    return items


def upload(items: list):
    import time
    from upload_to_supabase import upload_file as _upload, load_published, SUPABASE_URL, BUCKET

    prefixes = tuple(load_published().get("quotes", []))
    skipped = [it["id"] for it in items if prefixes and it["id"].startswith(prefixes)]
    items = [it for it in items if not (prefixes and it["id"].startswith(prefixes))]
    if skipped:
        print(f"   ⏭️  Ya publicadas, no se suben: {', '.join(skipped)}")

    def upload_file(*a):
        for i in range(4):
            try:
                return _upload(*a)
            except Exception as e:  # noqa: BLE001 — cortes de red intermitentes
                if i == 3:
                    raise
                print(f"   ↻ reintento {i + 1}: {str(e)[:80]}")
                time.sleep(5 * (i + 1))

    pub_prefixes = ()
    pub_log = os.path.join(HERE, "published_log.json")
    if os.path.exists(pub_log):
        try:
            with open(pub_log, "r", encoding="utf-8") as f:
                pub_prefixes = tuple(json.load(f).get("quotes", []))
        except Exception:
            pass

    catalog = []
    for it in items:
        if pub_prefixes and str(it["id"]).startswith(pub_prefixes):
            continue
        urls = {}
        for fmt, p in it["archivos"].items():
            urls[fmt] = upload_file(p, f"biblioteca_frases/{fmt}/{os.path.basename(p)}", "image/jpeg")
        catalog.append({k: it[k] for k in ("id", "tipo", "texto", "autor", "fuente")} | {"urls": urls})
        print(f"   ⬆️  {it['id']}")
    path = os.path.join(OUT_DIR, "catalogo.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)
    url = upload_file(path, "biblioteca_frases/catalogo.json", "application/json")
    print(f"\n📚 Catálogo: {url}")
    print(f"   (base pública: {SUPABASE_URL}/storage/v1/object/public/{BUCKET}/biblioteca_frases/)")


def main():
    ap = argparse.ArgumentParser(description="Biblioteca de imágenes con frases de StoiCom")
    ap.add_argument("--subir", action="store_true", help="Sube las imágenes y el catálogo a Supabase")
    ap.add_argument("--drive", default=None,
                    help=r"Copia la biblioteca a esta carpeta de Google Drive (ej. 'G:\Mi unidad\StoiCom\biblioteca_frases')")
    args = ap.parse_args()
    items = build()
    print(f"\n🖼️  {len(items)} frases × {len(FORMATS)} formatos = {len(items) * len(FORMATS)} imágenes en {OUT_DIR}")
    if args.subir:
        upload(items)
    if args.drive:
        import shutil
        local_cat = [{k: it[k] for k in ("id", "tipo", "texto", "autor", "fuente")}
                     | {"archivos": {f: f"{f}/{it['id']}.jpg" for f in FORMATS}} for it in items]
        with open(os.path.join(OUT_DIR, "catalogo_drive.json"), "w", encoding="utf-8") as f:
            json.dump(local_cat, f, ensure_ascii=False, indent=2)
        shutil.copytree(OUT_DIR, args.drive, dirs_exist_ok=True)
        print(f"📁 Copiado a Drive: {args.drive}")


if __name__ == "__main__":
    main()
