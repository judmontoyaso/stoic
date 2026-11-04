import os
import sys
import time
import json
import requests
from dotenv import load_dotenv

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.abspath(os.path.join(HERE, "..", ".env.local")))

RESEND_API_KEY = os.environ.get("RESEND_API_KEY", "")
EMAIL_FROM = os.environ.get("EMAIL_FROM", "StoiCom <no-reply@notifications.stoicom.app>")
REPLY_TO = "juandavidsolorzano73@gmail.com"

leads_file = os.path.join(HERE, "leads_verified_founders.json")
sent_log_file = os.path.join(HERE, "founders_sent_log.json")

print("🏛 [StoiCom VIP Outreach] Campaña Exclusiva a Fundadores y CEOs con Plantilla Pro")
print(f"De: {EMAIL_FROM}")
print(f"Responder a: {REPLY_TO}")

if not os.path.exists(leads_file):
    print(f"❌ Error: No existe el archivo de leads en {leads_file}")
    sys.exit(1)

with open(leads_file, "r", encoding="utf-8") as f:
    prospects = json.load(f)

sent_emails = set()
if os.path.exists(sent_log_file):
    try:
        with open(sent_log_file, "r", encoding="utf-8") as f:
            sent_emails = set(json.load(f))
    except Exception:
        sent_emails = set()

limit = len(prospects)
if len(sys.argv) > 1:
    limit = int(sys.argv[1])

to_send = [p for p in prospects if p["email"] not in sent_emails][:limit]
print(f"Total prospectos verificados: {len(prospects)}")
print(f"Ya enviados anteriormente: {len(sent_emails)}")
print(f"Prospectos a enviar en esta tanda: {len(to_send)}\n")

success_count = 0

for idx, p in enumerate(to_send):
    name = p["first_name"]
    company = p["company"]
    target_email = p["email"]

    subject = f"🏛 {name}, una pregunta sobre tus presentaciones y reuniones en {company}"

    html_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>StoiCom Executive Invitation</title>
