"""
Carruseles 4:5 (1080x1350) para Instagram y LinkedIn, a partir de los guiones e imágenes de cada video.

Cada carrusel: portada (gancho) + una lámina por escena del guion + cierre con llamada a la acción.
Fuentes: días 1-44 (plan.json + scene_N.jpg, o fotogramas de los clips en los días cine) y la serie de autores.

Uso:
  py automation/carousel.py                       # todos
  py automation/carousel.py --solo dia_33,autor_seneca
  py automation/carousel.py --drive "G:\\Mi unidad\\StoiCom\\carruseles"
"""

import os
import re
import sys
import json
import shutil
import argparse
import subprocess

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageEnhance

from quote_library import font, cover, wrap, fit_text, CINZEL, INTER, BONE, GOLD
from lessons import load_lessons

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(HERE, "output")
OUT_DIR = os.path.join(OUTPUT, "carruseles")
W, H = 1080, 1350
MUTED = (200, 192, 180)
AUTHOR_NAMES = {
    "seneca": "Séneca", "marco_aurelio": "Marco Aurelio", "epicteto": "Epicteto", "chris_voss": "Chris Voss",
    "carmine_gallo": "Carmine Gallo", "julian_treasure": "Julian Treasure", "brene_brown": "Brené Brown",
    "charles_duhigg": "Charles Duhigg",
}


def day_dir(d: int) -> str:
    if d <= 10:
        return os.path.join(OUTPUT, "lote_10_videos", f"dia_{d:02d}")
    if d <= 20:
        return os.path.join(OUTPUT, "lote_11_20", f"dia_{d:02d}")
    if d <= 30:
        return os.path.join(OUTPUT, "lote_21_30", f"dia_{d:02d}")
    if d <= 40:
        return os.path.join(OUTPUT, "lote_31_40", f"dia_{d:02d}")
    return os.path.join(OUTPUT, "cine", f"dia_{d:02d}")


def scene_images(src: str, n: int) -> list:
    """scene_N.jpg si existen; si no, un fotograma de clip_N.mp4 (días cine). Falta alguno -> reutiliza el anterior."""
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    out = []
    for i in range(1, n + 1):
        img = os.path.join(src, f"scene_{i}.jpg")
        clip = os.path.join(src, f"clip_{i}.mp4")
        frame = os.path.join(src, f"fotograma_{i}.jpg")
        if os.path.exists(img):
            out.append(img)
        elif os.path.exists(clip):
            if not os.path.exists(frame):
                subprocess.run([ffmpeg, "-v", "error", "-y", "-ss", "4", "-i", clip, "-frames:v", "1", "-q:v", "2", frame],
                               check=True)
            out.append(frame)
        elif out:
            out.append(out[-1])
    return out


def background(path: str, strength: float = 0.5) -> Image.Image:
    base = cover(Image.open(path).convert("RGB"), W, H)
    base = ImageEnhance.Brightness(base).enhance(strength)
    veil = Image.new("L", (1, H))
    for y in range(H):  # oscurece más abajo, donde va el texto
        veil.putpixel((0, y), int(200 * min(1.0, max(0.0, (y / H - 0.25) / 0.6))))
    return Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), base, veil.resize((W, H)))


def spaced(text: str) -> str:
    return " ".join(text.upper())


def draw_center(draw, text, fnt, y, fill, max_w):
    for line in wrap(draw, text, fnt, max_w):
        lw = draw.textlength(line, font=fnt)
        draw.text(((W - lw) / 2, y), line, font=fnt, fill=fill)
        y += int(fnt.size * 1.3)
    return y


def chrome(draw, label: str, page: int, total: int):
    """Etiqueta superior y paginación inferior comunes a todas las láminas."""
    f = font(INTER, 24, 600)
    draw.text((70, 64), spaced(label), font=f, fill=GOLD)
    pag = f"{page}/{total}"
    draw.text((W - 70 - draw.textlength(pag, font=f), 64), pag, font=f, fill=MUTED)
    mark = spaced("stoicom.app")
    draw.text(((W - draw.textlength(mark, font=f)) / 2, H - 90), mark, font=f, fill=MUTED)


