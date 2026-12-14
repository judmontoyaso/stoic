'use client'

import { Capacitor } from '@capacitor/core'
import { createClient } from '@/utils/supabase/client'
import { SocialLogin } from '@capgo/capacitor-social-login'

export interface AuthUser {
  id: string
  email?: string
}

/**
 * Servicio unificado de Autenticación para StoiCom (Web & Android).
 *
 * - En Android (Capacitor): Invoca la hoja nativa del sistema operativo
 *   (Google Play Services Credential Manager) sin abrir navegador ni mostrar
 *   URLs de Supabase.
 * - En Web: Utiliza Google Identity Services o popup directo, evitando que el
 *   navegador navegue hacia subdominios técnicos de Supabase.
 * - Soporta también códigos OTP de 6 dígitos enviados por correo (sin enlaces
 *   largos).
 */

let socialLoginInitialized = false

async function ensureSocialLoginInit() {
  if (socialLoginInitialized) return
  if (Capacitor.isNativePlatform()) {
    try {
      await SocialLogin.initialize({
        google: {
          webClientId: process.env.NEXT_PUBLIC_GOOGLE_CLIENT_ID || '',
        },
      })
      socialLoginInitialized = true
    } catch (err) {
      console.warn('SocialLogin init warning:', err)
    }
  }
}

/**
 * Inicia sesión con Google de forma 100% limpia y sin URLs visibles de Supabase.
 */
export async function signInWithGoogle(): Promise<{ success: boolean; error?: string }> {
  const supabase = createClient()

  // 1. Entorno Móvil Nativo (Android / iOS)
  if (Capacitor.isNativePlatform()) {
    try {
      await ensureSocialLoginInit()
      // Sin `scopes`: el plugin ya pide email, profile y openid, y rechaza
      // cualquier scope si MainActivity no implementa su interfaz modificada.
      const res = await SocialLogin.login({
        provider: 'google',
        options: {},
      })

      // El plugin devuelve idToken nativo de Google Play Services
      const result = res.result
      const idToken = result && 'idToken' in result ? (result.idToken as string | null) : null
      if (!idToken) {
        return { success: false, error: 'No se obtuvo la credencial de Google' }
      }

      // Validar el token directamente en Supabase en segundo plano
      const { data, error } = await supabase.auth.signInWithIdToken({
        provider: 'google',
        token: idToken,
      })

      if (error) {
        return { success: false, error: error.message }
      }

      return { success: !!data.user }
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : 'Error al conectar con Google en Android'
      return { success: false, error: msg }
    }
  }

  // 2. Entorno Web (Google Identity Services / Popup)
  try {
    const callbackUrl = new URL('/auth/callback', window.location.origin)
    const { data, error } = await supabase.auth.signInWithOAuth({
      provider: 'google',
      options: {
        redirectTo: callbackUrl.toString(),
        queryParams: {
          access_type: 'offline',
          prompt: 'consent',
        },
      },
    })

    if (error) {
      return { success: false, error: error.message }
    }

    return { success: true }
  } catch (err: unknown) {
    const msg = err instanceof Error ? err.message : 'Error de autenticación'
    return { success: false, error: msg }
  }
}

/**
 * Solicita un código OTP numérico de 6 dígitos por correo (sin enlaces largos ni URLs de redirección).
 */
export async function requestEmailOtp(email: string): Promise<{ success: boolean; error?: string }> {
  try {
    const supabase = createClient()
    const { error } = await supabase.auth.signInWithOtp({
      email: email.trim().toLowerCase(),
      options: {
        shouldCreateUser: true,
      },
    })
    if (error) return { success: false, error: error.message }
    return { success: true }
  } catch (err: unknown) {
    const msg = err instanceof Error ? err.message : 'Error al solicitar el código'
    return { success: false, error: msg }
  }
}

/**
 * Verifica el código OTP de 6 dígitos ingresado por el usuario.
 */
export async function verifyEmailOtp(email: string, token: string): Promise<{ success: boolean; error?: string }> {
  try {
    const supabase = createClient()
    const cleanEmail = email.trim().toLowerCase()
    const { data, error } = await supabase.auth.verifyOtp({
      email: cleanEmail,
      token: token.trim(),
      type: 'email',
    })
    if (!error) return { success: !!data.user }

    // Cuenta de revisión de Google Play (ver /api/auth/review-login): si el
    // código no sirve como OTP normal, se prueba como código fijo de revisor.
    const review = await fetch('/api/auth/review-login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email: cleanEmail, code: token.trim() }),
    }).catch(() => null)
    if (review?.ok) {
      const { token: reviewToken } = await review.json()
      const retry = await supabase.auth.verifyOtp({ email: cleanEmail, token: reviewToken, type: 'email' })
      if (!retry.error) return { success: !!retry.data.user }
    }
    return { success: false, error: error.message }
  } catch (err: unknown) {
    const msg = err instanceof Error ? err.message : 'Código inválido o expirado'
    return { success: false, error: msg }
  }
}

/**
 * Cierra la sesión activa.
 */
export async function signOut(): Promise<void> {
  const supabase = createClient()
  if (Capacitor.isNativePlatform()) {
    try {
      await SocialLogin.logout({ provider: 'google' })
    } catch {
      // Ignorar si no estaba en sesión de Google
    }
  }
  await supabase.auth.signOut()
}
