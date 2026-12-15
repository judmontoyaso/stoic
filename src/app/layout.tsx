import type { Metadata, Viewport } from "next"
import { Inter, Cinzel } from "next/font/google"
import "./globals.css"
import Sidebar from "@/components/Sidebar"
import MobileTabBar from "@/components/MobileTabBar"
import PageTransition from "@/components/PageTransition"
import RegisterSW from "@/components/RegisterSW"
import { NativeRemindersSync } from "@/components/NativeReminders"
import TikTokPixel from "@/components/TikTokPixel"
import { TIKTOK_PIXEL_ID } from "@/lib/tiktok-pixel"
import { Toaster } from "react-hot-toast"

import { headers } from "next/headers"

const inter = Inter({
  subsets: ["latin"],
  variable: "--font-inter",
  display: "swap",
})

const cinzel = Cinzel({
  subsets: ["latin"],
  variable: "--font-cinzel",
  display: "swap",
})

export const metadata: Metadata = {
  metadataBase: new URL(process.env.APP_URL || 'https://stoicom.app'),
  // Título por defecto: lo hereda toda página que no defina el suyo
  // (/login, /today, /journal…). Decía "StoiComunicación", el nombre
  // viejo de la marca, y era lo primero que veía cualquiera que entrara
  // a la app. Sin `template`: las páginas que ya traen "· StoiCom" en su
  // título lo repetirían.
  title: "StoiCom · Entrenamiento estoico de comunicación",
  description: "Entrena tus habilidades de comunicación y forma hábitos estoicos para liderar y conectar mejor. App instalable (PWA) con base de datos sincronizada.",
  manifest: "/manifest.json",
  appleWebApp: {
    capable: true,
    statusBarStyle: "black-translucent",
    title: "StoiCom",
  },
  icons: {
    icon: [
      { url: "/icon.svg", type: "image/svg+xml" },
      { url: "/favicon.png", sizes: "32x32", type: "image/png" },
    ],
    apple: "/apple-touch-icon.png",
  }
}

export const viewport: Viewport = {
  themeColor: "#c9a84c",
  width: "device-width",
  initialScale: 1,
  maximumScale: 1,
  viewportFit: "cover"
}

export default async function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode
}>) {
  const headersList = await headers()
  const pathname = headersList.get('x-pathname') || ''
  // Dentro de la app Android no se carga el Pixel de TikTok: la app declara
  // en Google Play que no comparte datos con terceros (ver /privacy).
  const isNativeApp = (headersList.get('user-agent') || '').includes('StoiComApp')

  // Pantallas públicas / sin sesión que NUNCA deben mostrar sidebar ni tabbar
  const isPublicPage =
    pathname === '/login' ||
    pathname === '/landing' ||
    pathname === '/welcome' ||
    pathname === '/renovar' ||
    pathname === '/becas' ||
    pathname === '/suscripcion' ||
    pathname === '/terms' ||
    pathname === '/privacy' ||
    pathname === '/reembolsos' ||
    pathname === '/eliminar-cuenta' ||
    pathname.startsWith('/auth/')

  return (
    <html lang="es" className="scroll-smooth">
      <head>
        <script
          dangerouslySetInnerHTML={{
            __html: `
              (function() {
                const saved = localStorage.getItem('theme');
                const systemDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
                const isDark = saved === 'dark' || (!saved && systemDark);
                if (isDark) {
                  document.documentElement.classList.add('dark');
                } else {
                  document.documentElement.classList.remove('dark');
                }
              })()
            `,
          }}
        />
        {!isNativeApp && (
          <script
            dangerouslySetInnerHTML={{
              __html: `!function (w, d, t) { w.TiktokAnalyticsObject=t;var ttq=w[t]=w[t]||[];ttq.methods=["page","track","identify","instances","debug","on","off","once","ready","alias","group","enableCookie","disableCookie","holdConsent","revokeConsent","grantConsent"],ttq.setAndDefer=function(t,e){t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}};for(var i=0;i<ttq.methods.length;i++)ttq.setAndDefer(ttq,ttq.methods[i]);ttq.instance=function(t){for( var e=ttq._i[t]||[],n=0;n<ttq.methods.length;n++)ttq.setAndDefer(e,ttq.methods[n]);return e},ttq.load=function(e,n){var r="https://analytics.tiktok.com/i18n/pixel/events.js",o=n&&n.partner;ttq._i=ttq._i||{},ttq._i[e]=[],ttq._i[e]._u=r,ttq._t=ttq._t||{},ttq._t[e]=+new Date,ttq._o=ttq._o||{},ttq._o[e]=n||{};n=document.createElement("script") ;n.type="text/javascript",n.async=!0,n.src=r+"?sdkid="+e+"&lib="+t;e=document.getElementsByTagName("script")[0];e.parentNode.insertBefore(n,e)}; ttq.load('${TIKTOK_PIXEL_ID}'); ttq.page(); }(window, document, 'ttq');`,
            }}
          />
        )}
      </head>
      <body className={`${inter.variable} ${cinzel.variable} antialiased bg-[var(--background)] text-[var(--foreground)] flex flex-col md:flex-row min-h-screen transition-colors duration-200`}>
        {!isNativeApp && <TikTokPixel />}
        <RegisterSW />
        <NativeRemindersSync />
        <Toaster 
          position="top-right"
          toastOptions={{
            duration: 4000,
            style: {
              background: 'var(--card-bg)',
              color: 'var(--foreground)',
              border: '1px solid var(--border-color)',
              fontSize: '14px',
              fontFamily: 'var(--font-inter), sans-serif'
            },
          }}
        />
        {!isPublicPage && <Sidebar />}
        <main
          className={`flex-1 overflow-y-auto h-screen md:h-auto ${isPublicPage ? '' : 'pb-[calc(4.5rem+env(safe-area-inset-bottom))] md:pb-0'}`}
        >
          <PageTransition>{children}</PageTransition>
        </main>
        {!isPublicPage && <MobileTabBar />}
      </body>
    </html>
  )
}
