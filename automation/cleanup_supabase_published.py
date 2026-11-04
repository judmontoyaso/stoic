"""
Elimina de Supabase Storage (bucket 'stoicom') los videos e imágenes que ya fueron publicados
en TikTok e Instagram, y actualiza los respectivos catálogos JSON:
- videos_cine/ + videos_cine/catalog.json
- videos/ + videos/catalog.json
- biblioteca_frases/ + biblioteca_frases/catalogo.json
"""

import os
import sys
import json
import argparse
import requests
from dotenv import load_dotenv

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(HERE, ".env"))

SUPABASE_URL = os.getenv("SUPABASE_URL", "https://rnmykblecgmbajprreau.supabase.co").rstrip("/")
SECRET_KEY = os.getenv("SUPABASE_SECRET_KEY", "")
BUCKET = os.getenv("SUPABASE_BUCKET", "stoicom")

HEADERS = {
    "Authorization": f"Bearer {SECRET_KEY}",
    "apikey": SECRET_KEY,
    "Content-Type": "application/json",
}


def list_dir(prefix: str) -> list:
    r = requests.post(
        f"{SUPABASE_URL}/storage/v1/object/list/{BUCKET}",
        headers=HEADERS,
        json={"prefix": prefix, "limit": 100},
        timeout=30,
    )
    return r.json() if r.status_code == 200 else []


def delete_paths(paths: list[str]) -> None:
    if not paths:
        return
    r = requests.delete(
        f"{SUPABASE_URL}/storage/v1/object/{BUCKET}",
        headers=HEADERS,
        json={"prefixes": paths},
        timeout=60,
    )
    print(f"🗑️  Borrados {len(paths)} archivos de Supabase ({r.status_code}):")
    for p in paths:
        print(f"   - {p}")


LOG_PATH = os.path.join(HERE, "published_log.json")


def _update_log(days: set[int] = None, quotes: tuple[str, ...] = None) -> None:
    data = {"days": [], "quotes": []}
    if os.path.exists(LOG_PATH):
        try:
            with open(LOG_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception:
            pass
    if days:
        data["days"] = sorted(set(data.get("days", [])) | set(days))
    if quotes:
        data["quotes"] = sorted(set(data.get("quotes", [])) | set(quotes))
    with open(LOG_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def remove_days_from_supabase(days: set[int]) -> None:
    _update_log(days=days)
    for prefix in ("videos_cine", "videos"):
        to_delete = []
        for d in sorted(days):
            sub = f"{prefix}/dia_{d:02d}"
            for item in list_dir(sub):
                if item.get("id"):
                    item_name = item.get("name")
                    to_delete.append(f"{sub}/{item_name}")
        delete_paths(to_delete)

        cat_url = f"{SUPABASE_URL}/storage/v1/object/public/{BUCKET}/{prefix}/catalog.json"
        r_cat = requests.get(cat_url, timeout=30)
        if r_cat.status_code == 200:
            before = r_cat.json()
            after = [c for c in before if c.get("day") not in days]
            if len(after) != len(before):
                requests.post(
                    f"{SUPABASE_URL}/storage/v1/object/{BUCKET}/{prefix}/catalog.json",
                    headers={**HEADERS, "x-upsert": "true", "Content-Type": "application/json; charset=utf-8"},
                    data=json.dumps(after, ensure_ascii=False, indent=2).encode("utf-8"),
                    timeout=30,
                )
                print(f"📚 {prefix}/catalog.json actualizado: {len(before)} → {len(after)} videos disponibles.")


def remove_quotes_from_supabase(prefixes: tuple[str, ...]) -> None:
    _update_log(quotes=prefixes)
    to_delete = []
    for fmt in ("post_4x5", "historia_9x16", "cuadrado_1x1"):
        sub = f"biblioteca_frases/{fmt}"
        for item in list_dir(sub):
            name = item.get("name", "")
            if item.get("id") and name.startswith(prefixes):
                to_delete.append(f"{sub}/{name}")
    delete_paths(to_delete)

    cat_url = f"{SUPABASE_URL}/storage/v1/object/public/{BUCKET}/biblioteca_frases/catalogo.json"
    r_cat = requests.get(cat_url, timeout=30)
    if r_cat.status_code == 200:
        before = r_cat.json()
        after = [c for c in before if not str(c.get("id", "")).startswith(prefixes)]
        if len(after) != len(before):
            requests.post(
                f"{SUPABASE_URL}/storage/v1/object/{BUCKET}/biblioteca_frases/catalogo.json",
                headers={**HEADERS, "x-upsert": "true", "Content-Type": "application/json; charset=utf-8"},
                data=json.dumps(after, ensure_ascii=False, indent=2).encode("utf-8"),
                timeout=30,
            )
            print(f"📚 biblioteca_frases/catalogo.json actualizado: {len(before)} → {len(after)} frases disponibles.")


def main():
    ap = argparse.ArgumentParser(description="Borra de Supabase Storage lo ya publicado")
    ap.add_argument("--days", default="1-12,31", help="Días ya publicados a eliminar de videos y videos_cine")
    ap.add_argument("--quotes", default="01_,02_,03_,04_", help="Prefijos de frases ya publicadas a eliminar")
    args = ap.parse_args()

    days = set()
    for part in args.days.split(","):
        if "-" in part:
            a, b = part.split("-")
            days.update(range(int(a), int(b) + 1))
        elif part.strip():
            days.add(int(part))

    quote_prefixes = tuple(q.strip() for q in args.quotes.split(",") if q.strip())

    print("🧹 Limpiando videos e imágenes ya publicados en Supabase Storage...\n")
    if days:
        remove_days_from_supabase(days)
    if quote_prefixes:
        remove_quotes_from_supabase(quote_prefixes)
    print("\n✅ Limpieza en Supabase completada.")


if __name__ == "__main__":
    main()
