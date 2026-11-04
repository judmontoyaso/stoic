import os
import requests
import json

api_key = os.getenv("RESEND_API_KEY", "")
email_from = "StoiCom <no-reply@notifications.stoicom.app>"
email_to = "juandavidsolorzano73@gmail.com"

subject = "🏛 Juan David, una pregunta sobre tus presentaciones y reuniones"

html_content = """<!DOCTYPE html>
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
          Hola Juan David,
        </p>

        <p>
          Te escribo brevemente por tu liderazgo al frente de <strong>StoiCom</strong>.
        </p>

        <p>
          En el ecosistema directivo y de fundadores, la gran mayoría pierde impacto no por falta de visión, sino por <strong>cómo transmiten sus ideas bajo presión</strong>: tensión física al intervenir sin guion, muletillas al improvisar o dificultad para estructurar mensajes directos que convenzan a clientes y equipos.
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
                    <strong>Micro-retos de 3 minutos:</strong> Grábate hablando sin guion, identifica tus muletillas y gana aplomo inmediato.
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
    "from": email_from,
    "to": [email_to],
    "reply_to": email_to,
    "subject": subject,
    "html": html_content
}

res = requests.post(
    "https://api.resend.com/emails",
    headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    },
    json=payload
)

print(f"Status: {res.status_code}")
print(f"Response: {res.text}")