</head>
<body style="margin: 0; padding: 30px 10px; background-color: #08080c; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; -webkit-font-smoothing: antialiased;">
  
  <table width="100%" border="0" cellspacing="0" cellpadding="0" style="max-width: 600px; margin: 0 auto; background-color: #111118; border: 1px solid #262635; border-radius: 16px; overflow: hidden; box-shadow: 0 20px 50px rgba(0,0,0,0.6);">
    
    <!-- HEADER BRANDING -->
    <tr>
      <td style="padding: 36px 40px 24px 40px; text-align: center; background: linear-gradient(180deg, #181824 0%, #111118 100%); border-bottom: 1px solid #20202d;">
        <table width="100%" border="0" cellspacing="0" cellpadding="0">
          <tr>
            <td align="center">
              <div style="display: inline-block; padding: 6px 14px; border-radius: 20px; background-color: rgba(201, 168, 76, 0.12); border: 1px solid rgba(201, 168, 76, 0.35); color: #c9a84c; font-size: 11px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; margin-bottom: 12px;">
                🏛 Programa de Comunicación Ejecutiva
              </div>
              <h1 style="margin: 6px 0 0 0; font-size: 28px; font-weight: 900; letter-spacing: 1px; color: #ffffff;">
                Stoi<span style="color: #c9a84c;">Com</span>
              </h1>
              <p style="margin: 4px 0 0 0; font-size: 12px; color: #88889c; text-transform: uppercase; letter-spacing: 2px;">
                Dominio de la voz, presencia y serenidad estoica
              </p>
            </td>
          </tr>
        </table>
      </td>
    </tr>

    <!-- BODY CONTENT -->
    <tr>
      <td style="padding: 36px 40px; color: #d6d6e2; font-size: 15px; line-height: 1.65;">
        
        <p style="margin-top: 0; font-size: 16px; font-weight: 600; color: #ffffff;">
          Hola {name},
        </p>

        <p>
          Te escribo brevemente por tu liderazgo al frente de <strong>{company}</strong>.
        </p>

        <p>
          En el ecosistema directivo y de fundadores, la gran mayoría pierde impacto no por falta de visión técnica, sino por <strong>cómo transmiten sus ideas bajo presión</strong>: tensión física al intervenir sin guion, muletillas al improvisar o dificultad para estructurar mensajes directos que convenzan a clientes y equipos en reuniones clave.
        </p>

        <p>
          En la filosofía estoica (Séneca, Marco Aurelio), la comunicación era tratada como un arte marcial mental: la verdadera autoridad no necesita adornos, sino <strong>concisión absoluta, calma bajo escrutinio y escucha activa</strong>.
        </p>

        <!-- HIGHLIGHT CARD -->
        <table width="100%" border="0" cellspacing="0" cellpadding="0" style="margin: 28px 0; background-color: #171722; border: 1px solid rgba(201, 168, 76, 0.3); border-radius: 12px; overflow: hidden;">
          <tr>
            <td style="padding: 24px 28px;">
              <div style="font-size: 11px; font-weight: 800; color: #c9a84c; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 14px;">
                ¿Qué incluye el entrenamiento diario?
              </div>
              <table width="100%" border="0" cellspacing="0" cellpadding="0">
                <tr>
                  <td style="padding: 6px 0; color: #e1e1ec; font-size: 14px;">
                    <span style="color: #c9a84c; font-weight: bold; margin-right: 8px;">✓</span>
                    <strong>Micro-retos de 3 minutos:</strong> Grábate hablando sin guion, audita tus muletillas y gana aplomo inmediato.
                  </td>
                </tr>
                <tr>
                  <td style="padding: 6px 0; color: #e1e1ec; font-size: 14px;">
                    <span style="color: #c9a84c; font-weight: bold; margin-right: 8px;">✓</span>
                    <strong>Diario Nocturno de Séneca:</strong> Reflexión estructurada para evaluar tu claridad y asertividad del día.
                  </td>
                </tr>
                <tr>
                  <td style="padding: 6px 0; color: #e1e1ec; font-size: 14px;">
                    <span style="color: #c9a84c; font-weight: bold; margin-right: 8px;">✓</span>
                    <strong>Sin teoría inútil:</strong> Práctica directa para all-hands, juntas y negociaciones clave.
                  </td>
                </tr>
              </table>
            </td>
          </tr>
        </table>

        <!-- QUOTE BLOCK -->
        <div style="border-left: 3px solid #c9a84c; padding: 12px 18px; margin: 24px 0; background-color: rgba(201, 168, 76, 0.05); font-style: italic; color: #bfbfc7; font-size: 14px;">
          &ldquo;Habla sólo cuando lo que tengas que decir sea más valioso que el silencio.&rdquo;
          <div style="font-style: normal; font-weight: 700; color: #c9a84c; font-size: 11px; margin-top: 6px; text-transform: uppercase;">
            — Séneca · De Tranquillitate Animi
          </div>
        </div>

        <p>
          Quiero invitarte a probar el programa sin ninguna barrera: tienes un <strong>pase VIP de 7 días gratuitos completos</strong> (sin tarjeta de crédito ni compromiso de renovación):
        </p>

        <!-- CTA BUTTON -->
        <table width="100%" border="0" cellspacing="0" cellpadding="0" style="margin: 32px 0 20px 0;">
          <tr>
            <td align="center">
              <a href="https://stoicom.app?ref=founders_vip" style="display: inline-block; background: linear-gradient(135deg, #d4af37 0%, #c9a84c 100%); color: #0a0a0f; font-size: 14px; font-weight: 800; text-transform: uppercase; letter-spacing: 1px; text-decoration: none; padding: 16px 36px; border-radius: 8px; box-shadow: 0 8px 25px rgba(201, 168, 76, 0.35);">
                Comenzar mis 7 Días Gratis
              </a>
              <div style="margin-top: 10px; font-size: 11px; color: #767688;">
                Garantía incondicional · Sin tarjeta requerida · Acceso inmediato
              </div>
            </td>
          </tr>
        </table>

        <p style="margin-top: 30px; margin-bottom: 0;">
          ¿Te hace sentido iniciar con el primer ejercicio de 3 minutos hoy?
        </p>

        <!-- SIGNATURE -->
        <div style="margin-top: 28px; padding-top: 20px; border-top: 1px solid #20202e;">
          <p style="margin: 0; color: #ffffff; font-weight: 700; font-size: 15px;">
            Juan Montoya
          </p>
          <p style="margin: 2px 0 0 0; color: #c9a84c; font-size: 13px; font-weight: 600;">
            Fundador · StoiCom
          </p>
          <p style="margin: 2px 0 0 0; font-size: 12px; color: #7a7a8c;">
            <a href="https://stoicom.app" style="color: #8c8c9e; text-decoration: none;">stoicom.app</a>
          </p>
        </div>

      </td>
    </tr>

    <!-- FOOTER -->
    <tr>
      <td style="padding: 24px 40px; background-color: #0c0c12; border-top: 1px solid #1c1c28; text-align: center; color: #5a5a6e; font-size: 11px; line-height: 1.5;">
        <p style="margin: 0; text-transform: uppercase; letter-spacing: 1.5px; font-weight: 700; color: #7a7a8e;">
          Memento Mori · Carpe Diem
        </p>
        <p style="margin: 8px 0 0 0;">
          StoiCom — Entrenamiento diario de comunicación para líderes y directivos.
        </p>
      </td>
    </tr>

  </table>

</body>
</html>"""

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
                "Content-Type": "application/json"
            },
            json=payload,
            timeout=10
        )
        if res.status_code in [200, 201]:
            print(f"   ✅ Entregado ID: {res.json().get('id')}")
            sent_emails.add(target_email)
            success_count += 1
        else:
            print(f"   ⚠️ Error ({res.status_code}): {res.text}")
    except Exception as e:
        print(f"   ❌ Error: {e}")

    # Pausa de 6 segundos entre correos para entrega VIP
    time.sleep(6)

with open(sent_log_file, "w", encoding="utf-8") as f:
    json.dump(list(sent_emails), f, indent=2)

print(f"\n🎉 Tanda completada: {success_count} emails enviados exitosamente con plantilla profesional.")
