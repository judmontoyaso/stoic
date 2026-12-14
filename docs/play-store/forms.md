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
Hace falta una cuenta **aprobada y con acceso vigente**, porque sin ella la app se queda en el paywall.
Instrucciones para el revisor:
> Toca "Enviar código de 6 dígitos", escribe el correo de prueba y usa el código fijo que indicamos aquí.
> (Pendiente: crear la cuenta de prueba. El login por código manda un correo real, así que el revisor necesita
> una cuenta con contraseña o un código fijo. Ver "Pendientes".)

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

Datos **compartidos**: depende de la decisión sobre TikTok.
- **Si se quita TikTok de la app (recomendado):** *Ninguno*.
- **Si se deja como está:** declarar *Correo electrónico* (con hash), *Interacciones con la app* e *ID de dispositivo u otros IDs* como **compartidos con terceros** para **Publicidad o marketing**. Además hay que actualizar /privacy, que hoy dice "sin rastreadores de terceros". Esa contradicción puede causar el rechazo de la app.

## Suscripciones (Monetize → Subscriptions)

| ID del producto | Plan base | Periodo | Oferta | Precio de referencia |
|---|---|---|---|---|
| `annual` | `annual-base` | 1 año, renovación automática | Prueba gratis de 7 días (solo para nuevos) | COP 89.000 / USD 25 |
| `monthly` | `monthly-base` | 1 mes, renovación automática | — | COP 18.900 / USD 5 |

- En RevenueCat los productos deben llamarse igual que estos IDs, dentro del entitlement `stoicom_premium` y el offering `default`.
- En la web el anual es pago único sin renovación. En Play es suscripción con renovación automática. La ficha ya lo dice así.

## Pendientes
1. **TikTok en la app:** decidir si se quita. Esto cambia la sección de seguridad de los datos.
2. **Cuenta para revisores:** crear un usuario de prueba con acceso vigente y una forma de entrar que no dependa de un correo real.
3. **Capturas del teléfono:** mínimo 2 y recomendado 4 a 8. Hacen falta pantallas con sesión iniciada (Hoy, Diario, Calendario, Programa), así que dependen del punto 2.
4. **Ícono de la marca:** confirmar de dónde salió `public/icon-512.png`. Parece un ícono de banco de íconos (estilo Flaticon), y sus licencias gratis no permiten usarlo como logo de una app. Si es de ahí, conviene comprar la licencia o hacer uno propio.
