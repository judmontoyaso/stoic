import os
import requests
import json
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
url = os.getenv("SUPABASE_URL").rstrip("/")
key = os.getenv("SUPABASE_SECRET_KEY")
headers = {"Authorization": f"Bearer {key}", "apikey": key}
bucket = os.getenv("SUPABASE_BUCKET", "stoicom")

res = requests.post(
    f"{url}/storage/v1/object/list/{bucket}",
    headers=headers,
    json={"prefix": "biblioteca_frases", "limit": 100}
)

if res.status_code == 200:
    items = res.json()
    print(f"Total items in biblioteca_frases: {len(items)}")
    for item in items:
        name = item.get("name")
        meta = item.get("metadata") or {}
        print(f" - {name} ({meta.get('mimetype')}) size: {meta.get('size')}")

# Download and inspect catalogo.json if exists
cat_url = f"{url}/storage/v1/object/public/{bucket}/biblioteca_frases/catalogo.json"
cat_res = requests.get(cat_url, headers=headers)
if cat_res.status_code == 200:
    print("\n--- CONTENIDO catalogo.json ---")
    data = cat_res.json()
    print(json.dumps(data, indent=2, ensure_ascii=False)[:2000])
else:
    print(f"\nNo se pudo descargar catalogo.json ({cat_res.status_code})")
