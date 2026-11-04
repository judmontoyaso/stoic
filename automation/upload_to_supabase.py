"""
Sube todos los videos de StoiCom (lotes 1 y 2) al bucket de Supabase Storage.
Genera URLs publicas permanentes y un catalogo JSON indexado para n8n.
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

HEADERS_BASE = {
    "Authorization": f"Bearer {SECRET_KEY}",
    "apikey": SECRET_KEY,
    "x-upsert": "true",
}

def upload_file(local_path: str, storage_path: str, content_type: str) -> str:
    """Sube un archivo a Supabase Storage y retorna su URL publica."""
    headers = {**HEADERS_BASE, "Content-Type": content_type}
    with open(local_path, "rb") as f:
        data = f.read()
    
    url = f"{SUPABASE_URL}/storage/v1/object/{BUCKET}/{storage_path}"
    r = requests.post(url, headers=headers, data=data)
    if r.status_code not in (200, 201):
        raise RuntimeError(f"Error {r.status_code} al subir {storage_path}: {r.text[:300]}")
    
    public_url = f"{SUPABASE_URL}/storage/v1/object/public/{BUCKET}/{storage_path}"
    return public_url

def load_published() -> dict:
    """Lo ya publicado (published_log.json): no se vuelve a subir porque se borra de Supabase tras publicarse."""
    path = os.path.join(HERE, "published_log.json")
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:  # noqa: BLE001 — sin registro, no se filtra nada
        return {}


def parse_days(spec: str) -> set:
    days = set()
    for part in spec.split(","):
        if "-" in part:
            a, b = part.split("-")
            days.update(range(int(a), int(b) + 1))
        elif part.strip():
            days.add(int(part))
    return days


def main():
    ap = argparse.ArgumentParser(description="Sube videos de StoiCom a Supabase Storage")
    ap.add_argument("--days", default=None,
                    help="Solo estos días (ej. 21-30). El resto del catálogo remoto se conserva.")
    ap.add_argument("--cine", action="store_true",
                    help="Videos elaborados (clips de Gemini/Flow): sube output/cine a videos_cine/ con su propio catálogo.")
    args = ap.parse_args()
    prefix = "videos_cine" if args.cine else "videos"
    only_days = parse_days(args.days) if args.days else None

    print(f"🚀 Iniciando sincronizacion hacia Supabase Storage: {SUPABASE_URL}")
    print(f"📦 Bucket destino: '{BUCKET}'\n")

    catalog = []
    if only_days:
        # Partir del catálogo remoto para no perder los días que no se suben ahora.
        r = requests.get(f"{SUPABASE_URL}/storage/v1/object/public/{BUCKET}/{prefix}/catalog.json", timeout=60)
        if r.status_code == 200:
            catalog = [c for c in r.json() if c.get("day") not in only_days]
            print(f"📚 Catálogo remoto: se conservan {len(catalog)} días fuera de {args.days}.\n")

    # 1. Escanear lotes disponibles (prioridad al lote 2 y luego lote 1)
    targets = [
        # (day, dir_path)
    ]

    # Videos cine: carpeta única output/cine/dia_XX
    cine_dir = os.path.join(HERE, "output", "cine")
    if args.cine:
        for name in sorted(os.listdir(cine_dir)) if os.path.exists(cine_dir) else []:
            if name.startswith("dia_"):
                targets.append((int(name[4:]), os.path.join(cine_dir, name), "cine"))

    # Lotes 3 y 4: Días 21 al 40
    for lote, first in () if args.cine else (("lote_21_30", 21), ("lote_31_40", 31)):
        lote_dir = os.path.join(HERE, "output", lote)
        if os.path.exists(lote_dir):
            for d in range(first, first + 10):
                day_dir = os.path.join(lote_dir, f"dia_{d:02d}")
                if os.path.exists(day_dir):
                    targets.append((d, day_dir, "v3_dynamic"))

    # Lote 2: Días 11 al 20 (motor dinámico v3)
    lote2_dir = os.path.join(HERE, "output", "lote_11_20")
    if os.path.exists(lote2_dir) and not args.cine:
        for d in range(11, 21):
            day_dir = os.path.join(lote2_dir, f"dia_{d:02d}")
            if os.path.exists(day_dir):
                targets.append((d, day_dir, "v2_dynamic"))

    # Lote 1: Días 1 al 10 (base)
    lote1_dir = os.path.join(HERE, "output", "lote_10_videos")
    if os.path.exists(lote1_dir) and not args.cine:
        for d in range(1, 11):
            day_dir = os.path.join(lote1_dir, f"dia_{d:02d}")
            if os.path.exists(day_dir):
                targets.append((d, day_dir, "v1_baseline"))

    if only_days:
        targets = [t for t in targets if t[0] in only_days]
    else:
        pub_log = os.path.join(HERE, "published_log.json")
        if os.path.exists(pub_log):
            try:
                with open(pub_log, "r", encoding="utf-8") as f:
                    pub_days = set(json.load(f).get("days", []))
                targets = [t for t in targets if t[0] not in pub_days]
            except Exception:
                pass
    targets.sort(key=lambda x: x[0])
    print(f"📁 Encontrados {len(targets)} días con videos generados para sincronizar.\n")

    for day, day_dir, version in targets:
        mp4_name = f"stoicom_dia_{day:02d}.mp4"
        mp4_path = os.path.join(day_dir, mp4_name)
        caption_path = os.path.join(day_dir, "caption.txt")
        reddit_path = os.path.join(day_dir, "reddit.md")
        plan_path = os.path.join(day_dir, "plan.json")

        if not os.path.exists(mp4_path):
            print(f"   ⚠️ Día {day}: No se encontró {mp4_name}, omitiendo.")
            continue

        size_mb = os.path.getsize(mp4_path) / (1024 * 1024)
        print(f"⬆️  Día {day:02d} ({size_mb:.1f} MB) [{version}]...")

        # Subir video MP4
        video_storage_path = f"{prefix}/dia_{day:02d}/{mp4_name}"
        video_url = upload_file(mp4_path, video_storage_path, "video/mp4")

        # Leer y subir textos
        caption_text = ""
        if os.path.exists(caption_path):
            with open(caption_path, "r", encoding="utf-8") as f:
                caption_text = f.read().strip()
            upload_file(caption_path, f"{prefix}/dia_{day:02d}/caption.txt", "text/plain; charset=utf-8")

        reddit_text = ""
        reddit_title = ""
        if os.path.exists(reddit_path):
            with open(reddit_path, "r", encoding="utf-8") as f:
                reddit_text = f.read().strip()
                lines = [l.strip() for l in reddit_text.splitlines() if l.strip()]
                if lines and lines[0].startswith("# "):
                    reddit_title = lines[0][2:].strip()
                    reddit_text = "\n\n".join(lines[1:]).strip()
            upload_file(reddit_path, f"{prefix}/dia_{day:02d}/reddit.md", "text/markdown; charset=utf-8")

        hook_text = ""
        if os.path.exists(plan_path):
            try:
                with open(plan_path, "r", encoding="utf-8") as f:
                    p = json.load(f)
                    hook_text = p.get("hook_text", "")
            except Exception:
                pass
            upload_file(plan_path, f"{prefix}/dia_{day:02d}/plan.json", "application/json")

        record = {
            "day": day,
            "version": version,
            "hook": hook_text,
            "video_url": video_url,
            "video_filename": mp4_name,
            "caption": caption_text,
            "reddit_title": reddit_title,
            "reddit_body": reddit_text,
            "storage_path": video_storage_path,
        }
        catalog.append(record)
        print(f"   ✅ Día {day:02d} OK → {video_url}")

    # Subir catálogo general indexado
    catalog.sort(key=lambda c: c["day"])
    catalog_json = json.dumps(catalog, ensure_ascii=False, indent=2)
    local_cat = os.path.join(HERE, "output", f"{prefix}_catalog.json")
    with open(local_cat, "w", encoding="utf-8") as f:
        f.write(catalog_json)

    headers = {**HEADERS_BASE, "Content-Type": "application/json; charset=utf-8"}
    r = requests.post(
        f"{SUPABASE_URL}/storage/v1/object/{BUCKET}/{prefix}/catalog.json",
        headers=headers,
        data=catalog_json.encode("utf-8")
    )
    catalog_public_url = f"{SUPABASE_URL}/storage/v1/object/public/{BUCKET}/{prefix}/catalog.json"
    print(f"\n=======================================================")
    print(f"🎉 Sincronización completada exitosamente!")
    print(f"📚 Total de videos en Supabase: {len(catalog)}")
    print(f"🌐 Catálogo público JSON para n8n: {catalog_public_url}")
    print(f"=======================================================")

if __name__ == "__main__":
    main()
