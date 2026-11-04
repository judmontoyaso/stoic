import os
import sys
import re
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import quote, urlparse

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
output_file = os.path.join(HERE, "leads_100.json")

print("🔍 [Lead Prospector] Iniciando prospección de 100 empresas y profesionales en Colombia y LatAm...")

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

queries = [
    'site:co "contacto@" "software" OR "tecnologia"',
    'site:co "info@" "consultoria" OR "desarrollo"',
    'site:co "gerencia@" OR "direccion@" "innovacion"',
    'site:co "contacto@" "agencia" OR "digital"',
    'site:co "hola@" OR "contacto@" "startup"',
    'site:co "contacto@" "comunicacion" OR "capacitacion"',
    'site:es "contacto@" "consultoria tecnologica"',
    'site:es "info@" "desarrollo de software"',
    'site:es "contacto@" "liderazgo" OR "coaching directivo"',
    'site:com.co "contacto@" "servicios profesionales"'
]

leads = {}
email_regex = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')

ignored_domains = {
    "sentry.io", "wixpress.com", "example.com", "domain.com", "email.com",
    "google.com", "schema.org", "w3.org", "cloudflare.com", "github.com",
    "wordpress.org", "gravatar.com"
}

for q in queries:
    if len(leads) >= 100:
        break
    print(f"\nBuscando: {q}...")
    try:
        url = f"https://html.duckduckgo.com/html/?q={quote(q)}"
        resp = requests.get(url, headers=headers, timeout=15)
        soup = BeautifulSoup(resp.text, "html.parser")

        # 1. Extraer emails de los snippets de búsqueda
        results = soup.find_all("div", class_="result")
        for res in results:
            snippet = res.get_text()
            link_tag = res.find("a", class_="result__url")
            link = link_tag.get("href", "").strip() if link_tag else ""
            title_tag = res.find("a", class_="result__title")
            title = title_tag.get_text().strip() if title_tag else "Profesional"

            # Buscar correos en el snippet
            found_emails = email_regex.findall(snippet)
            for em in found_emails:
                em_lower = em.lower().strip(".")
                em_domain = em_lower.split("@")[1] if "@" in em_lower else ""
                
                if em_domain not in ignored_domains and not em_lower.endswith((".png", ".jpg", ".jpeg", ".webp")):
                    if em_lower not in leads:
                        # Extraer un nombre legible de la empresa/persona
                        company_name = title.split("-")[0].split("|")[0].strip()[:35]
                        leads[em_lower] = {
                            "email": em_lower,
                            "company_or_name": company_name,
                            "query": q,
                            "url": link
                        }
                        print(f"  [+] Lead #{len(leads)}: {em_lower} ({company_name})")
                        if len(leads) >= 100:
                            break

        time.sleep(2)
    except Exception as e:
        print(f"  Error en consulta: {e}")

print(f"\n✅ Total de leads recolectados: {len(leads)}")

# Guardar en JSON
import json
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(list(leads.values()), f, ensure_ascii=False, indent=2)

print(f"📁 Guardados en {output_file}")
