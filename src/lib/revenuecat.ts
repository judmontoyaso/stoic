'use client'

import { Capacitor } from '@capacitor/core'
import {
  Purchases,
  type PurchasesOfferings,
  type PurchasesPackage,
  type CustomerInfo,
} from '@revenuecat/purchases-capacitor'
import { createClient } from '@/utils/supabase/client'
import { readAccess, canUseProgram } from '@/lib/access'

/**
 * Cliente de monetización para Google Play Store mediante RevenueCat.
 *
 * Configura los productos de suscripción para Android:
 * - 'annual_trial': Suscripción anual con 7 días de prueba gratis ($24.99 USD / $89.000 COP)
 * - 'monthly': Suscripción mensual ($4.99 USD / $18.900 COP)
 *
 * El SDK valida los recibos directamente con Google Play Console y emite
 * webhooks a /api/webhooks/revenuecat para sincronizar el acceso en Supabase.
 */

export const ENTITLEMENT_ID = 'stoicom_premium'

/**
 * Configura RevenueCat con el id de Supabase como appUserID. Sin sesión no se
 * configura: una compra a nombre de un $RCAnonymousID no le daría acceso a
 * nadie, porque el webhook solo aprueba UUIDs de Supabase.
 */
export async function initRevenueCat(): Promise<boolean> {
  if (!Capacitor.isNativePlatform()) {
    return false
  }

  const apiKey = process.env.NEXT_PUBLIC_REVENUECAT_GOOGLE_API_KEY
  if (!apiKey) {
    console.error('Falta NEXT_PUBLIC_REVENUECAT_GOOGLE_API_KEY')
    return false
  }

  const { data } = await createClient().auth.getUser()
  const userId = data.user?.id
  if (!userId) return false

  try {
    // El SDK nativo sobrevive a las recargas del WebView: se pregunta a él,
    // no a una variable de este módulo.
    const { isConfigured } = await Purchases.isConfigured()
    if (!isConfigured) {
      await Purchases.configure({ apiKey, appUserID: userId })
    } else {
      const { appUserID } = await Purchases.getAppUserID()
      if (appUserID !== userId) {
        await Purchases.logIn({ appUserID: userId })
      }
    }
    return true
  } catch (err) {
    console.error('Error al inicializar RevenueCat:', err)
    return false
  }
}

/**
 * Obtiene las ofertas y paquetes de suscripción activos en Google Play.
 */
export async function getSubscriptionOfferings(): Promise<PurchasesOfferings | null> {
  if (!Capacitor.isNativePlatform()) return null
  try {
    if (!(await initRevenueCat())) return null
    const offerings = await Purchases.getOfferings()
    return offerings
  } catch (err) {
    console.error('Error al obtener paquetes de Google Play:', err)
    return null
  }
}

/**
 * Ejecuta la compra con Google Play Billing (1-Tap Google Pay).
 */
export async function purchaseSubscription(
  pkg: PurchasesPackage
): Promise<{ success: boolean; customerInfo?: CustomerInfo; error?: string }> {
  if (!Capacitor.isNativePlatform()) {
    return { success: false, error: 'Solo disponible en la aplicación móvil Android' }
  }

  if (!(await initRevenueCat())) {
    return { success: false, error: 'Inicia sesión para suscribirte' }
  }

  try {
    const { customerInfo } = await Purchases.purchasePackage({ aPackage: pkg })
    const isPremium = typeof customerInfo.entitlements.active[ENTITLEMENT_ID] !== 'undefined'
    return { success: isPremium, customerInfo }
  } catch (err: unknown) {
    const error = err as { userCancelled?: boolean; message?: string }
    if (error.userCancelled) {
      return { success: false, error: 'Compra cancelada por el usuario' }
    }
    return { success: false, error: error.message || 'Error en la pasarela de Google Play' }
  }
}

/**
 * Restaura las compras anteriores en caso de reinstalación del dispositivo.
 */
export async function restoreGooglePurchases(): Promise<{ success: boolean; isPremium: boolean }> {
  if (!Capacitor.isNativePlatform()) return { success: false, isPremium: false }
  if (!(await initRevenueCat())) return { success: false, isPremium: false }
  try {
    const { customerInfo } = await Purchases.restorePurchases()
    const isPremium = typeof customerInfo.entitlements.active[ENTITLEMENT_ID] !== 'undefined'
    return { success: true, isPremium }
  } catch (err) {
    console.error('Error al restaurar compras:', err)
    return { success: false, isPremium: false }
  }
}

/**
 * Espera a que el webhook de RevenueCat apruebe al usuario en Supabase.
 *
 * La compra se confirma en el teléfono al instante, pero el acceso vive en
 * app_metadata, que llega dentro del JWT: hasta refrescar la sesión, el proxy
 * seguiría viendo al usuario sin aprobar y lo devolvería al paywall.
 */
export async function waitForAccessApproval(timeoutMs = 20000): Promise<boolean> {
  const supabase = createClient()
  const deadline = Date.now() + timeoutMs
  while (Date.now() < deadline) {
    const { data } = await supabase.auth.refreshSession()
    const meta = data.user?.app_metadata
    // Aprobado Y vigente: un renovador ya tenía stoicom_approved, lo que
    // cambia es stoicom_expires_at
    if (meta?.stoicom_approved === true && canUseProgram(readAccess(meta))) return true
    await new Promise((r) => setTimeout(r, 2000))
  }
  return false
}

/**
 * Verifica si el usuario actual tiene la suscripción activa en RevenueCat.
 */
export async function checkHasActiveSubscription(): Promise<boolean> {
  if (!Capacitor.isNativePlatform()) return false
  if (!(await initRevenueCat())) return false
  try {
    const { customerInfo } = await Purchases.getCustomerInfo()
    return typeof customerInfo.entitlements.active[ENTITLEMENT_ID] !== 'undefined'
  } catch {
    return false
  }
}
