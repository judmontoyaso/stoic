import type { CapacitorConfig } from '@capacitor/cli'

const config: CapacitorConfig = {
  appId: 'app.stoicom.android',
  appName: 'StoiCom',
  // La app carga stoicom.app (server.url); native-shell solo trae la página
  // que se ve cuando stoicom.app no carga. Apuntar a public/ metía los videos
  // en el APK.
  webDir: 'native-shell',
  appendUserAgent: 'StoiComApp/1.0 (Android)',
  server: {
    url: 'https://stoicom.app',
    androidScheme: 'https',
    // Sin esto, sin conexión sale la página de error de Chrome. Ojo: también
    // aparece si una carga completa de página responde 4xx/5xx.
    errorPath: 'index.html',
    // Capacitor le da el puente nativo (SocialLogin, Purchases...) a cada
    // origen de esta lista, así que solo van dominios propios. Lo demás,
    // Mercado Pago o Lemon Squeezy incluidos, se abre en el navegador. El
    // OAuth de Google no hace falta aquí: en la app va por el login nativo.
    allowNavigation: ['stoicom.app', 'www.stoicom.app'],
  },
  plugins: {
    SplashScreen: {
      launchShowDuration: 1800,
      launchAutoHide: true,
      backgroundColor: '#0a0a0f',
      androidSplashResourceName: 'splash',
      showSpinner: false,
    },
    StatusBar: {
      style: 'DARK',
      backgroundColor: '#0a0a0f',
    },
    // En Android 15+ (edge-to-edge) las barras las maneja SystemBars de
    // Capacitor 8. Con DEFAULT sigue el tema del teléfono: en modo claro
    // ponía íconos oscuros sobre el fondo oscuro y la hora no se veía.
    SystemBars: {
      style: 'DARK',
    },
    LocalNotifications: {
      // Recordatorios diarios (src/lib/native-reminders.ts)
      smallIcon: 'ic_stat_stoicom',
      iconColor: '#c9a84c',
    },
    SocialLogin: {
      // Solo Google: los demás proveedores no se empaquetan (Facebook mete su SDK)
      providers: {
        google: true,
        facebook: false,
        apple: false,
        twitter: false,
      },
    },
  },
}

export default config
