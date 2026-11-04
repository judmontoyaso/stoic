import os
import sys
import re
import json
import requests
import urllib3
from urllib.parse import urlparse

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
output_file = os.path.join(HERE, "leads_100_verified.json")

print("🚀 [Master Lead Prospector] Recopilando 100 leads de empresas y líderes en Colombia...")

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

email_regex = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')
ignored_exts = ('.png', '.jpg', '.jpeg', '.webp', '.svg', '.gif', '.js', '.css', '.woff', '.ico')
ignored_domains = {'sentry.io', 'schema.org', 'w3.org', 'cloudflare.com', 'google.com', 'facebook.com', 'example.com', 'wixpress.com'}
blacklisted_emails = {'micorreo@correo.com', 'email@domain.com', 'tu@correo.com', 'name@email.com'}

leads = []
seen_emails = set()

# 1. Cargar existentes si los hay de la tanda previa limpia
prev_file = os.path.join(HERE, "leads_colombia.json")
if os.path.exists(prev_file):
    try:
        with open(prev_file, "r", encoding="utf-8") as f:
            prev_data = json.load(f)
            for item in prev_data:
                em = item.get("email", "").lower().strip()
                dom = em.split('@')[1] if '@' in em else ''
                if em and '@' in em and em not in blacklisted_emails and dom not in ignored_domains:
                    if not em.startswith(('460ff', 'zxabprs')):  # filtrar sentry y hotmail aleatorio
                        if em not in seen_emails:
                            seen_emails.add(em)
                            leads.append(item)
    except Exception:
        pass

print(f"Leads base iniciales limpios: {len(leads)}")

# 2. Descargar directorio awesome-jobs-colombia
url_jobs = "https://raw.githubusercontent.com/suarezafelipe/awesome-jobs-colombia/master/README.md"
resp_jobs = requests.get(url_jobs).text

# Extraer empresas y enlaces (excluyendo glassdoor, linkedin, crunchbase, workable)
raw_links = re.findall(r'\[([^\]]+)\]\((https?://[^\)]+)\)', resp_jobs)
targets = []
for name, link in raw_links:
    parsed = urlparse(link)
    dom = parsed.netloc.lower()
    if not any(b in dom for b in ['glassdoor', 'linkedin', 'crunchbase', 'workable', 'typeform', 'github', 'force.com', 'apple.com', 'google.com']):
        targets.append((name.strip(), f"{parsed.scheme}://{parsed.netloc}"))

print(f"Empresas tecnológicas identificadas en Colombia: {len(targets)}")

# 3. Escanear sitios web hasta alcanzar 100 leads
for idx, (comp_name, base_url) in enumerate(targets):
    if len(leads) >= 100:
        break

    print(f"[{idx+1}/{len(targets)}] Analizando: {comp_name} ({base_url})...")
    candidates = [base_url, f"{base_url}/contacto", f"{base_url}/contact", f"{base_url}/nosotros", f"{base_url}/about"]

    found_for_company = False
    for target in candidates[:2]:
        try:
            r = requests.get(target, headers=headers, timeout=6, verify=False)
            if r.status_code == 200:
                raw_emails = email_regex.findall(r.text)
                for em in raw_emails:
                    em_lower = em.lower().strip('.')
                    dom = em_lower.split('@')[1] if '@' in em_lower else ''
                    if not em_lower.endswith(ignored_exts) and dom not in ignored_domains and em_lower not in blacklisted_emails:
                        if em_lower not in seen_emails and not em_lower.startswith('wix'):
                            seen_emails.add(em_lower)
                            leads.append({
                                "name": "Líder de Equipo",
                                "company": comp_name,
                                "website": base_url,
                                "email": em_lower
                            })
                            print(f"  🎯 LEAD #{len(leads)}: {comp_name} -> {em_lower}")
                            found_for_company = True
                            break
            if found_for_company:
                break
        except Exception:
            continue

print(f"\n==========================================")
print(f"Total final de leads listos: {len(leads)}")
print(f"==========================================")

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(leads, f, ensure_ascii=False, indent=2)

print(f"Guardado en {output_file}")
