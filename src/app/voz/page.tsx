'use client'

// Medición de voz. Hablas unos minutos sobre un tema y la app cuenta tus
// muletillas, tu ritmo y tus silencios largos. La primera medición es la
// línea base; cada medición nueva se compara contra ella.
//
// El audio va a Deepgram (vía /api/voice/measure) y no se guarda. Usa el
// mismo permiso explícito que el dictado del diario.

import { useCallback, useEffect, useRef, useState, type ReactNode } from 'react'
import Link from 'next/link'
import { Mic, Square, Loader2, RefreshCw, Trash2, TrendingDown, TrendingUp, Minus, AudioLines } from 'lucide-react'
import toast from 'react-hot-toast'
import { Card, LoadingScreen, PageHeader } from '@/components/ui'

interface FillerHit { index: number; length: number; label: string }
interface Measurement {
  id: string | null
  created_at: string
  topic: string | null
  duration_seconds: number
  speaking_seconds: number
  word_count: number
  words_per_minute: number
  filler_total: number
  fillers_per_minute: number
  fillers: Array<{ label: string; count: number }>
  long_pauses: number
  transcript: string
  words: string[]
  hits: FillerHit[]
}

const MAX_SECONDS = 180

const TOPICS = [
  'Explica a qué te dedicas a alguien que no conoce tu trabajo.',
  'Cuenta la última vez que te equivocaste en algo importante y qué hiciste después.',
  'Describe un día normal tuyo, de la mañana a la noche.',
  'Defiende una opinión tuya que la mayoría no comparte.',
  'Cuenta una conversación que llevas días aplazando y cómo la empezarías.',
  'Explica algo que sabes hacer bien como si se lo enseñaras a un principiante.',
  'Describe a la persona que más te ha influido y por qué.',
]

function pickMimeType(): string | undefined {
  if (typeof MediaRecorder === 'undefined') return undefined
  return ['audio/webm;codecs=opus', 'audio/webm', 'audio/mp4', 'audio/ogg'].find(m => MediaRecorder.isTypeSupported(m))
}

