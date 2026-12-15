import { NextResponse } from 'next/server'
import { createClient } from '@supabase/supabase-js'
import { createClient as createServerSupabase } from '@/utils/supabase/server'
import { hasProgramAccess } from '@/lib/access'
import { computeVoiceMetrics, type DeepgramWord } from '@/lib/voice-metrics'

// Medición de voz: la persona habla unos minutos y recibe cuántas
// muletillas dijo, a qué ritmo habla y cuántos silencios largos hizo.
//
// Mismos frenos que el dictado (/api/transcribe): acceso vigente,
// consentimiento explícito y tope mensual de minutos compartido. El audio
// va a Deepgram y se descarta; se guardan los números y la transcripción.
//
// POST /api/voice/measure?topic=...   body: audio crudo
// GET  /api/voice/measure             → mediciones del usuario, de la más vieja a la más nueva
// DELETE /api/voice/measure?id=...    → borra una medición

export const maxDuration = 60

const MAX_MINUTES_MONTH = 60
/** Cinco minutos de opus pesan ~3 MB; 12 MB deja margen para mp4. */
const MAX_BYTES = 12 * 1024 * 1024
/** Menos que esto no da para medir nada con sentido. */
const MIN_WORDS = 20
const ALLOWED_MIME = /^audio\/(webm|ogg|mp4|mpeg|wav|x-m4a|aac)(;.*)?$/i

function admin() {
  const serviceKey = process.env.SUPABASE_SERVICE_ROLE_KEY
  if (!serviceKey) return null
  return createClient(process.env.NEXT_PUBLIC_SUPABASE_URL!, serviceKey, { db: { schema: 'stoic' } })
}

async function currentUser() {
  const supabase = await createServerSupabase()
  const { data: { user } } = await supabase.auth.getUser()
  return user
}

export async function GET() {
  const user = await currentUser()
  if (!user) return NextResponse.json({ error: 'Sin sesión activa' }, { status: 401 })
  const db = admin()
  if (!db) return NextResponse.json({ error: 'Configuración incompleta' }, { status: 500 })

  const { data, error } = await db
    .from('voice_measurements')
    .select('id, created_at, topic, duration_seconds, speaking_seconds, word_count, words_per_minute, filler_total, fillers_per_minute, fillers, long_pauses, transcript, words, hits')
    .eq('user_id', user.id)
    .order('created_at', { ascending: true })
  if (error) {
    console.error('[voice/measure] GET:', error.message)
    return NextResponse.json({ error: 'No se pudieron cargar tus mediciones (¿falta supabase_v17?)' }, { status: 503 })
  }
  return NextResponse.json({ measurements: data ?? [] })
}

export async function DELETE(request: Request) {
  const user = await currentUser()
  if (!user) return NextResponse.json({ error: 'Sin sesión activa' }, { status: 401 })
  const id = new URL(request.url).searchParams.get('id')
  if (!id) return NextResponse.json({ error: 'Falta la medición' }, { status: 400 })
  const db = admin()
  if (!db) return NextResponse.json({ error: 'Configuración incompleta' }, { status: 500 })

  const { error } = await db.from('voice_measurements').delete().eq('id', id).eq('user_id', user.id)
  if (error) return NextResponse.json({ error: 'No se pudo borrar' }, { status: 500 })
  return NextResponse.json({ ok: true })
}

