"""
Serie "Autores que inspiran StoiCom": arma un video por autor con el motor de los videos diarios
(imágenes scene_N.jpg o clips clip_N.mp4 + voz + subtítulos dinámicos).

Uso:
  py automation/autores.py --autores todos
  py automation/autores.py --autores seneca,chris_voss --voz elevenlabs
  py automation/autores.py --autores todos --drive "G:\\Mi unidad\\StoiCom\\autores"

Las imágenes van en output/autores/<autor>/scene_1.jpg … scene_4.jpg (los prompts están en PROMPTS_AUTORES.txt).
"""

import os
import sys
import json
import shutil
import asyncio
import argparse

import batch
from autores_plans import AUTHOR_PLANS
from dynamic_composer import assemble_dynamic_video

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output", "autores")


def write_prompts():
    lines = ["# Prompts de imagen — serie Autores que inspiran StoiCom", ""]
    for slug, plan in AUTHOR_PLANS.items():
        lines.append(f"## {slug}")
        for i, s in enumerate(plan.scenes, 1):
            lines += [f"scene_{i}.jpg", batch.IMAGE_STYLE.format(subject=s.image_subject.rstrip(".")), ""]
    with open(os.path.join(HERE, "PROMPTS_AUTORES.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def make(slug: str, voz: str, drive: str | None) -> dict:
    plan = AUTHOR_PLANS[slug]
    vdir = os.path.join(OUT, slug)
    os.makedirs(vdir, exist_ok=True)
    print(f"\n🎬 Autor: {slug}")
    with open(os.path.join(vdir, "plan.json"), "w", encoding="utf-8") as f:
        json.dump(plan.model_dump(), f, ensure_ascii=False, indent=2)

    imgs, _ = batch.resolve_images([s.image_subject for s in plan.scenes], vdir)

    narration = " ".join(s.narration.strip() for s in plan.scenes) + " " + batch.CTA_NARRATION
    voice = os.path.join(vdir, "voice.mp3")
    if voz == "elevenlabs":
        words, engine = batch.narrate(narration, voice)
    else:
        words, engine = asyncio.run(batch._edge(narration, voice)), "edge-tts"
    audio_dur = batch.probe_duration(voice)
    durs = batch.scene_boundaries(plan, words, audio_dur)

    final = f"stoicom_autor_{slug}.mp4"
    assemble_dynamic_video(vdir, imgs, durs, words, plan.hook_text, final)
    with open(os.path.join(vdir, "caption.txt"), "w", encoding="utf-8") as f:
        f.write(plan.social_caption + "\n")
    with open(os.path.join(vdir, "reddit.md"), "w", encoding="utf-8") as f:
        f.write(f"# {plan.reddit_title}\n\n{plan.reddit_body}\n")

    if drive:
        dst = os.path.join(drive, slug)
        os.makedirs(dst, exist_ok=True)
        for name in (final, "caption.txt", "reddit.md", "plan.json"):
            shutil.copy2(os.path.join(vdir, name), os.path.join(dst, name))
    print(f"   ✅ {final} | {sum(durs):.1f}s | voz {engine}")
    return {"autor": slug, "file": os.path.join(vdir, final), "duration_s": round(sum(durs), 1), "voz": engine}


def upload(slugs: list):
    """Sube cada video de autor a Supabase (autores/<autor>/...) y fusiona el catálogo autores/catalog.json."""
    import time
    import requests
    from upload_to_supabase import upload_file, load_published, SUPABASE_URL, BUCKET

    published = set(load_published().get("autores", []))
    if published & set(slugs):
        print(f"   ⏭️  Ya publicados, no se suben: {', '.join(sorted(published & set(slugs)))}")
    slugs = [s for s in slugs if s not in published]

    def up(local, remote, ctype):
        for i in range(4):
            try:
                return upload_file(local, remote, ctype)
            except Exception as e:  # noqa: BLE001 — cortes de red intermitentes
                if i == 3:
                    raise
                print(f"   ↻ reintento {i + 1}: {str(e)[:80]}")
                time.sleep(5 * (i + 1))

    r = requests.get(f"{SUPABASE_URL}/storage/v1/object/public/{BUCKET}/autores/catalog.json", timeout=60)
    catalog = [c for c in r.json() if c.get("autor") not in set(slugs) | published] if r.status_code == 200 else []
    for slug in slugs:
        vdir = os.path.join(OUT, slug)
        mp4 = f"stoicom_autor_{slug}.mp4"
        if not os.path.exists(os.path.join(vdir, mp4)):
            print(f"   ⚠️ {slug}: no hay video, se omite.")
            continue
        url = up(os.path.join(vdir, mp4), f"autores/{slug}/{mp4}", "video/mp4")
        up(os.path.join(vdir, "caption.txt"), f"autores/{slug}/caption.txt", "text/plain; charset=utf-8")
        up(os.path.join(vdir, "reddit.md"), f"autores/{slug}/reddit.md", "text/markdown; charset=utf-8")
        up(os.path.join(vdir, "plan.json"), f"autores/{slug}/plan.json", "application/json")
        plan = AUTHOR_PLANS[slug]
        catalog.append({"autor": slug, "hook": plan.hook_text, "video_url": url, "caption": plan.social_caption,
                        "reddit_title": plan.reddit_title, "reddit_body": plan.reddit_body})
        print(f"   ⬆️  {slug} → {url}")
    catalog.sort(key=lambda c: c["autor"])
    path = os.path.join(OUT, "catalog.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)
    print(f"\n📚 Catálogo ({len(catalog)} autores): {up(path, 'autores/catalog.json', 'application/json')}")


def main():
    ap = argparse.ArgumentParser(description="Serie de videos sobre los autores que inspiran StoiCom")
    ap.add_argument("--autores", default="todos", help="Lista separada por comas o 'todos'")
    ap.add_argument("--voz", choices=["edge", "elevenlabs"], default="edge",
                    help="edge = gratis e ilimitada (por defecto); elevenlabs = consume cuota")
    ap.add_argument("--drive", default=None, help="Carpeta de Google Drive donde copiar cada video")
    ap.add_argument("--subir", action="store_true", help="Sube los videos y el catálogo a Supabase")
    ap.add_argument("--sin-render", dest="sin_render", action="store_true",
                    help="No vuelve a generar los videos (útil con --subir para subir los ya hechos)")
    args = ap.parse_args()

    batch.ALLOW_API_IMAGES = False  # las imágenes se generan aparte (Gemini web) y se dejan en la carpeta
    write_prompts()
    slugs = list(AUTHOR_PLANS) if args.autores == "todos" else [s.strip() for s in args.autores.split(",")]
    if args.sin_render:
        if args.subir:
            upload(slugs)
        return
    done = []
    for slug in slugs:
        try:
            done.append(make(slug, args.voz, args.drive))
        except Exception as e:  # noqa: BLE001
            print(f"   ❌ {slug}: {str(e)[:300]}")
    print(f"\n📦 {len(done)}/{len(slugs)} videos de autores listos en {OUT}")
    if args.subir:
        upload([d["autor"] for d in done])


if __name__ == "__main__":
    main()
