import os
import requests
from dotenv import load_dotenv

HERE = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(HERE, ".env"))
url = os.getenv("SUPABASE_URL", "https://rnmykblecgmbajprreau.supabase.co").rstrip("/")
key = os.getenv("SUPABASE_SECRET_KEY", "")
bucket = os.getenv("SUPABASE_BUCKET", "stoicom")

headers = {
    "Authorization": f"Bearer {key}",
    "apikey": key,
    "Content-Type": "application/json"
}

def get_folder_size(prefix):
    total = 0
    count = 0
    r = requests.post(f"{url}/storage/v1/object/list/{bucket}", headers=headers, json={"prefix": prefix, "limit": 1000})
    if r.status_code != 200:
        return 0, 0
    for it in r.json():
        if it.get("id") is None:
            sub_count, sub_bytes = get_folder_size(f"{prefix}/{it['name']}" if prefix else it['name'])
            count += sub_count
            total += sub_bytes
        else:
            meta = it.get("metadata", {})
            total += meta.get("size", 0) if meta else 0
            count += 1
    return count, total

grand_total = 0
for folder in ["videos", "videos_cine", "biblioteca_frases"]:
    cnt, bts = get_folder_size(folder)
    grand_total += bts
    print(f"Carpeta [{folder}]: {cnt} archivos, {bts / (1024*1024):.2f} MB")

used_mb = grand_total / (1024 * 1024)
free_mb = 1024 - used_mb
print(f"\nTOTAL Supabase Storage usado: {used_mb:.2f} MB / 1024 MB")
print(f"Espacio libre en el tier gratuito: {free_mb:.2f} MB")
