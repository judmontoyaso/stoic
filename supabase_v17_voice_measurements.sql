-- ============================================================
-- StoiComunication V17 - Medición de voz
--
-- Ejecutar en el SQL Editor de Supabase (idempotente).
--
-- La grabación de línea base (día 1) y las siguientes se transcriben con
-- Deepgram y aquí se guardan los números y la transcripción. El audio NO
-- se guarda: se manda a Deepgram y se descarta.
--
-- Usa el mismo consentimiento (user_prefs.voice_consent_at) y el mismo
-- tope mensual de minutos (transcription_usage) que el dictado del diario.
-- ============================================================

CREATE TABLE IF NOT EXISTS stoic.voice_measurements (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  topic TEXT,
  duration_seconds INT NOT NULL,
  speaking_seconds INT NOT NULL,
  word_count INT NOT NULL,
  words_per_minute INT NOT NULL,
  filler_total INT NOT NULL,
  fillers_per_minute NUMERIC(5,1) NOT NULL,
  -- [{ "label": "este", "count": 4 }, ...]
  fillers JSONB NOT NULL DEFAULT '[]'::jsonb,
  long_pauses INT NOT NULL DEFAULT 0,
  transcript TEXT NOT NULL DEFAULT '',
  -- Posiciones de las muletillas en la transcripción, para resaltarlas:
  -- [{ "index": 12, "length": 1, "label": "este" }, ...] sobre words[]
  words JSONB NOT NULL DEFAULT '[]'::jsonb,
  hits JSONB NOT NULL DEFAULT '[]'::jsonb
);

CREATE INDEX IF NOT EXISTS voice_measurements_user_idx
  ON stoic.voice_measurements (user_id, created_at);

ALTER TABLE stoic.voice_measurements ENABLE ROW LEVEL SECURITY;

-- Cada quien lee y borra solo lo suyo. Las inserciones las hace el
-- servidor con la service role, después de transcribir.
DROP POLICY IF EXISTS "voice_measurements_select_own" ON stoic.voice_measurements;
CREATE POLICY "voice_measurements_select_own" ON stoic.voice_measurements
  FOR SELECT USING (auth.uid() = user_id);

DROP POLICY IF EXISTS "voice_measurements_delete_own" ON stoic.voice_measurements;
CREATE POLICY "voice_measurements_delete_own" ON stoic.voice_measurements
  FOR DELETE USING (auth.uid() = user_id);

GRANT SELECT, DELETE ON stoic.voice_measurements TO authenticated;
GRANT ALL ON stoic.voice_measurements TO service_role;
