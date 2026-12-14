'use client'

import { useEffect, useState } from 'react'
import Link from 'next/link'
import toast from 'react-hot-toast'
import { createClient } from '@/utils/supabase/client'
import { useIsNativeApp } from '@/hooks/useIsNativeApp'

// Eliminación de cuenta. Es la URL que se declara en Google Play Console
// (Seguridad de los datos → eliminación de cuenta), así que tiene que
// servir sin la app y sin sesión: en ese caso explica cómo pedirla.

export default function EliminarCuentaPage() {
  const [email, setEmail] = useState<string | null | undefined>(undefined)
  const [confirm, setConfirm] = useState('')
  const [loading, setLoading] = useState(false)
  const [done, setDone] = useState(false)
  const isNative = useIsNativeApp()

  useEffect(() => {
    createClient()
      .auth.getUser()
      .then(({ data: { user } }) => setEmail(user?.email ?? null))
      // Sin red o sin Supabase: mostrar las instrucciones, no "Cargando…" eterno
      .catch(() => setEmail(null))
  }, [])

  const handleDelete = async (e: React.FormEvent) => {
    e.preventDefault()
    if (confirm !== 'ELIMINAR') {
      toast.error('Escribe ELIMINAR para confirmar')
      return
    }
    setLoading(true)
    try {
      const res = await fetch('/api/account/delete', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ confirm }),
      })
      const data = await res.json()
      if (res.ok && data.ok) {
        await createClient().auth.signOut().catch(() => {})
        setDone(true)
      } else {
        toast.error(data.error || 'No se pudo eliminar la cuenta')
      }
    } catch {
      toast.error('No se pudo eliminar la cuenta')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="flex min-h-screen w-full items-center justify-center bg-[#0a0a0f] px-6 py-16 text-slate-300">
      <div className="w-full max-w-md space-y-5 rounded-lg border border-slate-800 bg-[#111116] p-8">
        <h1 className="text-xl font-black tracking-wide text-slate-100">Eliminar tu cuenta de StoiCom</h1>

        {done ? (
          <>
            <p className="text-sm leading-relaxed text-slate-300">
              Tu cuenta y todo tu contenido personal fueron eliminados. Gracias por practicar con nosotros.
            </p>
            <Link href="/login" className="block text-center text-sm font-bold text-[#c9a84c] hover:underline">
              Volver al inicio
            </Link>
          </>
        ) : (
          <>
            <div className="space-y-2 text-sm leading-relaxed text-slate-300">
              <p>Al eliminar tu cuenta se borran de forma permanente:</p>
              <ul className="list-disc space-y-1 pl-5 text-xs">
                <li>Tu diario, exámenes nocturnos y análisis de IA.</li>
                <li>Tu progreso en los tracks, hábitos y preferencias.</li>
                <li>Tu cuenta de acceso y tu correo de la lista de StoiCom.</li>
              </ul>
              <p className="text-xs">
                Por obligación contable conservamos el registro de pagos, desvinculado de tu cuenta. Esto no se
                puede deshacer.{' '}
                <a href="/api/export/journal" className="text-[#c9a84c] hover:underline">
                  Descarga tu diario
                </a>{' '}
                antes si quieres conservarlo.
              </p>
              <p className="rounded border border-amber-500/30 bg-amber-500/5 p-3 text-xs text-amber-200/90">
                Si te suscribiste con Google Play, eliminar la cuenta no cancela el cobro: cancélalo en Play Store →
                Pagos y suscripciones → Suscripciones.
              </p>
            </div>

            {email === undefined ? (
              <p className="text-xs uppercase tracking-widest text-slate-600">Cargando…</p>
            ) : email === null ? (
              <div className="space-y-3 border-t border-slate-800 pt-5 text-sm text-slate-300">
                <p>
                  <Link href="/login" className="font-bold text-[#c9a84c] hover:underline">
                    Inicia sesión
                  </Link>{' '}
                  y vuelve a esta página ({isNative ? 'Ajustes → Eliminar cuenta' : 'stoicom.app/eliminar-cuenta'})
                  para eliminarla tú mismo.
                </p>
                <p>
                  O escribe desde el correo de tu cuenta a{' '}
                  <a href="mailto:ayuda@stoicom.app?subject=Eliminar%20mi%20cuenta" className="text-[#c9a84c] hover:underline">
                    ayuda@stoicom.app
                  </a>{' '}
                  con el asunto «Eliminar mi cuenta». La eliminamos en un máximo de 7 días.
                </p>
              </div>
            ) : (
              <form onSubmit={handleDelete} className="space-y-3 border-t border-slate-800 pt-5">
                <p className="text-xs text-slate-500">
                  Cuenta: <span className="text-slate-300">{email}</span>
                </p>
                <label htmlFor="confirm" className="block text-xs font-bold uppercase tracking-wider text-slate-400">
                  Escribe ELIMINAR para confirmar
                </label>
                <input
                  id="confirm"
                  value={confirm}
                  onChange={(e) => setConfirm(e.target.value.toUpperCase())}
                  disabled={loading}
                  autoComplete="off"
                  className="w-full rounded border border-slate-700 bg-[#0a0a0f] px-3 py-2 text-sm text-slate-100 outline-none focus:border-red-500/60"
                />
                <button
                  type="submit"
                  disabled={loading || confirm !== 'ELIMINAR'}
                  className="w-full rounded bg-red-600 py-2.5 text-sm font-bold text-white transition-opacity hover:opacity-90 disabled:opacity-40"
                >
                  {loading ? 'Eliminando…' : 'Eliminar mi cuenta definitivamente'}
                </button>
              </form>
            )}
          </>
        )}
      </div>
    </div>
  )
}
