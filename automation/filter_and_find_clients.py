import os
import sys
import json
import glob
import re

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))

BLACKLIST_PREFIXES = [
    "soporte@", "support@", "ticket@", "tickets@", "help@", "ayuda@",
    "billing@", "facturacion@", "juridica@", "legal@", "notificaciones@",
    "no-reply@", "noreply@", "privacidad@", "privacy@", "jobs@", "talento@",
    "rrhh@", "hr@", "admin@", "postmaster@", "abuse@", "webmaster@"
]

# Correos a los que ya se les envió en la primera tanda
sent_emails = {
    "soporte@alltimetech.com.co", "info@aumentada.net", "support78win@gmail.com",
    "contacto@cymetria.com", "gerencia@dardocreativo.com", "hola@digitaldreams.co",
    "drmacbta@gmail.com", "info@espaciodigitalmarketing.com", "contacto@financial-lab.com",
    "juridica@semana.com", "wloaiza@getinsolutions.com", "ticket@hostingfacil.co",
    "web@justgo.co", "info@lavalocolombia.com", "catalina@leancase.co",
    "info@mesfix.com", "info@p4s.co", "soporte@recorvet.com", "empresas@platzi.com",
    "ridius@mail.com", "juan@pryor.com.co", "tt88innet@gmail.com", "contacto@saelo.co",
    "info@soaconsultingonline.com", "ok8386finance@gmail.com", "billetera@tpaga.co",
    "contacto@trespimedios.co", "info@ubidots.com", "contacto@valopes.com",
    "info@10pearls.com", "info@esaesas.edu.co", "info@gmltech.co", "business@hugeinc.com",
    "hello@jobsity.com", "jp@meltstudio.co", "hello@pragma.co", "info@sancrisoft.com",
    "sales@scopicsoftware.com", "support@smartgridcis.com", "admon@sourcemeridian.com",
    "sales@teaminternational.com", "hello@uruit.com", "info@webcreek.com",
    "info@xprt.io", "soporte@grupor5.com", "sales@guruhotel.com", "soporte@aleluya.com",
    "notificacionesrappi@rappi.com", "contact@twilio.com", "info@workera.ai"
}

def is_clean_email(email):
    email = email.strip().lower()
    if not re.match(r"^[^@]+@[^@]+\.[^@]+$", email):
        return False
    for prefix in BLACKLIST_PREFIXES:
        if email.startswith(prefix):
            return False
    if email in sent_emails:
        return False
    return True

all_leads = []
lead_files = glob.glob(os.path.join(HERE, "leads_*.json"))
for f in lead_files:
    try:
        with open(f, "r", encoding="utf-8") as fp:
            data = json.load(fp)
            if isinstance(data, list):
                all_leads.extend(data)
    except Exception as e:
        print(f"Error reading {f}: {e}")

unique_clean = []
seen = set()

for lead in all_leads:
    em = lead.get("email", "").strip().lower()
    if is_clean_email(em) and em not in seen:
        seen.add(em)
        unique_clean.append({
            "name": lead.get("name", "Fundador"),
            "company": lead.get("company", "su empresa"),
            "website": lead.get("website", ""),
            "email": em
        })

print(f"Total leads únicos limpios disponibles en almacenamiento local: {len(unique_clean)}")
for i, l in enumerate(unique_clean[:10]):
    print(f"  {i+1}. {l['name']} - {l['company']} <{l['email']}>")

output_file = os.path.join(HERE, "leads_curated_verified.json")
with open(output_file, "w", encoding="utf-8") as fp:
    json.dump(unique_clean, fp, indent=2, ensure_ascii=False)
print(f"Guardados en {output_file}")
