import { NextResponse } from 'next/server'
import crypto from 'node:crypto'
import { createClient as createSupabaseAdmin } from '@supabase/supabase-js'
import { recordPayment } from '@/lib/payments'
import { readAccess } from '@/lib/access'

/**
 * Webhook de RevenueCat para sincronizar compras de Google Play con Supabase.
 *
 * Configurar en RevenueCat → Integrations → Webhooks:
 *   URL:                  https://<app>/api/webhooks/revenuecat
 *   Authorization header: Bearer <REVENUECAT_WEBHOOK_SECRET> (mismo valor en Vercel)
 *
 * La app configura Purchases con appUserID = id de Supabase (src/lib/revenuecat.ts),
 * así que app_user_id llega como UUID. Cada compra o renovación actualiza
 * app_metadata (stoicom_approved, stoicom_expires_at) y queda en stoic.payments.
 * El acceso de Play vence por fecha, como el de la web: al pasar
 * stoicom_expires_at el usuario entra en gracia y luego va a /renovar.
 */

export const maxDuration = 30

interface RevenueCatEvent {
  id?: string
  type?: string
  app_user_id?: string
  aliases?: string[]
  transaction_id?: string | null
  product_id?: string
  period_type?: string // 'TRIAL' | 'INTRO' | 'NORMAL' | 'PROMOTIONAL'
  environment?: string // 'SANDBOX' | 'PRODUCTION'
  expiration_at_ms?: number | null
  price_in_purchased_currency?: number | null
  currency?: string | null
}

const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i
const GRANT_EVENTS = ['INITIAL_PURCHASE', 'RENEWAL', 'PRODUCT_CHANGE']

function isAuthorized(header: string | null, secret: string): boolean {
  const got = Buffer.from(header || '')
  const expected = Buffer.from(`Bearer ${secret}`)
  return got.length === expected.length && crypto.timingSafeEqual(got, expected)
}

export async function POST(request: Request) {
  const secret = process.env.REVENUECAT_WEBHOOK_SECRET
  if (!secret) {
    return NextResponse.json({ error: 'REVENUECAT_WEBHOOK_SECRET no configurado' }, { status: 500 })
  }
  if (!isAuthorized(request.headers.get('authorization'), secret)) {
    return NextResponse.json({ error: 'No autorizado' }, { status: 401 })
  }

  let body: { event?: RevenueCatEvent }
  try {
    body = await request.json()
  } catch {
    return NextResponse.json({ error: 'Payload JSON inválido' }, { status: 400 })
  }

  const event = body.event
  if (!event?.type) {
    return NextResponse.json({ message: 'Sin evento para procesar' }, { status: 200 })
  }

  const eventType = event.type
  if (!GRANT_EVENTS.includes(eventType) && eventType !== 'EXPIRATION') {
    return NextResponse.json({ ok: true, ignored: eventType })
  }

  // Si la compra se hizo antes de vincular la cuenta, el UUID viene en aliases
  const userId = [event.app_user_id, ...(event.aliases || [])].find(
    (id): id is string => typeof id === 'string' && UUID_RE.test(id)
  )
  if (!userId) {
    console.warn(`[RevenueCat] Evento ${eventType} sin usuario de Supabase (${event.app_user_id})`)
    return NextResponse.json({ ok: true, ignored: 'usuario anónimo' })
  }

  const url = process.env.NEXT_PUBLIC_SUPABASE_URL
  const serviceKey = process.env.SUPABASE_SERVICE_ROLE_KEY
  if (!url || !serviceKey) {
    return NextResponse.json({ error: 'Configuración de servidor incompleta' }, { status: 500 })
  }

  const admin = createSupabaseAdmin(url, serviceKey)

  try {
    const { data: userData, error: userErr } = await admin.auth.admin.getUserById(userId)
    if (userErr || !userData?.user) {
      console.error(`[RevenueCat] Usuario ${userId} no encontrado en Supabase:`, userErr)
      return NextResponse.json({ error: 'Usuario no encontrado' }, { status: 404 })
    }

    const user = userData.user
    const meta = user.app_metadata || {}
    const access = readAccess(meta)
    const playExpiry = event.expiration_at_ms ? new Date(event.expiration_at_ms) : null
    const fromPlay = typeof meta.stoicom_plan === 'string' && meta.stoicom_plan.startsWith('android_')

    if (eventType === 'EXPIRATION') {
      // Solo se toca un acceso que vino de Play: un vencimiento en Play no
      // puede quitarle a nadie la matrícula pagada por la web.
      if (fromPlay && access.state !== 'lifetime' && playExpiry) {
        await admin.auth.admin.updateUserById(userId, {
          app_metadata: { ...meta, stoicom_expires_at: playExpiry.toISOString() },
        })
      }
      return NextResponse.json({ ok: true, status: 'expired' })
    }

    if (!playExpiry) {
      // Toda suscripción trae vencimiento; sin él se daría acceso sin fecha (vitalicio)
      console.error(`[RevenueCat] ${eventType} sin expiration_at_ms para ${userId}`)
      return NextResponse.json({ ok: true, warning: 'sin vencimiento' })
    }

    const planName = event.product_id?.includes('month') ? 'android_monthly' : 'android_annual'

    // Vitalicios y aprobados sin fecha no se tocan; a los demás nunca se les
    // acorta una vigencia más larga (p. ej. una matrícula anual de la web).
    if (access.state !== 'lifetime') {
      const keepCurrent = access.expiresAt !== null && access.expiresAt > playExpiry
      const { error: updateErr } = await admin.auth.admin.updateUserById(userId, {
        app_metadata: {
          ...meta,
          stoicom_approved: true,
          ...(keepCurrent
            ? {}
            : { stoicom_expires_at: playExpiry.toISOString(), stoicom_plan: planName }),
        },
      })
      if (updateErr) {
        console.error('[RevenueCat] Error aprobando usuario:', updateErr)
        // 500: RevenueCat reintenta el webhook
        return NextResponse.json({ error: 'No se pudo aprobar al usuario' }, { status: 500 })
      }
    }

    // Las compras de prueba (licencias de test en Play) no cuentan como ingresos
    const paymentId = event.transaction_id || event.id
    if (event.environment !== 'SANDBOX' && paymentId) {
      const isTrial = event.period_type === 'TRIAL'
      await recordPayment({
        provider: 'googleplay',
        providerPaymentId: paymentId,
        userId,
        email: user.email ?? null,
        amount: isTrial ? 0 : (event.price_in_purchased_currency ?? null),
        currency: event.currency || 'USD',
        // Solo 'approved' cuenta como venta (y dispara el Purchase de TikTok)
        status: isTrial ? 'trial' : 'approved',
        plan: planName,
      })
    }

    console.log(`[RevenueCat] ${eventType} para ${userId}, vence ${playExpiry.toISOString()}`)
    return NextResponse.json({ ok: true, status: 'approved' })
  } catch (err: unknown) {
    console.error('[RevenueCat Webhook Error]:', err)
    return NextResponse.json({ error: 'Error procesando webhook' }, { status: 500 })
  }
}
