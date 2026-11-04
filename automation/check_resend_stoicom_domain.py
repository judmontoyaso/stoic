import os
import sys
import requests

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

HERE = os.path.dirname(os.path.abspath(__file__))
api_key = os.getenv("RESEND_API_KEY", "")
domain_id = "0d77498e-611d-4e96-a798-5cf5ef1f0996"

print("🔍 [Resend Domain Check] Comprobando verificación de notifications.stoicom.app...")

# 1. Trigger verification
v_resp = requests.post(
    f"https://api.resend.com/domains/{domain_id}/verify",
    headers={"Authorization": f"Bearer {api_key}", "User-Agent": "resend-python/2.0"}
)
print("Trigger verify status:", v_resp.status_code)

# 2. Get status
g_resp = requests.get(
    f"https://api.resend.com/domains/{domain_id}",
    headers={"Authorization": f"Bearer {api_key}", "User-Agent": "resend-python/2.0"}
)
data = g_resp.json()
print("Estado del dominio:", data.get("status"))
print("\nRegistros DNS requeridos:")
for rec in data.get("records", []):
    print(f"Tipo: {rec.get('type'):<6} Nombre: {rec.get('name'):<35} Estado: {rec.get('status')}")
