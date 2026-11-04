import os
import requests
import json
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
url = os.getenv("SUPABASE_URL").rstrip("/")
bucket = os.getenv("SUPABASE_BUCKET", "stoicom")

cat_url = f"{url}/storage/v1/object/public/{bucket}/biblioteca_frases/catalogo.json"
r = requests.get(cat_url)
if r.status_code == 200:
    items = r.json()
    print(f"Total frases encontradas: {len(items)}")
    for i, it in enumerate(items):
        print(f"[{i+1}] ID: {it.get('id')}")
        print(f"    Texto: {it.get('texto')}")
        print(f"    Autor: {it.get('autor')} | Fuente: {it.get('fuente')}")
        print(f"    Post 4x5: {it.get('urls', {}).get('post_4x5')}")
        print(f"    Historia 9x16: {it.get('urls', {}).get('historia_9x16')}")
        print("-" * 50)
else:
    print(f"Error {r.status_code}")
