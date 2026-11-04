// Precios oficiales de StoiCom (Matrícula Anual y Mensual): UNA sola fuente de verdad.
//
// Centraliza el valor oficial del programa integral:
//   · Anual (Recomendado): $89.000 COP / $25 USD (o $24.99) con 7 días de prueba gratis
//   · Mensual: $18.900 COP / $5 USD (o $4.99)
// Los números y formatos se mantienen 100% alineados entre pasarelas, web y móvil.

export const PROGRAM_PRICE = {
  cop: 89000,
  usd: 25,
} as const

export const ORIGINAL_PROGRAM_PRICE = {
  cop: 149000,
  usd: 40,
} as const

export const MONTHLY_PRICE = {
  cop: 18900,
  usd: 5,
} as const

/** Alias retrocompatible para integraciones internas */
export const FOUNDER_PRICE = PROGRAM_PRICE

/** "$89.000" — formato colombiano, con punto de miles. */
export const copLabel = `$${PROGRAM_PRICE.cop.toLocaleString('es-CO')}`
/** "$25" — precio internacional en USD */
export const usdLabel = `$${PROGRAM_PRICE.usd}`

/** "$149.000" — precio original de referencia */
export const copOriginalLabel = `$${ORIGINAL_PROGRAM_PRICE.cop.toLocaleString('es-CO')}`
/** "$40" — precio original en USD */
export const usdOriginalLabel = `$${ORIGINAL_PROGRAM_PRICE.usd}`

/** "$18.900" — formato mensual COP */
export const copMonthlyLabel = `$${MONTHLY_PRICE.cop.toLocaleString('es-CO')}`
/** "$5" — precio mensual en USD */
export const usdMonthlyLabel = `$${MONTHLY_PRICE.usd}`
