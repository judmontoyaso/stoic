import os
import sys
import json

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(HERE, "leads_100_verified.json")
output_file = os.path.join(HERE, "leads_clean_ready.json")

with open(input_file, "r", encoding="utf-8") as f:
    leads = json.load(f)

print(f"Total inicial en bruto: {len(leads)}")

bad_patterns = [
    "ejemplo", "example", "tu-email", "your", "sentry", "wix", "correo.com",
    "email.com", "domain.com", "u003e", "zxabprs", "460ff"
]

clean_leads = []
seen = set()

for l in leads:
    em = l.get("email", "").lower().strip()
    if not em or "@" not in em:
        continue
    if any(b in em for b in bad_patterns):
        continue
    if em in seen:
        continue

    seen.add(em)
    clean_leads.append(l)

print(f"Total leads limpios y verificados: {len(clean_leads)}")

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(clean_leads, f, ensure_ascii=False, indent=2)

for i, l in enumerate(clean_leads):
    print(f"[{i+1}] {l['name']} ({l['company']}) -> {l['email']}")
