'use client'

import { useCallback, useEffect, useState } from 'react'
import { Bell, BellOff } from 'lucide-react'
import toast from 'react-hot-toast'
import { LocalNotifications } from '@capacitor/local-notifications'
import { track } from '@/lib/analytics'
import {
  disableReminders,
  enableReminders,
  refreshRemindersIfEnabled,
  remindersAvailable,
  remindersEnabled,
} from '@/lib/native-reminders'

/**
 * Montado una vez en el layout de la app. En Android: reprograma los
 * recordatorios al abrir (por si cambiaron las horas desde la web) y abre
 * la pantalla correcta al tocar una notificación. En la web no hace nada.
 */
export function NativeRemindersSync() {
  useEffect(() => {
    if (!remindersAvailable()) return
    refreshRemindersIfEnabled()
    const handle = LocalNotifications.addListener('localNotificationActionPerformed', (event) => {
      const url = event.notification.extra?.url
      if (typeof url === 'string' && url.startsWith('/')) {
        window.location.href = url
      }
    })
    return () => {
      handle.then((h) => h.remove())
    }
  }, [])
  return null
}

/** Interruptor de recordatorios para la app Android (reemplaza a Web Push). */
export function NativeReminderToggle({ collapsed = false }: { collapsed?: boolean }) {
  const [enabled, setEnabled] = useState(false)
  const [busy, setBusy] = useState(false)

  useEffect(() => {
    remindersEnabled().then(setEnabled).catch(() => {})
  }, [])

  const toggle = useCallback(async () => {
    if (busy) return
    setBusy(true)
    try {
      if (enabled) {
        await disableReminders()
        setEnabled(false)
        track('reminders_disabled')
        toast('Recordatorios desactivados', { icon: '🔕' })
        return
      }
      const ok = await enableReminders()
      if (!ok) {
        toast.error('Activa las notificaciones de StoiCom en los ajustes del teléfono')
        return
      }
      setEnabled(true)
      track('reminders_enabled')
      toast.success('Recordatorios activados: práctica por la mañana y examen nocturno')
    } catch (err) {
      console.error('Error con los recordatorios:', err)
      toast.error('No se pudieron configurar los recordatorios')
    } finally {
      setBusy(false)
    }
  }, [busy, enabled])

  return (
    <button
      onClick={toggle}
      disabled={busy}
      title={enabled ? 'Desactivar recordatorios' : 'Activar recordatorios'}
      className={`p-2 rounded-lg bg-slate-800/10 dark:bg-slate-800/20 transition-colors flex items-center justify-center w-full ${
        enabled ? 'text-[var(--primary-gold)] hover:text-slate-500' : 'text-slate-500 hover:text-[var(--primary-gold)]'
      } ${busy ? 'opacity-50' : ''}`}
    >
      {enabled ? <Bell className="w-4 h-4" /> : <BellOff className="w-4 h-4" />}
      {!collapsed && <span className="text-xs ml-2">{enabled ? 'Recordatorios on' : 'Recordatorios off'}</span>}
    </button>
  )
}
