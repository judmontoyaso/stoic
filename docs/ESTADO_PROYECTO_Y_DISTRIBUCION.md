# StoiCom — Estado Maestro del Proyecto, Infraestructura y Crecimiento

**Fecha de actualización:** 12 de Octubre, 2026  
**Dominio principal:** [stoicom.app](https://stoicom.app)  
**Dominio de correo oficial:** `notifications.stoicom.app` (Resend / AWS SES)  
**Canales oficiales:** TikTok ([@stoicom.app](https://www.tiktok.com/@stoicom.app)) · Instagram ([@stoicomapp](https://www.instagram.com/stoicomapp))  

---

## 1. Arquitectura y Stack Tecnológico

El proyecto es una aplicación web progresiva (PWA) de entrenamiento de comunicación diaria basada en filosofía estoica (Séneca, Epicteto, Marco Aurelio) estructurada en módulos progresivos de 90 días.

| Capa | Tecnología / Proveedor | Propósito y Configuración |
| :--- | :--- | :--- |
| **Frontend & SSR** | Next.js 16 (Turbopack, App Router), React 19, Tailwind CSS | Experiencia PWA instalable en iOS, Android y Desktop. Tema oscuro estoico con detalles dorados (`#c9a84c`). |
| **Backend & Base de Datos** | Supabase (Postgres, Auth, Storage, Edge Functions) | Autenticación OAuth con Google, esquema `stoic` con tablas de tracks, retos diarios, diarios personales, audios de voz y pagos. |
| **Pagos Internacionales** | **Lemon Squeezy** (Merchant of Record oficial) | Pago anual único ($59 USD / 12 meses). Soporta Tarjetas Globales, PayPal, Apple Pay y Google Pay. Webhooks HMAC SHA-256 en `/api/webhooks/lemonsqueezy`. |
| **Pagos Locales (Colombia)** | **Mercado Pago** | Pagos en pesos colombianos (COP) vía PSE, Nequi y tarjetas bancarias locales. |
| **Email Transaccional & Outreach** | **Resend** (Dominio `notifications.stoicom.app`) | DKIM, SPF, MX y CNAME 100% verificados. Remitente: `StoiCom <no-reply@notifications.stoicom.app>`. |
| **Inteligencia Artificial** | Google Gemini 2.5 Flash / Pro, Veo Video Generation | Feedback en tiempo real para transcripciones de audio, muletillas y generación de contenido visual. |
| **Automatización y Distribución** | Python 3.10, Playwright Headless, FFMPEG | Publicación autónoma de videos en TikTok e Instagram Reels, auditoría de métricas y prospección B2B. |

---

## 2. Flujo de Acceso, Cobro y Onboarding de Usuarios

El modelo de negocio es **un solo pago anual (Fundador)** sin cobros automáticos ni suscripciones sorpresa:

```
[Visitante Landing]
        │
        ├─► (Moneda COP) ──► Redirección a /login ──► Google OAuth ──► /auth/verify ──► Mercado Pago (PSE/Nequi)
        │
        └─► (Moneda USD) ──► Botón "Pagar $59 USD" ──► Lemon Squeezy Checkout
                                      │
                                      ├─► Si ya estaba logueado: Lleva custom_data.user_id y email prellenado.
                                      │
                                      └─► Si es compra directa de invitado:
                                                │
                                                ▼
                                    Webhook (/api/webhooks/lemonsqueezy)
                                    Registra pago en stoic.payments
                                                │
                                                ▼
                                    Al hacer login por 1ª vez (/auth/callback):
                                    Detecta el pago por email y AUTO-APRUEBA al usuario
                                    con 1 año de acceso Fundador inmediatamente.
```

---

## 3. Estado de Canales de Distribución y Redes Sociales

### A. TikTok (`@stoicom.app`)
- **Estado de Cuenta:** 100% Pública, activa y verificada en TikTok Creator Studio.
- **Videos Publicados:**
  - **Días 1 al 7** publicados y sincronizados con llamados a la acción claros hacia `stoicom.app`.
  - **Día 7**: `stoicom_dia_07.mp4` ("Evaluar tus errores no es debilidad, sino el inicio del autodominio...").
- **Métricas:** El Día 4 comenzó a despegar orgánicamente con 113+ visualizaciones y 11 likes. El Día 7 completa la primera semana del reto estoico.
- **Script universal:** `py automation/publish_tiktok_day.py <NUMERO_DIA>`

### B. Instagram (`@stoicomapp`)
- **Estado de Cuenta:** Activa y verificada. Feed desbloqueado.
- **Reels Publicados:**
  - **Días 1 al 7** publicados como Reels verticales en alta definición.
  - Portadas y miniaturas con esculturas clásicas y tipografía de alto contraste.
  - Biografía optimizada con llamado a la acción hacia `stoicom.app`.
- **Script universal:** `py automation/publish_ig_day.py <NUMERO_DIA>`

### C. Campaña de Email Outreach B2B — PAUSADA, requiere corrección

- **Infraestructura:** Dominio `notifications.stoicom.app` verificado en Resend (DKIM, MX `feedback-smtp.us-east-1.amazonses.com`).
- **Plantilla:** Diseño ejecutivo responsive *Dark Gold* (`#08080c` y `#c9a84c`), badge institucional, cita de Séneca, tarjeta de micro-retos y CTA.
- **Envío realizado:** 24 correos despachados el 12-oct-2026 (ver `automation/founders_sent_log.json`).

**Qué se sabe y qué no, con precisión:**

| Afirmación previa | Realidad verificable |
| :--- | :--- |
| "24/24 entregados (200 OK)" | `send_curated_founders.py:223` interpreta `200/201` como entrega. Un 200 de Resend solo significa **aceptado en cola**. La entrega real es asíncrona. |
| "Cero rebotes" | **No medido.** No existe webhook de Resend (`bounce`/`complaint`) en el repo. No hay forma actual de conocer la tasa de rebote. |
| "Correos verificados" | `build_curated_founder_leads.py:228` solo resuelve el registro **MX del dominio**. Confirma que la empresa recibe correo, **no que el buzón exista**. Las direcciones son patrones adivinados (`inicial+apellido@dominio`) escritos a mano en la lista `PROSPECTS`. |

**Riesgos abiertos (bloquean reanudar la campaña):**

1. **Dominio compartido — crítico.** `notifications.stoicom.app` entrega *también* los magic links de login. Rebotes o quejas de spam por outreach frío degradan la reputación del dominio que da acceso a los clientes que pagaron. **Separar:** transaccional en `notifications.`, outreach en un subdominio propio con warmup independiente.
2. **Sin mecanismo de baja.** La plantilla HTML no incluye enlace de desuscripción ni header `List-Unsubscribe`.
3. **Ley 1581 de 2012 (Colombia).** El tratamiento de datos personales con fines comerciales exige autorización previa del titular. Los envíos fueron en frío, a direcciones inferidas, sin opt-in. Revisar con asesoría legal antes de reanudar.

**Pipeline de scraping: NO USAR.** `filter_and_find_clients.py` produce basura. Muestra real de su salida en `leads_curated_verified.json`: `your@email.com`, `tu-email@ejemplo.com`, `tu-email@ejemplo.com`, y direcciones internas de ingesta de Sentry (`...@o384776.ingest.sentry.io`). Son placeholders de plantillas web, no leads. Enviar a esa lista quemaría el dominio.

**Canal recomendado para los 24 nombres (que sí son investigación válida):** LinkedIn, conexión + mensaje personal. Mayor tasa de respuesta que el correo frío, sin riesgo de reputación de dominio ni exposición bajo Ley 1581.

---

## 4. Cómo Ganar Visualizaciones y Seguidores Exponenciales en TikTok e Instagram

Para escalar de decenas de vistas a **decenas de miles y viralidad constante**, se deben aplicar las reglas matemáticas y de comportamiento que premian los algoritmos de TikTok y Meta Reels:

### 1. La Regla de los Primeros 3 Segundos (Hook Rate)
El algoritmo solo prueba un video con un lote inicial de 200 a 500 personas. Si más del 65% desliza antes del segundo 3, el video muere:
- **Patrón de interrupción visual:** Cambios de plano cada 1.5 a 2.5 segundos (exactamente como los videos generados con Veo/estatuas con dinamismo).
- **Ganchos contrarios a la intuición (Provocative Hooks):**
  - ❌ *"Hoy te voy a enseñar a hablar mejor..."* (aburrido, baja retención).
  - ✅ *"La razón por la que te trabas en reuniones no es timidez, es arrogancia estoica."*
  - ✅ *"Si usas muletillas como 'ehh' o 'o sea', estás pidiendo permiso para existir."*

### 2. Tasa de Finalización y Loop (Completion Rate)
Un video que se ve al 100% o que hace loop (se reproduce 1.2 veces por usuario) entra automáticamente al siguiente escalón algorítmico (10,000+ vistas):
- Videos concisos de **25 a 35 segundos** tienen un 300% más de probabilidad de completarse que videos de 60 segundos.
- Finales en loop continuo (la última frase conecta gramaticalmente con la primera).

### 3. Métricas de Alto Valor: Shares y Saves > Likes
TikTok e Instagram valoran las acciones en este orden estricto de peso:
1. **Compartidos (Shares / DM):** Enviar el video a un amigo por WhatsApp/Instagram multiplica el alcance x10.
2. **Guardados (Saves / Marcadores):** Indica valor educativo o técnico que el usuario quiere repasar más tarde.
3. **Comentarios (Comments):** Debates y opiniones.
4. **Likes:** La métrica de menor peso algorítmico.

### 4. Comentarios Ancla (Piggybacking) — SOLO MANUAL

Comentar temprano (primera hora) en videos grandes del nicho —oratoria, negocios, podcasts de fundadores— sí genera visitas de perfil reales. Es una de las tácticas orgánicas más efectivas para una cuenta nueva.

**Debe hacerse a mano. No automatizar.** Razones:

- El engagement automatizado viola los términos de servicio de TikTok y de Instagram. La sanción típica no es advertencia: es shadowban del alcance o cierre de cuenta.
- **`@stoicomapp` ya tiene historial.** La cuenta fue suspendida y recuperada mediante resolución automatizada de captchas (evidencia en `automation/`: `ig_suspended_screen.png`, `solve_ig_human_challenge.py`, `ig_captcha_attempt_*.png`). Meta vigila con más rigor las cuentas reincidentes. Un segundo incidente puede ser permanente y se perderían el handle y los reels publicados.
- El valor de la táctica está en que el comentario sea genuinamente bueno. Es exactamente lo que un script no puede producir. 15 comentarios escritos por una persona rinden más que 500 generados.

**Scripts de automatización de engagement y de resolución de captchas: no desarrollar ni ejecutar.** Los archivos existentes de ese tipo (`solve_ig_human_challenge.py`, `test_tiktok_follow.py`, `inspect_tiktok_comments.py`, `post_reddit_comments.py`) quedan como deuda a retirar, no como herramientas.

> Nota sobre las cifras de este capítulo (lotes de prueba de 200-500, umbral de 65% de deslizamiento, "+300% de finalización", "x10 de alcance por share"): son heurísticas de la comunidad de creadores, no cifras publicadas por las plataformas. Ni TikTok ni Meta documentan sus pesos algorítmicos. Úsense como dirección cualitativa (hook temprano, video corto, optimizar para shares y saves), no como números a reportar.

### 5. TikTok & Instagram SEO
El buscador de TikTok se ha convertido en el motor de búsqueda de la Generación Z y profesionales jóvenes:
- En cada caption incluir términos clave indexables: `como hablar en publico sin nervios`, `eliminar muletillas`, `comunicacion asertiva en el trabajo`, `filosofia estoica para lideres`.

---

## 5. Scripts de Automatización Disponibles

Todos los scripts se ejecutan desde la raíz con Python:

```bash
# Publicar Día en TikTok (del 1 al 20)
py automation/publish_tiktok_day.py <DIA>

# Publicar Día en Instagram Reels (del 1 al 20)
py automation/publish_ig_day.py <DIA>

# Auditar métricas de TikTok Creator Center
py automation/audit_tiktok.py

# Comprobar estado de dominio en Resend
py automation/check_resend_stoicom_domain.py
```

**Scripts bloqueados — no ejecutar sin resolver antes los riesgos de §3.C:**

```bash
py automation/send_curated_founders.py   # usa el dominio transaccional; sin link de baja; direcciones inferidas
py automation/filter_and_find_clients.py # produce placeholders y direcciones de Sentry, no leads
py automation/build_100_leads.py         # misma base de scraping no validada
```

### Deuda técnica pendiente

- [ ] Separar dominio de outreach del dominio transaccional (`notifications.stoicom.app`).
- [ ] Webhook de Resend para `email.bounced` y `email.complained` → sin esto no hay medición de entregabilidad.
- [ ] Enlace de baja + header `List-Unsubscribe` en toda plantilla de outreach.
- [ ] Corregir `send_curated_founders.py:223`: un `200` es *aceptado*, no *entregado*. El log miente.
- [ ] Retirar scripts de automatización de engagement y de captchas.
- [ ] Revisar cumplimiento de Ley 1581/2012 con asesoría legal antes de reanudar outreach por correo.
