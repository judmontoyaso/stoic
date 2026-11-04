import os
import sys
import re
import json
import requests
import urllib3
from urllib.parse import urljoin, urlparse

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
leads_file = os.path.join(HERE, "leads_colombia.json")

print("🚀 [Startup Lead Hunter] Descargando directorio de 133 startups y CEOs en Colombia...")

url = "https://raw.githubusercontent.com/carloslfu/Startup-Colombia-Empresas/master/README.md"
text = requests.get(url).text
blocks = text.split("## ")[1:]

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

email_regex = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')
ignored_exts = ('.png', '.jpg', '.jpeg', '.webp', '.svg', '.gif', '.js', '.css', '.woff', '.ico')
ignored_domains = {'sentry.io', 'schema.org', 'w3.org', 'cloudflare.com', 'google.com', 'facebook.com', 'example.com'}

leads = []
seen_emails = set()

print(f"Empresas a auditar: {len(blocks)}")

for i, b in enumerate(blocks):
    lines = b.split('\n')
    header_line = lines[0].strip()
    # Limpiar nombre
    comp_name = re.sub(r'^\d+\.\s*', '', header_line).strip()
    
    # Extraer usuario / fundador
    user_match = re.search(r'Usuario:\s*(.*)', b)
    founder = user_match.group(1).strip() if user_match else "Fundador"
    if not founder or founder == "N/A" or "facebook.com" in founder:
        founder = "Líder"

    # Extraer Web
    web_match = re.search(r'P[aá]gina Web:\s*\[(.*?)\]\((.*?)\)', b)
    website = None
    if web_match:
        website = web_match.group(2).strip()
    else:
        m = re.search(r'https?://[^\s\)]+', b)
        if m and 'facebook' not in m.group(0):
            website = m.group(0)

    if not website:
        continue

    print(f"[{i+1}/{len(blocks)}] {comp_name} ({founder}) -> {website}")

    # Intentar visitar el sitio web
    candidates = [website]
    # Agregar rutas típicas de contacto
    base = website.rstrip('/')
    candidates.append(f"{base}/contacto")
    candidates.append(f"{base}/contact")
    candidates.append(f"{base}/nosotros")

    comp_emails = []
    for target_url in candidates[:2]:
        try:
            r = requests.get(target_url, headers=headers, timeout=5, verify=False)
            if r.status_code == 200:
                raw_emails = email_regex.findall(r.text)
                for em in raw_emails:
                    em_lower = em.lower().strip('.')
                    dom = em_lower.split('@')[1] if '@' in em_lower else ''
                    if not em_lower.endswith(ignored_exts) and dom not in ignored_domains:
                        if em_lower not in seen_emails:
                            comp_emails.append(em_lower)
                            seen_emails.add(em_lower)
            if comp_emails:
                break
        except Exception:
            continue

    if comp_emails:
        lead_entry = {
            "name": founder,
            "company": comp_name,
            "website": website,
            "email": comp_emails[0]
        }
        leads.append(lead_entry)
        print(f"  🎯 LEAD CAPTURADO: {founder} <{comp_emails[0]}> ({comp_name})")

print(f"\n==========================================")
print(f"Total de leads capturados: {len(leads)}")
print(f"==========================================")

with open(leads_file, "w", encoding="utf-8") as f:
    json.dump(leads, f, ensure_ascii=False, indent=2)

print(f"Guardado en {leads_file}")
