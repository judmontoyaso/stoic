'use client'

import { useEffect, useState } from 'react'
import { Capacitor } from '@capacitor/core'

/**
 * true dentro de la app Android (Capacitor). Arranca en false y se resuelve
 * después del montaje: en el servidor no hay Capacitor, y leerlo durante el
 * render rompería la hidratación.
 *
 * Google Play exige su propio cobro para contenido digital: dentro de la app
 * no se muestran Mercado Pago ni Lemon Squeezy, solo el paywall de Play.
 */
export function useIsNativeApp(): boolean {
  const [isNative, setIsNative] = useState(false)
  useEffect(() => {
    setIsNative(Capacitor.isNativePlatform())
  }, [])
  return isNative
}
