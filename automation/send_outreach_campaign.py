import os
import sys
import time
import json
import requests
from dotenv import load_dotenv

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
# Cargar .env.local de la raíz
load_dotenv(os.path.abspath(os.path.join(HERE, "..", ".env.local")))

RESEND_API_KEY = os.environ.get("RESEND_API_KEY", "")
EMAIL_FROM = os.environ.get("EMAIL_FROM", "StoiCom <no-reply@notifications.stoicom.app>")
REPLY_TO = os.environ.get("NOTIFICATION_EMAIL", "juandavidsolorzano73@gmail.com")

leads_file = os.path.join(HERE, "leads_clean_ready.json")
sent_log_file = os.path.join(HERE, "campaign_sent_log.json")

print("📧 [StoiCom Email Engine] Sistema de Envío de Campaña de Clientes")
print(f"De: {EMAIL_FROM}")
print(f"Responder a: {REPLY_TO}")

if not os.path.exists(leads_file):
    print(f"❌ Error: No existe el archivo de leads en {leads_file}")
    sys.exit(1)

with open(leads_file, "r", encoding="utf-8") as f:
    leads = json.load(f)

# Cargar registro de ya enviados
sent_emails = set()
if os.path.exists(sent_log_file):
    try:
        with open(sent_log_file, "r", encoding="utf-8") as f:
            sent_emails = set(json.load(f))
    except Exception:
        sent_emails = set()

print(f"Total de leads disponibles: {len(leads)}")
print(f"Leads ya contactados anteriormente: {len(sent_emails)}")

# Argumento opcional de límite
limit = 100
if len(sys.argv) > 1:
    limit = int(sys.argv[1])

to_send = [l for l in leads if l["email"] not in sent_emails][:limit]
print(f"Leads seleccionados para esta tanda: {len(to_send)}\n")

success_count = 0

for idx, lead in enumerate(to_send):
    name = lead.get("name", "Fundador").split()[0]  # Primer nombre
    company = lead.get("company", "su empresa")
    target_email = lead["email"]

    subject = f"Una pregunta rápida sobre tus reuniones / El reto de 3 minutos"

    html_content = f"""
    <div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; color: #222; font-size: 15px; line-height: 1.6; max-width: 580px;">
        <p>Hola {name},</p>
        
        <p>Te escribo brevemente porque veo tu liderazgo al frente de <strong>{company}</strong>.</p>
        
        <p>La gran mayoría de fundadores y directivos pierden impacto no por falta de capacidad técnica, sino por cómo transmiten sus ideas bajo presión: muletillas al improvisar, tensión al hablar sin guion o dificultad para estructurar mensajes directos en reuniones.</p>
        
        <p>En la filosofía estoica (Séneca, Marco Aurelio), la comunicación era tratada como una disciplina diaria: la verdadera autoridad no nace de adornar las palabras, sino de la concisión, la calma mental y la escucha activa.</p>
        
        <p>Por eso creamos <strong>StoiCom</strong> (<a href="https://stoicom.app" style="color: #000; font-weight: bold;">stoicom.app</a>): un entrenamiento guiado de 90 días con micro-ejercicios de 3 minutos diarios para hablar con seguridad y elocuencia bajo presión.</p>
        
        <p>Me gustaría regalarte un <strong>pase de 7 días gratuitos completos</strong> (sin tarjeta ni compromiso) para que pruebes los primeros retos del programa:</p>
        
        <p style="margin: 25px 0;">
            <a href="https://stoicom.app?ref=outreach" style="background-color: #111; color: #fff; padding: 12px 20px; text-decoration: none; border-radius: 6px; font-weight: 600; display: inline-block;">Probar 7 Días Gratis en StoiCom</a>
        </p>
        
        <p>¿Te haría sentido probar el primer ejercicio hoy?</p>
        
        <p>Un abrazo,<br>
        <strong>Juan Montoya</strong><br>
        Fundador de StoiCom<br>
        <a href="https://stoicom.app" style="color: #666;">stoicom.app</a></p>
    </div>
    """

    payload = {
        "from": EMAIL_FROM,
        "to": [target_email],
        "reply_to": REPLY_TO,
        "subject": subject,
        "html": html_content
    }

    try:
        print(f"[{idx+1}/{len(to_send)}] Enviando a {name} ({company}) <{target_email}>...")
        res = requests.post(
            "https://api.resend.com/emails",
            headers={
                "Authorization": f"Bearer {RESEND_API_KEY}",
                "Content-Type": "application/json",
                "User-Agent": "resend-python/2.0"
            },
            json=payload,
            timeout=10
        )
        if res.status_code in [200, 201]:
            print(f"   ✅ Entregado con éxito ID: {res.json().get('id')}")
            sent_emails.add(target_email)
            success_count += 1
        else:
            print(f"   ⚠️ Error ({res.status_code}): {res.text}")
    except Exception as e:
        print(f"   ❌ Excepción: {e}")

    # Pausa humana entre envíos (3 segundos) para proteger reputación de dominio
    time.sleep(3)

# Guardar registro de enviados
with open(sent_log_file, "w", encoding="utf-8") as f:
    json.dump(list(sent_emails), f, indent=2)

print(f"\n🎉 Campaña completada: {success_count} emails enviados exitosamente a bandejas de entrada.")