def slide_cover(bg, hook, subtitle, label, total, out):
    img = background(bg, 0.6)
    d = ImageDraw.Draw(img)
    chrome(d, label, 1, total)
    max_w = W - 160
    fnt, lines, lh = fit_text(d, hook.upper(), max_w, int(H * 0.32), 96, 52)
    y = int(H * 0.52) - (lh * len(lines)) // 2
    d.line([(W // 2 - 40, y - 40), (W // 2 + 40, y - 40)], fill=GOLD, width=3)
    for line in lines:
        lw = d.textlength(line, font=fnt)
        d.text(((W - lw) / 2, y), line, font=fnt, fill=BONE)
        y += lh
    y += 30
    y = draw_center(d, subtitle, font(INTER, 34, 500), y, GOLD, max_w)
    swipe = spaced("desliza") + "  →"
    fs = font(INTER, 28, 600)
    d.text(((W - d.textlength(swipe, font=fs)) / 2, H - 170), swipe, font=fs, fill=BONE)
    img.save(out, "JPEG", quality=92, optimize=True)


def slide_point(bg, text, num, label, page, total, out):
    img = background(bg, 0.55)
    d = ImageDraw.Draw(img)
    chrome(d, label, page, total)
    max_w = W - 160
    fnum = font(CINZEL, 120, 700)
    n = f"{num:02d}"
    d.text(((W - d.textlength(n, font=fnum)) / 2, int(H * 0.40)), n, font=fnum, fill=GOLD)
    fnt, lines, lh = fit_text(d, text, max_w, int(H * 0.30), 62, 40)
    y = int(H * 0.40) + 170
    for line in lines:
        lw = d.textlength(line, font=fnt)
        d.text(((W - lw) / 2, y), line, font=fnt, fill=BONE)
        y += lh
    img.save(out, "JPEG", quality=92, optimize=True)


def slide_close(bg, label, total, out):
    img = background(bg, 0.45)
    d = ImageDraw.Draw(img)
    chrome(d, label, total, total)
    max_w = W - 160
    fnt = font(CINZEL, 74, 700)
    y = draw_center(d, "Guárdalo y practícalo hoy.", fnt, int(H * 0.38), BONE, max_w)
    y += 40
    y = draw_center(d, "Entrena tu comunicación en 90 días con filosofía estoica.", font(INTER, 36, 500), y, MUTED, max_w)
    y += 50
    draw_center(d, spaced("stoicom.app"), font(INTER, 40, 700), y, GOLD, max_w)
    img.save(out, "JPEG", quality=92, optimize=True)


def build_one(key, plan, imgs, label, subtitle, caption):
    dst = os.path.join(OUT_DIR, key)
    os.makedirs(dst, exist_ok=True)
    scenes = plan["scenes"][:4]
    total = len(scenes) + 2
    slide_cover(imgs[0], plan["hook_text"], subtitle, label, total, os.path.join(dst, "01_portada.jpg"))
    for i, s in enumerate(scenes, 1):
        # "Día treinta y tres de noventa." está escrito para la voz; en la lámina sobra (la etiqueta ya dice el día)
        text = re.sub(r"\s*D[ií]a [a-zñáéíóú ]+ de noventa\.?\s*$", "", s["narration"].strip(), flags=re.I) or s["narration"]
        slide_point(imgs[i - 1], text, i, label, i + 1, total, os.path.join(dst, f"{i + 1:02d}_idea.jpg"))
    slide_close(imgs[-1], label, total, os.path.join(dst, f"{total:02d}_cierre.jpg"))
    with open(os.path.join(dst, "caption.txt"), "w", encoding="utf-8") as f:
        f.write(caption.strip() + "\n")
    return dst


def sources():
    lessons = load_lessons()
    for d in range(1, 46):
        src = day_dir(d)
        plan_p = os.path.join(src, "plan.json")
        if not os.path.exists(plan_p):
            continue
        plan = json.load(open(plan_p, encoding="utf-8"))
        imgs = scene_images(src, len(plan["scenes"][:4]))
        if len(imgs) < 4:
            print(f"   ⚠️ Día {d}: sin imágenes suficientes, se omite.")
            continue
        caption = plan.get("social_caption") or open(os.path.join(src, "caption.txt"), encoding="utf-8").read()
        yield f"dia_{d:02d}", plan, imgs, f"StoiCom · Día {d}", lessons[d]["title"], caption
    for slug, name in AUTHOR_NAMES.items():
        src = os.path.join(OUTPUT, "autores", slug)
        plan_p = os.path.join(src, "plan.json")
        if os.path.exists(plan_p):
            plan = json.load(open(plan_p, encoding="utf-8"))
            yield f"autor_{slug}", plan, scene_images(src, 4), "Autores que inspiran StoiCom", name, plan["social_caption"]


def upload(entries: list):
    """Sube los carruseles a Supabase (carruseles/<clave>/...) y fusiona el catálogo remoto."""
    import time
    import requests
    from upload_to_supabase import upload_file, load_published, SUPABASE_URL, BUCKET

    published = set(load_published().get("carruseles", []))
    skipped = [e["key"] for e in entries if e["key"] in published]
    entries = [e for e in entries if e["key"] not in published]
    if skipped:
        print(f"   ⏭️  Ya publicados, no se suben: {', '.join(skipped)}")

    def up(local, remote, ctype):
        for i in range(4):
            try:
                return upload_file(local, remote, ctype)
            except Exception as e:  # noqa: BLE001 — cortes de red intermitentes
                if i == 3:
                    raise
                print(f"   ↻ reintento {i + 1}: {str(e)[:80]}")
                time.sleep(5 * (i + 1))

    r = requests.get(f"{SUPABASE_URL}/storage/v1/object/public/{BUCKET}/carruseles/catalog.json", timeout=60)
    keys = {e["key"] for e in entries}
    catalog = [c for c in r.json() if c.get("key") not in keys | published] if r.status_code == 200 else []
    for e in entries:
        slides = sorted(f for f in os.listdir(e["dir"]) if f.endswith(".jpg"))
        urls = [up(os.path.join(e["dir"], f), f"carruseles/{e['key']}/{f}", "image/jpeg") for f in slides]
        up(os.path.join(e["dir"], "caption.txt"), f"carruseles/{e['key']}/caption.txt", "text/plain; charset=utf-8")
        catalog.append({"key": e["key"], "label": e["label"], "titulo": e["subtitle"], "hook": e["hook"],
                        "caption": e["caption"].strip(), "slides": urls})
        print(f"   ⬆️  {e['key']} ({len(urls)} láminas)")
    catalog.sort(key=lambda c: c["key"])
    path = os.path.join(OUT_DIR, "catalog.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)
    print(f"\n📚 Catálogo ({len(catalog)} carruseles): {up(path, 'carruseles/catalog.json', 'application/json')}")


def main():
    ap = argparse.ArgumentParser(description="Carruseles 4:5 de StoiCom")
    ap.add_argument("--solo", default=None, help="Claves separadas por coma (dia_33,autor_seneca)")
    ap.add_argument("--drive", default=None, help="Carpeta de Google Drive donde copiar los carruseles")
    ap.add_argument("--subir", action="store_true", help="Sube los carruseles y su catálogo a Supabase")
    args = ap.parse_args()
    only = set(args.solo.split(",")) if args.solo else None
    entries = []
    for key, plan, imgs, label, subtitle, caption in sources():
        if only and key not in only:
            continue
        dst = build_one(key, plan, imgs, label, subtitle, caption)
        if args.drive:
            shutil.copytree(dst, os.path.join(args.drive, key), dirs_exist_ok=True)
        entries.append({"key": key, "dir": dst, "label": label, "subtitle": subtitle,
                        "hook": plan["hook_text"], "caption": caption})
        print(f"   ✓ {key}")
    print(f"\n🗂️  {len(entries)} carruseles en {OUT_DIR}" + (f" (copiados a {args.drive})" if args.drive else ""))
    if args.subir:
        upload(entries)


if __name__ == "__main__":
    main()
