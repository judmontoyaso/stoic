import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'
import { createServerClient } from '@supabase/ssr'
import { readAccess, canUseProgram } from '@/lib/access'

// Detecta si la petición proviene de la app móvil Android / Capacitor
function isMobileRequest(request: NextRequest): boolean {
  const ua = request.headers.get('user-agent') || ''
  return (
    ua.includes('StoiComApp') ||
    ua.includes('Capacitor') ||
    request.headers.get('x-requested-with') === 'app.stoicom.android'
  )
}

// Rutas que no requieren sesión
function isPublicPath(pathname: string): boolean {
  return (
    // Archivos estáticos de /public (iconos PWA, imágenes, fuentes): siempre
    // públicos. El verificador de instalación de PWA pide los iconos SIN
    // sesión; si el proxy los rebota a /login, la app deja de ser instalable
    // (bug: icon-192/512.png redirigían y no salía la opción de instalar).
    /\.(png|jpg|jpeg|gif|svg|webp|ico|woff2?|mp4|webm|mp3|wav|ogg|m4a)$/i.test(pathname) ||
    pathname.startsWith('/_next') ||
    pathname.startsWith('/api/cron') ||      // manejan su propio token
    pathname.startsWith('/auth/') ||         // callback OAuth + verificación de código
    pathname.startsWith('/api/auth/verify-code') ||
    pathname === '/api/auth/review-login' || // revisores de Google Play (desactivada sin sus variables)
    pathname.startsWith('/api/leads/') ||        // captación pública (landing)
    pathname === '/api/becas' ||                 // aplicaciones a becas (público)
    pathname.startsWith('/api/checkout/') ||     // crea la preferencia de pago (valida sesión dentro)
    pathname.startsWith('/api/webhooks/') ||     // firmas propias (Lemon Squeezy, RevenueCat)
    pathname.startsWith('/icons/') ||
    pathname === '/login' ||
    pathname === '/landing' ||
    pathname === '/becas' ||
    pathname === '/renovar' ||               // destino de los vencidos: renovar o exportar
    pathname === '/api/export/journal' ||    // descarga del diario (valida sesión dentro)
    pathname === '/suscripcion' ||
    pathname === '/eliminar-cuenta' ||       // exigida por Google Play: sin sesión explica cómo pedirla
    pathname === '/api/account/delete' ||    // valida sesión dentro (sin aprobar o vencido también puede borrarse)
    pathname === '/terms' ||
    pathname === '/privacy' ||
    pathname === '/reembolsos' ||
    pathname === '/favicon.ico' ||
    pathname === '/favicon.png' ||
    pathname === '/sculpture.png' ||
    pathname === '/manifest.json' ||
    pathname === '/robots.txt' ||
    pathname === '/sitemap.xml' ||
    pathname === '/sw.js'
  )
}

// NextResponse.redirect crea una respuesta nueva. Sin copiarle las cookies
// que getUser() acaba de renovar, el navegador se queda con un refresh token
// ya usado. En Android pasa en cada arranque, porque la app entra por `/`.
function redirectWithCookies(path: string, request: NextRequest, from: NextResponse) {
  const redirect = NextResponse.redirect(new URL(path, request.url))
  from.cookies.getAll().forEach((cookie) => redirect.cookies.set(cookie))
  return redirect
}

export async function proxy(request: NextRequest) {
  const { pathname } = request.nextUrl
  const requestHeaders = new Headers(request.headers)
  requestHeaders.set('x-pathname', pathname)

  const response = NextResponse.next({
    request: { headers: requestHeaders },
  })

  const isMobile = isMobileRequest(request)

  // En la app móvil no existe la landing web: si entra a /landing se redirige según sesión
  if (isMobile && pathname === '/landing') {
    // Saltamos el atajo de isPublicPath para forzar el flujo login/today
  } else if (isPublicPath(pathname)) {
    return response
  }

  // Sesión Supabase (Google OAuth / OTP). getUser() valida el token y
  // refresca las cookies si es necesario.
  const supabase = createServerClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY!,
    {
      cookies: {
        getAll() {
          return request.cookies.getAll()
        },
        setAll(cookiesToSet) {
          cookiesToSet.forEach(({ name, value, options }) =>
            response.cookies.set(name, value, options)
          )
        },
      },
    }
  )

  const { data: { user } } = await supabase.auth.getUser()
  if (user) {
    // Logueado con Google pero sin aprobar: debe presentar el código una vez
    if (user.app_metadata?.stoicom_approved !== true) {
      return redirectWithCookies('/auth/verify', request, response)
    }
    // Aprobado pero con la vigencia vencida: el programa deja de abrirse.
    // Durante los 30 días de gracia /renovar todavía le deja descargar su
    // diario; pasada la gracia el contenido ya no existe, pero puede
    // volver a comprar desde la misma página.
    if (!canUseProgram(readAccess(user.app_metadata))) {
      return redirectWithCookies('/renovar', request, response)
    }
    // Si ya está autenticado y visita la raíz o la landing (en móvil), enviarlo al día activo
    if (pathname === '/' || (isMobile && pathname === '/landing')) {
      return redirectWithCookies('/today', request, response)
    }
    return response
  }

  // Visitante sin sesión:
  // - En la app móvil Android: va DIRECTO a /login (no tiene sentido mostrar una landing de ventas web dentro de la app instalada)
  // - En Web de escritorio: la raíz lleva a /landing y el resto a /login
  const destination = isMobile || pathname !== '/' ? '/login' : '/landing'
  // Con sesión inválida Supabase borra sus cookies: el borrado también viaja
  return redirectWithCookies(destination, request, response)
}

// Configuración de las rutas a interceptar
export const config = {
  matcher: ['/((?!_next/static|_next/image|favicon.ico|sculpture.png|icons/).*)'],
}