export async function POST(request: Request) {
  const key = process.env.DEEPGRAM_SECRET
  if (!key) return NextResponse.json({ error: 'La medición de voz no está habilitada' }, { status: 503 })

  const user = await currentUser()
  if (!user) return NextResponse.json({ error: 'Sin sesión activa' }, { status: 401 })
  if (!hasProgramAccess(user.app_metadata)) {
    return NextResponse.json({ error: 'Tu acceso no está vigente' }, { status: 403 })
  }

  const contentType = request.headers.get('content-type') || ''
  if (!ALLOWED_MIME.test(contentType)) {
    return NextResponse.json({ error: `Formato de audio no admitido: ${contentType}` }, { status: 415 })
  }

  const db = admin()
  if (!db) return NextResponse.json({ error: 'Configuración incompleta' }, { status: 500 })

  const { data: prefs } = await db
    .from('user_prefs')
    .select('voice_consent_at')
    .eq('user_id', user.id)
    .limit(1)
  if (!prefs?.[0]?.voice_consent_at) {
    return NextResponse.json({ error: 'Falta autorizar el uso de tu voz', needsConsent: true }, { status: 403 })
  }

  const month = new Date().toISOString().slice(0, 7)
  const { data: usage } = await db
    .from('transcription_usage')
    .select('seconds')
    .eq('user_id', user.id)
    .eq('month', month)
    .limit(1)
  if ((usage?.[0]?.seconds ?? 0) >= MAX_MINUTES_MONTH * 60) {
    return NextResponse.json(
      { error: `Llegaste al tope de ${MAX_MINUTES_MONTH} minutos de voz este mes. Se reinicia el día 1.`, capReached: true },
      { status: 429 }
    )
  }

  const audio = await request.arrayBuffer()
  if (audio.byteLength === 0) return NextResponse.json({ error: 'No llegó audio' }, { status: 400 })
  if (audio.byteLength > MAX_BYTES) return NextResponse.json({ error: 'La grabación es demasiado larga' }, { status: 413 })

  // filler_words se pide por si Deepgram conserva "eh"/"em" en español; si
  // no lo hace, el conteo propio igual detecta las muletillas léxicas.
  const params = new URLSearchParams({
    model: process.env.DEEPGRAM_MODEL || 'nova-2',
    language: 'es',
    smart_format: 'true',
    punctuate: 'true',
    filler_words: 'true',
  })

  let payload: {
    results?: { channels?: Array<{ alternatives?: Array<{ transcript?: string; words?: DeepgramWord[] }> }> }
    metadata?: { duration?: number }
  }
  try {
    const res = await fetch(`https://api.deepgram.com/v1/listen?${params}`, {
      method: 'POST',
      headers: { Authorization: `Token ${key}`, 'Content-Type': contentType },
      body: audio,
    })
    if (!res.ok) {
      console.error('[voice/measure] Deepgram %d: %s', res.status, (await res.text()).slice(0, 400))
      return NextResponse.json({ error: 'No se pudo analizar el audio' }, { status: 502 })
    }
    payload = await res.json()
  } catch (err) {
    console.error('[voice/measure] Deepgram:', err)
    return NextResponse.json({ error: 'No se pudo analizar el audio' }, { status: 502 })
  }

  const alt = payload.results?.channels?.[0]?.alternatives?.[0]
  const words = alt?.words ?? []
  const duration = payload.metadata?.duration ?? 0

  // Se descuenta lo que Deepgram ya facturó, sirva o no la medición.
  if (duration > 0) {
    await db.rpc('add_transcription_seconds', { p_user: user.id, p_month: month, p_seconds: Math.ceil(duration) })
  }

  if (words.length < MIN_WORDS) {
    return NextResponse.json(
      { error: 'Se entendieron muy pocas palabras para medir. Habla más cerca del micrófono y al menos un minuto.' },
      { status: 422 }
    )
  }

  const m = computeVoiceMetrics(words, duration)
  const topic = (new URL(request.url).searchParams.get('topic') || '').slice(0, 200) || null

  const row = {
    user_id: user.id,
    topic,
    duration_seconds: m.durationSeconds,
    speaking_seconds: m.speakingSeconds,
    word_count: m.wordCount,
    words_per_minute: m.wordsPerMinute,
    filler_total: m.fillerTotal,
    fillers_per_minute: m.fillersPerMinute,
    fillers: m.fillers,
    long_pauses: m.longPauses,
    transcript: alt?.transcript ?? '',
    // Solo el texto: los tiempos ya se usaron y no hace falta guardarlos.
    words: words.map(w => w.punctuated_word ?? w.word),
    hits: m.hits,
  }

  const { data: saved, error } = await db.from('voice_measurements').insert(row).select().single()
  if (error) {
    console.error('[voice/measure] insert:', error.message)
    // La medición se devuelve igual: la persona ya habló y no tiene por
    // qué perder el resultado porque falló el guardado.
    return NextResponse.json({ measurement: { ...row, id: null, created_at: new Date().toISOString() }, saved: false })
  }
  return NextResponse.json({ measurement: saved, saved: true })
}
