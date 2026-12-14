'use client'

import { useSyncExternalStore } from 'react'
import { Capacitor } from '@capacitor/core'

const noopSubscribe = () => () => {}

/**
 * true dentro de la app Android (Capacitor). En el servidor (y durante la
 * hidratación) vale false, así el HTML del servidor y el del cliente
 * coinciden; después se resuelve con el valor real.
 *
 * Google Play exige su propio cobro para contenido digital: dentro de la app
 * no se muestran Mercado Pago ni Lemon Squeezy, solo el paywall de Play.
 */
export function useIsNativeApp(): boolean {
  return useSyncExternalStore(
    noopSubscribe,
    () => Capacitor.isNativePlatform(),
    () => false
  )
}
