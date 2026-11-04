import type { CapacitorConfig } from '@capacitor/cli'

const config: CapacitorConfig = {
  appId: 'app.stoicom.android',
  appName: 'StoiCom',
  // La app carga stoicom.app (server.url); native-shell es solo la pantalla de
  // carga que Capacitor exige. Apuntar a public/ metía los videos en el APK.
  webDir: 'native-shell',
  appendUserAgent: 'StoiComApp/1.0 (Android)',
  server: {
    url: 'https://stoicom.app',
    androidScheme: 'https',
    allowNavigation: [
      'stoicom.app',
      '*.stoicom.app',
      '*.vercel.app',
      '*.supabase.co',
      '*.google.com',
      'accounts.google.com',
      '*.gstatic.com',
    ],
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
