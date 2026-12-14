# StoiCom en Google Play — checklist de publicación

Rama: `feat/android-play-release`. La app Android carga `https://stoicom.app`, así que
**los cambios web solo llegan a la app cuando se despliegan en Vercel**.

## Ya hecho en código
- [x] Dentro de la app solo se cobra con Google Play (RevenueCat). Mercado Pago y Lemon Squeezy siguen en la web.
- [x] El paywall muestra el precio local de Play y espera la aprobación del webhook antes de entrar.
- [x] Eliminación de cuenta: Ajustes → Eliminar mi cuenta, y la URL web `https://stoicom.app/eliminar-cuenta`.
- [x] Recordatorios diarios con notificaciones locales (mañana y noche, a las horas de Preferencias).
- [x] Scripts de firma y build: `scripts/android-keystore.ps1` y `scripts/android-release.ps1`.

## 1. En este PC
- [x] Instalar JDK 21 (Capacitor 8 lo exige): `winget install EclipseAdoptium.Temurin.21.JDK`.
- [x] `.\scripts\android-keystore.ps1`: crea la llave de subida. **Guarda el .jks y la contraseña fuera del PC.**
- [x] `.\scripts\android-release.ps1` genera `android\app\build\outputs\bundle\release\app-release.aab`.
- [x] Probado en emulador (Pixel 7, Android 16): abre directo en el login, barra de estado legible, `/eliminar-cuenta` sin navegación de la app.
- [ ] Probar en un teléfono real: login con Google, paywall, recordatorios y eliminar una cuenta de prueba.

## 2. Vercel (web)
- [ ] Revisar **Settings → Git → Production Branch**. Ojo: el último despliegue a producción es del 19 de octubre (5bfb910); los commits posteriores de `main` salieron como *Preview*, por eso stoicom.app todavía muestra $199.000 / $59 y la landing con pagos externos dentro de la app.
- [ ] Fusionar el PR a `main` y confirmar que el despliegue sale como **Production** (o promoverlo con "Promote to Production").
- [ ] Variables: `NEXT_PUBLIC_REVENUECAT_GOOGLE_API_KEY` y `REVENUECAT_WEBHOOK_SECRET`.

## 3. Google Play Console
- [ ] Crear la cuenta de desarrollador (USD 25, pago único) y verificar identidad.
- [ ] Crear la app `app.stoicom.android` y activar **Play App Signing**.
- [ ] Ficha: icono 512×512, gráfico destacado 1024×500, mínimo 2 capturas de teléfono, descripción corta y larga.
- [ ] Política de privacidad: `https://stoicom.app/privacy`.
- [ ] Seguridad de los datos: correo, nombre, audio (diario por voz), contenido del usuario y compras. URL de eliminación: `https://stoicom.app/eliminar-cuenta`.
- [ ] Clasificación de contenido, público objetivo (18+) y declaración de anuncios (sin anuncios).
- [ ] Acceso para revisión: cuenta de prueba aprobada o código de invitación, en "Acceso a la app".
- [ ] Suscripciones: `annual` (con prueba gratis de 7 días) y `monthly`, con precios en COP y USD.
- [ ] Licencias de prueba: añadir tu correo para comprar sin cobro real.
- [ ] Prueba cerrada: subir el AAB y añadir testers. Las cuentas personales nuevas suelen necesitar 12 testers activos durante 14 días antes de pasar a producción; confírmalo en tu consola.

## 4. RevenueCat
- [ ] Conectar la app de Play (cuenta de servicio de Google Cloud con acceso a Play Console).
- [ ] Importar los productos `annual` y `monthly` y asignarlos al entitlement `stoicom_premium`.
- [ ] Crear el offering `default` con paquetes `$rc_annual` y `$rc_monthly`.
- [ ] Webhook: `https://stoicom.app/api/webhooks/revenuecat`, con el header `Authorization: Bearer <REVENUECAT_WEBHOOK_SECRET>`.

## Pendientes conocidos
- El modal anuncia "7 días gratis"; solo será cierto si la prueba se configura en el producto anual de Play.
- Sin conexión la app solo muestra la pantalla de reintento (carga `stoicom.app`).
- `tests/e2e/modernization.test.ts` tiene 14 errores de tipos previos a estos cambios.
