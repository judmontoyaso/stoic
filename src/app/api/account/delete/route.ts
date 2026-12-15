import { NextResponse } from 'next/server'
import { createClient } from '@supabase/supabase-js'
import { createClient as createServerSupabase } from '@/utils/supabase/server'

// Eliminación de cuenta pedida por el propio usuario.
//
// Google Play la exige para cualquier app que permita crear cuentas: dentro
// de la app y en una URL web (/eliminar-cuenta). También cubre el derecho de
// supresión de la Ley 1581.
//
// Abierta en el proxy: un usuario sin aprobar o vencido también tiene que
// poder borrarse. La sesión se valida aquí dentro.
//
// Qué se borra y qué no:
//   · Contenido personal y la cuenta (auth.users). Las tablas con FK a
//     auth.users en CASCADE se van con ella; las de abajo se borran antes
//     de forma explícita por si alguna no tiene la FK.
//   · stoic.leads — su correo en la lista de la landing.
//   · stoic.payments y stoic.events se conservan con user_id = NULL
//     (FK ON DELETE SET NULL): contabilidad y métricas sin contenido suyo.
//
// Una suscripción de Google Play NO se cancela borrando la cuenta: se
// cancela en Play Store. La página lo advierte antes de confirmar.

const PERSONAL_TABLES = [
  'journal_entries',
  'daily_reflections',
  'monthly_analyses',
  'day_logs',
  'week_logs',
  'month_logs',
  'user_tracks',
  'user_prefs',
  'voice_measurements',
  'transcription_usage',
  'push_subscriptions',
] as const

export async function POST(request: Request) {
  const supabase = await createServerSupabase()
  const {
    data: { user },
  } = await supabase.auth.getUser()
  if (!user) {
    return NextResponse.json({ error: 'Inicia sesión para eliminar tu cuenta' }, { status: 401 })
  }

  let body: { confirm?: string } = {}
  try {
    body = await request.json()
  } catch {
    // sin cuerpo: se rechaza abajo
  }
  if (body.confirm !== 'ELIMINAR') {
    return NextResponse.json({ error: 'Escribe ELIMINAR para confirmar' }, { status: 400 })
  }

  const url = process.env.NEXT_PUBLIC_SUPABASE_URL
  const serviceKey = process.env.SUPABASE_SERVICE_ROLE_KEY
  if (!url || !serviceKey) {
    return NextResponse.json({ error: 'Configuración de servidor incompleta' }, { status: 500 })
  }

  const stoic = createClient(url, serviceKey, { db: { schema: 'stoic' } })
  const authAdmin = createClient(url, serviceKey)

  const fallos: string[] = []
  for (const table of PERSONAL_TABLES) {
    const { error } = await stoic.from(table).delete().eq('user_id', user.id)
    // Una tabla que todavía no existe (migración sin aplicar) no tiene
    // nada que borrar: no debe impedir que la persona elimine su cuenta.
    const tablaInexistente = error && (error.code === '42P01' || error.code === 'PGRST205')
    if (error && !tablaInexistente) fallos.push(`${table}: ${error.message}`)
  }
  if (user.email) {
    const { error } = await stoic.from('leads').delete().eq('email', user.email)
    if (error) fallos.push(`leads: ${error.message}`)
  }
  if (fallos.length) {
    // No se borra la cuenta con contenido a medias: el usuario puede
    // reintentar y no queda un diario huérfano sin dueño.
    console.error('[account/delete] Fallos borrando contenido de', user.id, fallos)
    return NextResponse.json(
      { error: 'No se pudo borrar todo tu contenido. Intenta de nuevo o escribe a ayuda@stoicom.app' },
      { status: 500 }
    )
  }

  const { error: deleteErr } = await authAdmin.auth.admin.deleteUser(user.id)
  if (deleteErr) {
    console.error('[account/delete] Error borrando usuario', user.id, deleteErr)
    return NextResponse.json(
      { error: 'No se pudo eliminar la cuenta. Escribe a ayuda@stoicom.app' },
      { status: 500 }
    )
  }

  await supabase.auth.signOut()
  console.log(`[account/delete] Cuenta ${user.id} eliminada a petición del usuario`)
  return NextResponse.json({ ok: true })
}
