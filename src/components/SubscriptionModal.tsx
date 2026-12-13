'use client'

import { useState, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { X, Check, Sparkles, ShieldCheck, Crown } from 'lucide-react'
import { useIsNativeApp } from '@/hooks/useIsNativeApp'
import type { PurchasesPackage } from '@revenuecat/purchases-capacitor'
import toast from 'react-hot-toast'
import {
  getSubscriptionOfferings,
  purchaseSubscription,
  restoreGooglePurchases,
  waitForAccessApproval,
} from '@/lib/revenuecat'
import { copLabel, usdLabel, copMonthlyLabel, usdMonthlyLabel } from '@/lib/pricing'

interface SubscriptionModalProps {
  isOpen: boolean
  onClose: () => void
  onSuccess?: () => void
}

export default function SubscriptionModal({ isOpen, onClose, onSuccess }: SubscriptionModalProps) {
  const [selectedPlan, setSelectedPlan] = useState<'annual' | 'monthly'>('annual')
  const [loading, setLoading] = useState(false)
  const [packages, setPackages] = useState<PurchasesPackage[]>([])
  const isAndroid = useIsNativeApp()

  // Precio que cobra Play (moneda y monto locales del usuario). Play exige
  // mostrar el precio real; los de pricing.ts quedan solo como respaldo
  // mientras cargan los paquetes.
  const annualPkg = packages.find((p) => p.packageType === 'ANNUAL' || p.identifier.includes('annual'))
  const monthlyPkg = packages.find((p) => p.packageType === 'MONTHLY' || p.identifier.includes('month'))
  const annualPrice: string | undefined = annualPkg?.product?.priceString
  const monthlyPrice: string | undefined = monthlyPkg?.product?.priceString

  // La compra ya pasó en Play; el acceso llega cuando el webhook aprueba.
  const finishWithAccess = async (okMessage: string) => {
    const approved = await waitForAccessApproval()
    if (approved) {
      toast.success(okMessage, { icon: '🏛️' })
      if (onSuccess) onSuccess()
      onClose()
      window.location.href = '/today'
    } else {
      toast('Pago recibido. Tu acceso se activa en unos minutos; vuelve a abrir la app.', { icon: '⏳', duration: 8000 })
      onClose()
    }
  }

  useEffect(() => {
    if (isOpen && isAndroid) {
      getSubscriptionOfferings().then((offerings) => {
        if (offerings?.current?.availablePackages) {
          setPackages(offerings.current.availablePackages)
        }
      })
    }
  }, [isOpen, isAndroid])

  const handleSubscribe = async () => {
    setLoading(true)

    // Si estamos en la app Android nativa: Google Play Billing con RevenueCat
    if (isAndroid) {
      const pkg = selectedPlan === 'annual' ? annualPkg : monthlyPkg

      if (!pkg) {
        toast.error('Cargando paquetes de Google Play...')
        setLoading(false)
        return
      }

      const res = await purchaseSubscription(pkg)

      if (res.success) {
        await finishWithAccess('¡Bienvenido a StoiCom Premium!')
        setLoading(false)
        return
      }
      setLoading(false)
      if (res.error && !res.error.includes('cancelada')) {
        toast.error(res.error)
      }
      return
    }

    // Si estamos en la Web: ir a pasarela web (Mercado Pago o Lemon Squeezy)
    window.location.href = '/landing#precios'
    setLoading(false)
  }

  const handleRestore = async () => {
    setLoading(true)
    const { success, isPremium } = await restoreGooglePurchases()
    if (success && isPremium) {
      await finishWithAccess('Suscripción restaurada con éxito')
      setLoading(false)
    } else {
      setLoading(false)
      toast('No se encontraron compras activas en esta cuenta de Google', { icon: 'ℹ️' })
    }
  }

  if (!isOpen) return null

  return (
    <AnimatePresence>
      <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/80 backdrop-blur-md">
        <motion.div
          initial={{ opacity: 0, scale: 0.95, y: 20 }}
          animate={{ opacity: 1, scale: 1, y: 0 }}
          exit={{ opacity: 0, scale: 0.95, y: 20 }}
          className="relative w-full max-w-md overflow-hidden rounded-2xl border border-[#c9a84c]/30 bg-[#111116] p-6 text-slate-100 shadow-2xl"
        >
          {/* Botón Cerrar */}
          <button
            onClick={onClose}
            className="absolute top-4 right-4 rounded-full p-1.5 text-slate-400 hover:bg-slate-800 hover:text-slate-100 transition-colors"
          >
            <X className="w-5 h-5" />
          </button>

          {/* Encabezado */}
          <div className="text-center space-y-2 pt-2">
            <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-full bg-[#c9a84c]/15 text-[#c9a84c] border border-[#c9a84c]/40">
              <Crown className="w-6 h-6" />
            </div>
            <h2 className="text-2xl font-black tracking-wide text-slate-100">
              Desbloquea el Método StoiCom
            </h2>
            <p className="text-xs text-slate-400">
              Empieza hoy con <strong className="text-[#c9a84c]">7 días de prueba gratis</strong>. Cancela en cualquier momento.
            </p>
          </div>

          {/* Selector de Planes */}
          <div className="mt-6 space-y-3">
            {/* Opción Anual */}
            <div
              onClick={() => setSelectedPlan('annual')}
              className={`relative cursor-pointer rounded-xl border p-4 transition-all ${
                selectedPlan === 'annual'
                  ? 'border-[#c9a84c] bg-[#c9a84c]/10 shadow-[0_0_20px_rgba(201,168,76,0.15)]'
                  : 'border-slate-800 bg-[#0d0d12] hover:border-slate-700'
              }`}
            >
              <div className="absolute -top-2.5 right-4 rounded-full bg-[#c9a84c] px-2.5 py-0.5 text-[9px] font-black uppercase text-[#0a0a0f] tracking-widest">
                Ahorra 58% · 7 Días Gratis
              </div>
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-bold text-slate-100">Plan Anual</p>
                  <p className="text-xs text-slate-400">
                    7 días gratis, luego {annualPrice ?? `${copLabel} COP (${usdLabel} USD)`} / año
                  </p>
                </div>
                <div className="text-right">
                  <span className="text-lg font-black text-[#c9a84c]">{annualPrice ?? `~${usdLabel}`}/año</span>
                </div>
              </div>
            </div>

            {/* Opción Mensual */}
            <div
              onClick={() => setSelectedPlan('monthly')}
              className={`cursor-pointer rounded-xl border p-4 transition-all ${
                selectedPlan === 'monthly'
                  ? 'border-[#c9a84c] bg-[#c9a84c]/10 shadow-[0_0_20px_rgba(201,168,76,0.15)]'
                  : 'border-slate-800 bg-[#0d0d12] hover:border-slate-700'
              }`}
            >
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-bold text-slate-100">Plan Mensual</p>
                  <p className="text-xs text-slate-400">Flexibilidad total, sin compromiso</p>
                </div>
                <div className="text-right">
                  <span className="text-base font-bold text-slate-200">{monthlyPrice ?? usdMonthlyLabel}/mes</span>
                  {!monthlyPrice && <p className="text-[10px] text-slate-400">{copMonthlyLabel} COP</p>}
                </div>
              </div>
            </div>
          </div>

          {/* Beneficios Incluidos */}
          <ul className="mt-5 space-y-2 text-xs text-slate-300">
            <li className="flex items-center gap-2">
              <Check className="w-4 h-4 text-[#c9a84c] shrink-0" />
              <span>Los 3 Tracks de comunicación estoica (210 prácticas diarias)</span>
            </li>
            <li className="flex items-center gap-2">
              <Check className="w-4 h-4 text-[#c9a84c] shrink-0" />
              <span>Diario nocturno de Séneca con dictado por voz y análisis de IA</span>
            </li>
            <li className="flex items-center gap-2">
              <Check className="w-4 h-4 text-[#c9a84c] shrink-0" />
              <span>Métricas de progreso, hábitos de asertividad y retos semanales</span>
            </li>
            <li className="flex items-center gap-2">
              <Check className="w-4 h-4 text-[#c9a84c] shrink-0" />
              <span>Sincronización multi-dispositivo (Android, Web y PC)</span>
            </li>
          </ul>

          {/* CTA Principal */}
          <button
            onClick={handleSubscribe}
            disabled={loading}
            className="mt-6 w-full rounded-xl py-3.5 text-center text-sm font-black uppercase tracking-wider text-[#0a0a0f] transition-all hover:opacity-95 disabled:opacity-50"
            style={{ background: '#c9a84c' }}
          >
            {loading ? 'Procesando...' : selectedPlan === 'annual' ? 'Comenzar 7 Días Gratis' : 'Suscribirme Ahora'}
          </button>

          {/* Footer de Seguridad y Restauración */}
          <div className="mt-4 flex items-center justify-between text-[11px] text-slate-500">
            <div className="flex items-center gap-1">
              <ShieldCheck className="w-3.5 h-3.5 text-[#c9a84c]" />
              <span>Google Play Billing seguro</span>
            </div>
            {isAndroid && (
              <button
                type="button"
                onClick={handleRestore}
                className="underline hover:text-slate-300"
              >
                Restaurar compras
              </button>
            )}
          </div>
        </motion.div>
      </div>
    </AnimatePresence>
  )
}
