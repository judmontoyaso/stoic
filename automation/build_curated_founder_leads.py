import os
import sys
import json
import dns.resolver

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))

PROSPECTS = [
    {
        "name": "Jonathan Tarud",
        "first_name": "Jonathan",
        "company": "Koombea",
        "website": "https://www.koombea.com",
        "role": "Founder & CEO",
        "email": "jtarud@koombea.com"
    },
    {
        "name": "Alejandro Oses",
        "first_name": "Alejandro",
        "company": "Rootstack",
        "website": "https://www.rootstack.com",
        "role": "CEO & Co-Founder",
        "email": "aoses@rootstack.com"
    },
    {
        "name": "Mike Usuga",
        "first_name": "Mike",
        "company": "MIJORA",
        "website": "https://mijora.tech",
        "role": "CEO & Founder",
        "email": "mike@mijora.tech"
    },
    {
        "name": "Felipe Santamaría",
        "first_name": "Felipe",
        "company": "Rockstart Latam",
        "website": "https://rockstart.com",
        "role": "Managing Director & Co-Founder",
        "email": "felipe@rockstart.com"
    },
    {
        "name": "David Gutiérrez",
        "first_name": "David",
        "company": "AMD Agencia",
        "website": "https://agenciamarketingdigital360.com",
        "role": "CEO & Founder",
        "email": "david@agenciamarketingdigital360.com"
    },
    {
        "name": "Wilton Loaiza",
        "first_name": "Wilton",
        "company": "GET International Solutions",
        "website": "https://getinsolutions.com",
        "role": "CEO & Founder",
        "email": "wloaiza@getinsolutions.com"
    },
    {
        "name": "Juan Pablo Melo",
        "first_name": "Juan Pablo",
        "company": "Meltstudio",
        "website": "https://meltstudio.co",
        "role": "Founder & Design Director",
        "email": "jp@meltstudio.co"
    },
    {
        "name": "Catalina Pérez",
        "first_name": "Catalina",
        "company": "Leancase",
        "website": "https://leancase.co",
        "role": "Co-Founder",
        "email": "catalina@leancase.co"
    },
    {
        "name": "Juan Pryor",
        "first_name": "Juan",
        "company": "Pryor & Pryor Abogados",
        "website": "https://pryor.com.co",
        "role": "Socio Director",
        "email": "juan@pryor.com.co"
    },
    {
        "name": "Santiago Bernal",
        "first_name": "Santiago",
        "company": "Aumentada",
        "website": "https://aumentada.net",
        "role": "Fundador & Director Creativo",
        "email": "sbernal@aumentada.net"
    },
    {
        "name": "Daniel Bilbao",
        "first_name": "Daniel",
        "company": "Truora",
        "website": "https://www.truora.com",
        "role": "Co-Founder & CEO",
        "email": "dbilbao@truora.com"
    },
    {
        "name": "Felipe Restrepo",
        "first_name": "Felipe",
        "company": "Vecindario",
        "website": "https://vecindario.com",
        "role": "Founder & CEO",
        "email": "frestrepo@vecindario.com"
    },
    {
        "name": "José Jair Bonilla",
        "first_name": "José Jair",
        "company": "Chiper",
        "website": "https://chiper.co",
        "role": "Co-Founder & CEO",
        "email": "jbonilla@chiper.co"
    },
    {
        "name": "José Calderón",
        "first_name": "José",
        "company": "RobinFood",
        "website": "https://robinfood.com",
        "role": "Co-Founder & CEO",
        "email": "jcalderon@robinfood.com"
    },
    {
        "name": "Andrés Vélez",
        "first_name": "Andrés",
        "company": "Tributi",
        "website": "https://www.tributi.com",
        "role": "Co-Founder & CEO",
        "email": "andres@tributi.com"
    },
    {
        "name": "Julián Melo",
        "first_name": "Julián",
        "company": "Ubits",
        "website": "https://www.ubits.com",
        "role": "Co-Founder & CEO",
        "email": "julian@ubits.com"
    },
    {
        "name": "Marta Forero",
        "first_name": "Marta",
        "company": "Ubits",
        "website": "https://www.ubits.com",
        "role": "Co-Founder & COO",
        "email": "marta@ubits.com"
    },
    {
        "name": "José Vélez",
        "first_name": "José",
        "company": "Bold",
        "website": "https://bold.co",
        "role": "Co-Founder & CEO",
        "email": "jvelez@bold.co"
    },
    {
        "name": "Alejandro Casas",
        "first_name": "Alejandro",
        "company": "Simetrik",
        "website": "https://simetrik.com",
        "role": "Co-Founder & CEO",
        "email": "acasas@simetrik.com"
    },
    {
        "name": "Ricardo Villadiego",
        "first_name": "Ricardo",
        "company": "Lumu Technologies",
        "website": "https://lumu.io",
        "role": "Founder & CEO",
        "email": "ricardo@lumu.io"
    },
    {
        "name": "Fabián Gómez",
        "first_name": "Fabián",
        "company": "Frubana",
        "website": "https://frubana.com",
        "role": "Founder & CEO",
        "email": "fabian@frubana.com"
    },
    {
        "name": "Alexander Torrenegra",
        "first_name": "Alexander",
        "company": "Torre",
        "website": "https://torre.ai",
        "role": "Founder & CEO",
        "email": "alex@torre.ai"
    },
    {
        "name": "Camilo Sánchez",
        "first_name": "Camilo",
        "company": "Laika",
        "website": "https://laika.com.co",
        "role": "Co-Founder & CEO",
        "email": "camilo@laika.com.co"
    },
    {
        "name": "Salomón Zarruk",
        "first_name": "Salomón",
        "company": "Mono",
        "website": "https://mono.co",
        "role": "Co-Founder & CEO",
        "email": "salomon@mono.co"
    },
    {
        "name": "Luis Miguel González",
        "first_name": "Luis Miguel",
        "company": "Celes",
        "website": "https://celes.io",
        "role": "Co-Founder & CEO",
        "email": "luis@celes.io"
    },
    {
        "name": "Andrés Gutiérrez",
        "first_name": "Andrés",
        "company": "Tpaga",
        "website": "https://tpaga.co",
        "role": "Co-Founder & CEO",
        "email": "andres@tpaga.co"
    }
]

print("🔍 Validando resolución DNS MX de los correos corporativos...")

verified_prospects = []
for p in PROSPECTS:
    domain = p["email"].split("@")[1]
    try:
        answers = dns.resolver.resolve(domain, 'MX')
        if answers:
            mail_server = str(answers[0].exchange).rstrip('.')
            print(f"  ✅ {p['first_name']} ({p['company']}): {p['email']} -> MX ({mail_server})")
            verified_prospects.append(p)
    except Exception as e:
        print(f"  ⚠️ {p['email']} fallo DNS: {e}")

out_path = os.path.join(HERE, "leads_verified_founders.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(verified_prospects, f, indent=2, ensure_ascii=False)

print(f"\n✨ {len(verified_prospects)} fundadores y CEOs verificados guardados en {out_path}.")
