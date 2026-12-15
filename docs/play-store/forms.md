# Respuestas para los formularios de Play Console — StoiCom

Paquete: `app.stoicom.android` · Categoría: **Educación** (alternativa: Salud y bienestar)
Correo de contacto: ayuda@stoicom.app · Sitio: https://stoicom.app
Política de privacidad: https://stoicom.app/privacy

## Contenido de la app (Policy → App content)

| Formulario | Respuesta |
|---|---|
| Política de privacidad | https://stoicom.app/privacy |
| Anuncios | **No**, la app no muestra anuncios |
| Acceso a la app | **Toda o parte de la funcionalidad está restringida** → dar una cuenta de prueba (ver abajo) |
| Público objetivo | **18 años o más** (no apta ni dirigida a menores) |
| Apps de noticias | No |
| Apps de salud | No es una app de salud (no diagnostica ni trata) |
| Apps gubernamentales | No |
| Funciones financieras | No |
| Eliminación de cuenta | URL: https://stoicom.app/eliminar-cuenta · también dentro de la app (Ajustes → Eliminar mi cuenta) |

### Acceso a la app (para los revisores de Google)
Cuenta: **revisor@stoicom.app**, ya creada en producción con acceso hasta el 31-12-2027.
El código fijo está en `REVIEW_LOGIN_CODE`: en `.env.local`, que no se sube a git, y en Vercel. **No lo pongas en el repo.**
Texto para Play Console → Acceso a la app → Agregar instrucciones:
> 1. En la pantalla de inicio, escribe revisor@stoicom.app en "Recibir código de acceso" y toca "Enviar código de 6 dígitos".
> 2. Escribe el código <CÓDIGO> y confirma. No hace falta abrir ningún correo.
> 3. La cuenta tiene acceso completo, así que no aparece el paywall.

## Clasificación de contenido (cuestionario IARC)
- Categoría: **Referencia, noticias o educación**.
- Violencia, sexo, lenguaje soez, drogas, juegos de azar: **No** a todo.
- ¿Los usuarios interactúan o comparten contenido entre sí? **No**. El diario es privado.
- ¿Comparte la ubicación del usuario? **No**.
- ¿Permite compras digitales? **Sí** (suscripciones).
- Resultado esperado: **Para todos / 3+** en la mayoría de regiones. El público objetivo sigue siendo 18+.

## Seguridad de los datos (Data safety)

Preguntas generales:
- ¿Recopila o comparte datos de los tipos requeridos? **Sí**
- ¿Los datos están cifrados en tránsito? **Sí** (HTTPS)
- ¿El usuario puede pedir que se borren sus datos? **Sí** → https://stoicom.app/eliminar-cuenta

Datos **recopilados** (ninguno se vende; los proveedores que actúan por cuenta nuestra —Supabase, Vercel, Resend, DeepSeek, Deepgram, RevenueCat— no cuentan como "compartir" según la definición de Google):

| Tipo de dato | ¿Obligatorio? | Propósitos |
|---|---|---|
| Información personal → **Correo electrónico** | Obligatorio | Funcionalidad de la app, Administración de la cuenta, Comunicaciones del desarrollador |
| Información personal → **Nombre** | Obligatorio (viene de Google) | Administración de la cuenta, Personalización |
| Información financiera → **Historial de compras** | Obligatorio para suscriptores | Funcionalidad de la app, Administración de la cuenta |
| Audio → **Grabaciones de voz** | **Opcional** · procesado de forma efímera (no se guarda) | Funcionalidad de la app |
| Actividad en la app → **Interacciones con la app** | Obligatorio | Estadísticas, Funcionalidad de la app |
| Actividad en la app → **Otro contenido generado por el usuario** (diario, ánimo) | Obligatorio | Funcionalidad de la app, Personalización |
| Identificadores → **ID de usuario** | Obligatorio | Funcionalidad de la app, Administración de la cuenta |

Datos **compartidos**: **Ninguno**. La app no carga el Pixel de TikTok y las compras de Google Play no se reportan a TikTok. El Pixel solo existe en el sitio web y /privacy lo explica en la sección 6.

## Suscripciones (Monetize → Subscriptions)

| ID del producto | Plan base | Periodo | Oferta | Precio de referencia |
|---|---|---|---|---|
| `annual` | `annual-base` | 1 año, renovación automática | Prueba gratis de 7 días (solo para nuevos) | COP 89.000 / USD 25 |
| `monthly` | `monthly-base` | 1 mes, renovación automática | — | COP 18.900 / USD 5 |

- En RevenueCat los productos deben llamarse igual que estos IDs, dentro del entitlement `stoicom_premium` y el offering `default`.
- En la web el anual es pago único sin renovación. En Play es suscripción con renovación automática. La ficha ya lo dice así.

## Pendientes
1. **Capturas del teléfono:** mínimo 2 y recomendado 4 a 8, tomadas con la cuenta de revisor.
2. **Ícono de la marca:** confirmar de dónde salió `public/icon-512.png`. Parece de un banco de íconos tipo Flaticon, y sus licencias gratis no permiten usarlo como logo.
