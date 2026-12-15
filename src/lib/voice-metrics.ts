// Medición de voz: cuenta muletillas, ritmo y pausas a partir de las
// palabras con tiempos que devuelve Deepgram.
//
// Deepgram no documenta detección de muletillas en español (filler_words
// solo está garantizado en inglés), así que el conteo se hace aquí.
//
// El problema de fondo: "este", "bueno" o "entonces" son palabras
// normales casi siempre. "Este proyecto" no es una muletilla; "este...
// el proyecto" sí. Por eso esas palabras solo cuentan cuando van seguidas
// de una pausa o de una coma. Las que nunca significan nada ("eh", "o
// sea", "mmm") cuentan siempre.

export interface DeepgramWord {
  word: string
  start: number
  end: number
  punctuated_word?: string
}

export interface FillerHit {
  /** Índice de la primera palabra de la muletilla en `words` */
  index: number
  /** Cuántas palabras ocupa ("o sea" = 2) */
  length: number
  label: string
}

export interface VoiceMetrics {
  durationSeconds: number
  /** Tiempo entre la primera y la última palabra: no cuenta el silencio
   *  antes de arrancar ni el de después de terminar. */
  speakingSeconds: number
  wordCount: number
  wordsPerMinute: number
  fillerTotal: number
  fillersPerMinute: number
  /** Conteo por muletilla, de mayor a menor */
  fillers: Array<{ label: string; count: number }>
  /** Silencios de 2 segundos o más entre dos palabras */
  longPauses: number
  hits: FillerHit[]
}

/** Pausa a partir de la cual "este" o "bueno" dejan de ser palabra y
 *  pasan a ser relleno. */
const HESITATION_GAP = 0.35
const LONG_PAUSE = 2

/** Cuentan siempre: no tienen otro uso. */
const ALWAYS_SINGLE = new Map<string, string>([
  ['eh', 'eh'], ['ehh', 'eh'], ['ehhh', 'eh'], ['em', 'em'], ['emm', 'em'],
  ['mm', 'mmm'], ['mmm', 'mmm'], ['mhm', 'mmm'], ['uh', 'eh'], ['um', 'em'],
  ['ah', 'ah'], ['ahh', 'ah'], ['digamos', 'digamos'],
])

const ALWAYS_PAIRS = new Map<string, string>([
  ['o sea', 'o sea'],
  ['como que', 'como que'],
  ['es que', 'es que'],
])

/** Cuentan solo seguidas de pausa o coma. */
const HESITATION_ONLY = new Set(['este', 'esto', 'bueno', 'pues', 'entonces', 'tipo', 'osea', 'nada'])

function normalize(w: string): string {
  return w.toLowerCase().normalize('NFC').replace(/[¿?¡!.,;:…"'()]/g, '')
}

function trailingPause(words: DeepgramWord[], i: number): boolean {
  const pw = words[i].punctuated_word ?? ''
  if (/[,…]$|\.\.\.$/.test(pw)) return true
  const next = words[i + 1]
  return !next || next.start - words[i].end >= HESITATION_GAP
}

export function detectFillers(words: DeepgramWord[]): FillerHit[] {
  const hits: FillerHit[] = []
  for (let i = 0; i < words.length; i++) {
    const w = normalize(words[i].word)
    if (!w) continue

    if (i + 1 < words.length) {
      const pair = `${w} ${normalize(words[i + 1].word)}`
      const label = ALWAYS_PAIRS.get(pair)
      // "es que" solo es muletilla al arrancar la frase; en medio ("lo
      // que pasa es que...") suele ser gramática normal.
      if (label && (pair !== 'es que' || i === 0 || /[.?!]$/.test(words[i - 1].punctuated_word ?? ''))) {
        hits.push({ index: i, length: 2, label })
        i++
        continue
      }
    }

    const always = ALWAYS_SINGLE.get(w)
    if (always) {
      hits.push({ index: i, length: 1, label: always })
      continue
    }

    if (HESITATION_ONLY.has(w) && trailingPause(words, i)) {
      // "nada" al cierre es una respuesta, no relleno.
      if (w === 'nada' && i === words.length - 1) continue
      hits.push({ index: i, length: 1, label: w === 'osea' ? 'o sea' : w })
      continue
    }

    // "¿no?" pegado al final de una afirmación: "fue bueno, ¿no?"
    if (w === 'no' && /\?$/.test(words[i].punctuated_word ?? '') && i > 0) {
      hits.push({ index: i, length: 1, label: '¿no?' })
    }
  }
  return hits
}

export function computeVoiceMetrics(words: DeepgramWord[], durationSeconds: number): VoiceMetrics {
  const hits = detectFillers(words)
  const speakingSeconds = words.length > 1 ? words[words.length - 1].end - words[0].start : durationSeconds
  const minutes = Math.max(speakingSeconds, 1) / 60

  let longPauses = 0
  for (let i = 1; i < words.length; i++) {
    if (words[i].start - words[i - 1].end >= LONG_PAUSE) longPauses++
  }

  const counts = new Map<string, number>()
  for (const h of hits) counts.set(h.label, (counts.get(h.label) ?? 0) + 1)
  const fillers = [...counts.entries()]
    .map(([label, count]) => ({ label, count }))
    .sort((a, b) => b.count - a.count)

  const round1 = (n: number) => Math.round(n * 10) / 10
  return {
    durationSeconds: Math.round(durationSeconds),
    speakingSeconds: Math.round(speakingSeconds),
    wordCount: words.length,
    wordsPerMinute: Math.round(words.length / minutes),
    fillerTotal: hits.length,
    fillersPerMinute: round1(hits.length / minutes),
    fillers,
    longPauses,
    hits,
  }
}
