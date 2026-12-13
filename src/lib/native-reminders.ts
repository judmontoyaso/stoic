'use client'

import { Capacitor } from '@capacitor/core'
import { LocalNotifications } from '@capacitor/local-notifications'
import { Preferences } from '@capacitor/preferences'
import { getMyPrefs } from '@/lib/db/prefs'

// Recordatorios diarios de la app Android con notificaciones LOCALES.
//
// Web Push no existe dentro del WebView de Android, así que en la app el
// recordatorio lo programa el propio teléfono: no depende del servidor, de
// FCM ni de la conexión, y sale a la hora local del dispositivo. Las horas
// son las mismas de Preferencias (morning_hour / evening_hour).

const MORNING_ID = 101
const EVENING_ID = 102
const ENABLED_KEY = 'stoicom_reminders_enabled'

export function remindersAvailable(): boolean {
  return Capacitor.isNativePlatform() && Capacitor.isPluginAvailable('LocalNotifications')
}

export async function remindersEnabled(): Promise<boolean> {
  if (!remindersAvailable()) return false
  const { value } = await Preferences.get({ key: ENABLED_KEY })
  if (value !== 'true') return false
  const perm = await LocalNotifications.checkPermissions()
  return perm.display === 'granted'
}

/** Reprograma los dos recordatorios con las horas guardadas en Preferencias. */
export async function scheduleDailyReminders(): Promise<void> {
  const prefs = await getMyPrefs()
  await LocalNotifications.cancel({ notifications: [{ id: MORNING_ID }, { id: EVENING_ID }] })
  await LocalNotifications.schedule({
    notifications: [
      {
        id: MORNING_ID,
        title: 'Tu práctica de hoy te espera',
        body: 'Cinco minutos para entrenar cómo respondes, no cómo reaccionas.',
        schedule: { on: { hour: prefs.morning_hour, minute: 0 }, allowWhileIdle: true },
        extra: { url: '/today' },
      },
      {
        id: EVENING_ID,
        title: 'Examen nocturno',
        body: '¿Qué hiciste bien hoy? ¿Qué harás distinto mañana?',
        schedule: { on: { hour: prefs.evening_hour, minute: 0 }, allowWhileIdle: true },
        extra: { url: '/journal' },
      },
    ],
  })
}

/** Pide permiso y activa. Devuelve false si el usuario negó el permiso. */
export async function enableReminders(): Promise<boolean> {
  const perm = await LocalNotifications.requestPermissions()
  if (perm.display !== 'granted') return false
  await scheduleDailyReminders()
  await Preferences.set({ key: ENABLED_KEY, value: 'true' })
  return true
}

export async function disableReminders(): Promise<void> {
  await LocalNotifications.cancel({ notifications: [{ id: MORNING_ID }, { id: EVENING_ID }] })
  await Preferences.set({ key: ENABLED_KEY, value: 'false' })
}

/** Tras cambiar las horas en Preferencias: reprograma si están activos. */
export async function refreshRemindersIfEnabled(): Promise<void> {
  try {
    if (await remindersEnabled()) await scheduleDailyReminders()
  } catch (err) {
    console.error('No se pudieron reprogramar los recordatorios:', err)
  }
}