function mmss(s: number) {
  return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`
}

function fecha(iso: string) {
  return new Date(iso).toLocaleDateString('es-CO', { day: 'numeric', month: 'short', year: 'numeric' })
}

export default function VozPage() {
  const [loading, setLoading] = useState(true)
  const [measurements, setMeasurements] = useState<Measurement[]>([])
  const [selected, setSelected] = useState<Measurement | null>(null)
  const [autorizado, setAutorizado] = useState<boolean | null>(null)
  // Un tema por día del mes: determinista, así el servidor y el cliente
  // pintan lo mismo y no se rompe la hidratación.
  const [topic, setTopic] = useState(() => TOPICS[new Date().getDate() % TOPICS.length])
  const [grabando, setGrabando] = useState(false)
  const [segundos, setSegundos] = useState(0)
  const [analizando, setAnalizando] = useState(false)
  const recorderRef = useRef<MediaRecorder | null>(null)
  const chunksRef = useRef<BlobPart[]>([])
  const timerRef = useRef<ReturnType<typeof setInterval> | null>(null)

  // La carga va dentro del efecto como cadena de promesas: el estado se
  // actualiza en los callbacks, cuando llega la respuesta.
  useEffect(() => {
    Promise.all([fetch('/api/voice/measure'), fetch('/api/transcribe/estado')])
      .then(async ([mRes, cRes]) => {
        const mData = await mRes.json()
        const cData = await cRes.json()
        setAutorizado(cData.autorizado === true)
        if (mRes.ok) {
          const list: Measurement[] = mData.measurements ?? []
          setMeasurements(list)
          setSelected(list[list.length - 1] ?? null)
        } else {
          toast.error(mData.error || 'No se pudieron cargar tus mediciones')
        }
      })
      .catch(() => toast.error('Sin conexión'))
      .finally(() => setLoading(false))
    const timer = timerRef
    return () => { if (timer.current) clearInterval(timer.current) }
  }, [])

  const enviar = useCallback(async (blob: Blob) => {
    setAnalizando(true)
    try {
      const res = await fetch(`/api/voice/measure?topic=${encodeURIComponent(topic)}`, {
        method: 'POST',
        headers: { 'Content-Type': blob.type || 'audio/webm' },
        body: blob,
      })
      const data = await res.json()
      if (!res.ok) {
        toast.error(data.error || 'No se pudo analizar la grabación')
        return
      }
      const m: Measurement = data.measurement
      if (!data.saved) toast('El resultado no se pudo guardar, pero aquí lo tienes.', { icon: '⚠️' })
      setMeasurements(prev => [...prev, m])
      setSelected(m)
    } catch {
      toast.error('Sin conexión')
    } finally {
      setAnalizando(false)
    }
  }, [topic])

  const detener = useCallback(() => {
    if (timerRef.current) clearInterval(timerRef.current)
    timerRef.current = null
    recorderRef.current?.stop()
    setGrabando(false)
  }, [])

  const empezar = useCallback(async () => {
    if (typeof MediaRecorder === 'undefined' || !navigator.mediaDevices?.getUserMedia) {
      toast.error('Este dispositivo no permite grabar desde la app.')
      return
    }
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
      const mimeType = pickMimeType()
      const recorder = new MediaRecorder(stream, mimeType ? { mimeType } : undefined)
      chunksRef.current = []
      recorder.ondataavailable = e => { if (e.data.size > 0) chunksRef.current.push(e.data) }
      recorder.onstop = () => {
        stream.getTracks().forEach(t => t.stop())
        const blob = new Blob(chunksRef.current, { type: recorder.mimeType || 'audio/webm' })
        if (blob.size > 0) enviar(blob)
      }
      recorder.start()
      recorderRef.current = recorder
      setSegundos(0)
      setGrabando(true)
      // El tiempo se calcula con el reloj y no sumando ticks: si el
      // teléfono frena el intervalo en segundo plano, el tope se respeta.
      const inicio = Date.now()
      timerRef.current = setInterval(() => {
        const s = Math.min(MAX_SECONDS, Math.floor((Date.now() - inicio) / 1000))
        setSegundos(s)
        if (s >= MAX_SECONDS) detener()
      }, 500)
    } catch {
      toast.error('No diste permiso al micrófono')
    }
  }, [enviar, detener])

  const autorizar = async () => {
    const res = await fetch('/api/transcribe', { method: 'PUT' })
    const data = await res.json().catch(() => ({}))
    if (!res.ok) {
      toast.error(data.error || 'No se pudo guardar la autorización')
      return
    }
    setAutorizado(true)
  }

  const borrar = async (m: Measurement) => {
    if (!m.id) return
    if (!confirm(`¿Borrar la medición del ${fecha(m.created_at)}?`)) return
    const res = await fetch(`/api/voice/measure?id=${m.id}`, { method: 'DELETE' })
    if (!res.ok) {
      toast.error('No se pudo borrar')
      return
    }
    const rest = measurements.filter(x => x.id !== m.id)
    setMeasurements(rest)
    setSelected(rest[rest.length - 1] ?? null)
  }

  if (loading) return <LoadingScreen />

  const base = measurements[0] ?? null

  return (
    <div className="p-4 md:p-8 max-w-3xl mx-auto space-y-6">
      <PageHeader
        title="Medición de voz"
        icon={<AudioLines className="w-7 h-7 text-[var(--primary-gold)]" />}
        subtitle="Habla hasta tres minutos. Contamos tus muletillas, tu ritmo y tus silencios largos."
      />

      <Card className="p-6 space-y-5">
        {autorizado === false ? (
          <div className="space-y-3">
            <p className="text-sm text-slate-300 leading-relaxed">
              Para medir tu voz, el audio se envía a Deepgram, un servicio de transcripción en Estados Unidos. Se
              transcribe y se descarta: no guardamos el audio, solo la transcripción y los números. Es el mismo
              permiso del dictado del diario.
            </p>
            <div className="flex gap-3 flex-wrap">
              <button
                onClick={autorizar}
                className="px-4 py-2 rounded-lg bg-[var(--primary-gold)] text-black text-sm font-bold"
              >
                Autorizo el uso de mi voz
              </button>
              <Link href="/privacy" className="px-4 py-2 text-sm text-slate-300 hover:underline">
                Leer la política
              </Link>
            </div>
          </div>
        ) : (
          <>
            <div className="space-y-2">
              <p className="text-[10px] font-bold text-[var(--primary-gold)] uppercase tracking-widest">
                {base ? 'Tema de hoy' : 'Tu línea base · tema'}
              </p>
              <p className="text-lg font-bold text-[var(--foreground)] leading-snug">{topic}</p>
              {!grabando && !analizando && (
                <button
                  onClick={() => setTopic(t => TOPICS[(TOPICS.indexOf(t) + 1) % TOPICS.length])}
                  className="text-xs text-slate-400 hover:text-slate-200 inline-flex items-center gap-1"
                >
                  <RefreshCw className="w-3 h-3" /> Otro tema
                </button>
              )}
            </div>

            <div className="flex items-center gap-4">
              {analizando ? (
                <div className="flex items-center gap-2 text-sm text-slate-300">
                  <Loader2 className="w-5 h-5 animate-spin" /> Analizando tu grabación…
                </div>
              ) : grabando ? (
                <>
                  <button
                    onClick={detener}
                    className="w-14 h-14 rounded-full bg-red-500 flex items-center justify-center shadow-lg"
                    aria-label="Terminar grabación"
                  >
                    <Square className="w-6 h-6 text-white" fill="white" />
                  </button>
                  <div>
                    <p className="text-2xl font-mono font-bold text-[var(--foreground)]">{mmss(segundos)}</p>
                    <p className="text-xs text-slate-400">
                      {segundos < 60 ? 'Habla al menos un minuto.' : `Se detiene sola a los ${mmss(MAX_SECONDS)}.`}
                    </p>
                  </div>
                </>
              ) : (
                <>
                  <button
                    onClick={empezar}
                    className="w-14 h-14 rounded-full bg-[var(--primary-gold)] flex items-center justify-center shadow-lg"
                    aria-label="Empezar grabación"
                  >
                    <Mic className="w-6 h-6 text-black" />
                  </button>
                  <p className="text-sm text-slate-300">
                    Toca y habla sin preparar nada. Si te quedas en silencio, aguanta: el silencio no cuenta en contra.
                  </p>
                </>
              )}
            </div>
          </>
        )}
      </Card>

      {selected && <Resultado m={selected} base={base} />}

      {measurements.length > 0 && (
        <Card className="p-5 space-y-3">
          <p className="text-[10px] font-bold text-slate-400 uppercase tracking-widest">Tus mediciones</p>
          <ul className="divide-y divide-[var(--border-color)]">
            {[...measurements].reverse().map((m, i) => (
              <li key={m.id ?? i} className="flex items-center justify-between py-2.5 gap-3">
                <button onClick={() => setSelected(m)} className="text-left flex-1">
                  <p className={`text-sm ${selected === m ? 'text-[var(--primary-gold)] font-bold' : 'text-[var(--foreground)]'}`}>
                    {fecha(m.created_at)}
                    {m === base && <span className="text-xs text-slate-400 font-normal"> · línea base</span>}
                  </p>
                  <p className="text-xs text-slate-400">
                    {m.fillers_per_minute} muletillas/min · {m.words_per_minute} palabras/min
                  </p>
                </button>
                {m.id && (
                  <button onClick={() => borrar(m)} aria-label="Borrar medición" className="p-2 text-slate-500 hover:text-red-400">
                    <Trash2 className="w-4 h-4" />
                  </button>
                )}
              </li>
            ))}
          </ul>
        </Card>
      )}
    </div>
  )
}

function Delta({ now, before, lowerIsBetter, unit }: { now: number; before: number; lowerIsBetter: boolean; unit: string }) {
  const diff = Math.round((now - before) * 10) / 10
  if (diff === 0) return <span className="text-xs text-slate-400 inline-flex items-center gap-1"><Minus className="w-3 h-3" /> igual que tu línea base</span>
  const mejor = lowerIsBetter ? diff < 0 : diff > 0
  const Icon = diff < 0 ? TrendingDown : TrendingUp
  return (
    <span className={`text-xs inline-flex items-center gap-1 ${mejor ? 'text-emerald-400' : 'text-amber-400'}`}>
      <Icon className="w-3 h-3" /> {diff > 0 ? '+' : ''}{diff} {unit} frente a tu línea base
    </span>
  )
}

function Resultado({ m, base }: { m: Measurement; base: Measurement | null }) {
  const compara = base && base !== m && base.id !== m.id ? base : null
  const marcadas = new Map<number, FillerHit>()
  for (const h of m.hits ?? []) marcadas.set(h.index, h)

  const palabras: Array<{ text: string; filler: boolean }> = []
  for (let i = 0; i < (m.words?.length ?? 0); i++) {
    const h = marcadas.get(i)
    if (h) {
      palabras.push({ text: m.words.slice(i, i + h.length).join(' '), filler: true })
      i += h.length - 1
    } else {
      palabras.push({ text: m.words[i], filler: false })
    }
  }

  return (
    <Card className="p-6 space-y-6">
      <div className="flex items-baseline justify-between gap-2 flex-wrap">
        <p className="text-[10px] font-bold text-[var(--primary-gold)] uppercase tracking-widest">
          Resultado · {fecha(m.created_at)}
        </p>
        <p className="text-xs text-slate-400">{mmss(m.speaking_seconds)} hablando · {m.word_count} palabras</p>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div className="space-y-1">
          <p className="text-3xl font-bold text-[var(--foreground)]">{m.fillers_per_minute}</p>
          <p className="text-xs text-slate-300">muletillas por minuto ({m.filler_total} en total)</p>
          {compara && <Delta now={m.fillers_per_minute} before={compara.fillers_per_minute} lowerIsBetter unit="por min" />}
        </div>
        <div className="space-y-1">
          <p className="text-3xl font-bold text-[var(--foreground)]">{m.words_per_minute}</p>
          <p className="text-xs text-slate-300">palabras por minuto</p>
          {compara && (
            <span className="text-xs text-slate-400 block">Línea base: {compara.words_per_minute}</span>
          )}
        </div>
        <div className="space-y-1">
          <p className="text-3xl font-bold text-[var(--foreground)]">{m.long_pauses}</p>
          <p className="text-xs text-slate-300">silencios de 2 segundos o más</p>
          {compara && <span className="text-xs text-slate-400 block">Línea base: {compara.long_pauses}</span>}
        </div>
      </div>

      {m.fillers.length > 0 ? (
        <div className="space-y-2">
          <p className="text-xs font-bold text-slate-400 uppercase tracking-widest">Tus muletillas</p>
          <div className="flex flex-wrap gap-2">
            {m.fillers.map(f => (
              <span key={f.label} className="px-3 py-1 rounded-full bg-[var(--primary-gold)]/15 border border-[var(--primary-gold)]/40 text-sm text-[var(--foreground)]">
                «{f.label}» × {f.count}
              </span>
            ))}
          </div>
        </div>
      ) : (
        <p className="text-sm text-emerald-300">No detectamos muletillas en esta grabación.</p>
      )}

      {palabras.length > 0 && (
        <details className="group">
          <summary className="text-xs font-bold text-slate-400 uppercase tracking-widest cursor-pointer">
            Lo que dijiste
          </summary>
          <p className="mt-3 text-sm text-slate-300 leading-relaxed">
            {palabras.map((p, i) =>
              p.filler ? (
                <span key={i} className="bg-[var(--primary-gold)]/30 text-[var(--foreground)] rounded px-0.5">{p.text}</span>
              ) : (
                <span key={i}>{p.text}</span>
              )
            ).reduce<ReactNode[]>((acc, el, i) => (i ? [...acc, ' ', el] : [el]), [])}
          </p>
        </details>
      )}

      <p className="text-[11px] text-slate-500 leading-relaxed">
        El conteo es automático y se equivoca a veces: «este» o «bueno» solo cuentan cuando van seguidos de una
        pausa. Compárate contigo, no con otros.
      </p>
    </Card>
  )
}
