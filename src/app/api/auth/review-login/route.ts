import { NextResponse } from 'next/server'
import { timingSafeEqual } from 'crypto'
import { createClient as createSupabaseAdmin } from '@supabase/supabase-js'

// Acceso para los revisores de Google Play. El login normal manda un código
// al correo, y el revisor no tiene ese buzón. Con REVIEW_LOGIN_EMAIL y
// REVIEW_LOGIN_CODE definidos en Vercel, ese único correo entra con el
// código fijo: la ruta genera un OTP de un solo uso con la service role y el
// cliente lo canjea con verifyOtp, igual que un código llegado por correo.
// Sin las dos variables la ruta responde 404.

function sameText(a: string, b: string): boolean {
  const x = Buffer.from(a)
  const y = Buffer.from(b)
  return x.length === y.length && timingSafeEqual(x, y)
}

export async function POST(request: Request) {
  const reviewEmail = process.env.REVIEW_LOGIN_EMAIL?.trim().toLowerCase()
  const reviewCode = process.env.REVIEW_LOGIN_CODE?.trim()
  const serviceKey = process.env.SUPABASE_SERVICE_ROLE_KEY
  if (!reviewEmail || !reviewCode || !serviceKey) {
    return NextResponse.json({ error: 'No disponible' }, { status: 404 })
  }

  let email = ''
  let code = ''
  try {
    const body = await request.json()
    email = String(body.email || '').trim().toLowerCase()
    code = String(body.code || '').trim()
  } catch {
    return NextResponse.json({ error: 'Cuerpo inválido' }, { status: 400 })
  }

  if (!sameText(email, reviewEmail) || !sameText(code, reviewCode)) {
    // Freno a la fuerza bruta: el código es corto porque lo escribe una persona
    await new Promise((r) => setTimeout(r, 1500))
    return NextResponse.json({ error: 'Código incorrecto o vencido' }, { status: 401 })
  }

  const admin = createSupabaseAdmin(process.env.NEXT_PUBLIC_SUPABASE_URL!, serviceKey)
  const { data, error } = await admin.auth.admin.generateLink({ type: 'magiclink', email: reviewEmail })
  const token = data?.properties?.email_otp
  if (error || !token) {
    console.error('review-login:', error?.message)
    return NextResponse.json({ error: 'No se pudo iniciar sesión' }, { status: 500 })
  }
  return NextResponse.json({ token })
}
