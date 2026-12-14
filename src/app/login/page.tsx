'use client'

import { Suspense, useEffect, useState } from 'react'
import { useRouter, useSearchParams } from 'next/navigation'
import { Loader2, Mail, ArrowRight, KeyRound } from 'lucide-react'
import toast from 'react-hot-toast'
import { Capacitor } from '@capacitor/core'
import { signInWithGoogle, requestEmailOtp, verifyEmailOtp } from '@/lib/auth-service'

const OAUTH_ERRORS: Record<string, string> = {
  oauth: 'Error al iniciar sesión con Google. Intenta de nuevo.',
  sin_codigo: 'Google no devolvió el código de sesión. Intenta de nuevo.',
}

export default function LoginPage() {
  return (
    <Suspense>
      <LoginForm />
    </Suspense>
  )
}

function LoginForm() {
  const router = useRouter()
  const searchParams = useSearchParams()
  const [googleLoading, setGoogleLoading] = useState(false)
  const [authMode, setAuthMode] = useState<'google' | 'otp'>('google')
  const [email, setEmail] = useState('')
  const [otpCode, setOtpCode] = useState('')
  const [otpStep, setOtpStep] = useState<'email' | 'code'>('email')
  const [otpLoading, setOtpLoading] = useState(false)

  useEffect(() => {
    const error = searchParams.get('error')
    if (error) toast.error(OAUTH_ERRORS[error] || 'Error de autenticación')
  }, [searchParams])

  const intent = searchParams.get('intent')

  const handleGoogleLogin = async () => {
    setGoogleLoading(true)
    try {
      const res = await signInWithGoogle()
      if (!res.success && res.error) {
        toast.error(res.error)
      } else if (res.success) {
        toast.success('Sesión iniciada con éxito')
        // En la app no hay Mercado Pago: el proxy lleva al paywall de Play
        if (intent === 'mercadopago' && !Capacitor.isNativePlatform()) {
          router.push('/landing#precios')
        } else {
          router.push('/today')
        }
      }
    } catch (err) {
      console.error(err)
      toast.error('Error al conectar con Google')
    } finally {
      setGoogleLoading(false)
    }
  }

  const handleSendOtp = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!email || !email.includes('@')) {
      toast.error('Ingresa un correo electrónico válido')
      return
    }
    setOtpLoading(true)
    const res = await requestEmailOtp(email)
    setOtpLoading(false)
    if (res.success) {
      toast.success('Código de 6 dígitos enviado a tu correo')
      setOtpStep('code')
    } else {
      toast.error(res.error || 'Error al enviar el código')
    }
  }

  const handleVerifyOtp = async (e: React.FormEvent) => {
    e.preventDefault()
    if (otpCode.length < 6) {
      toast.error('Ingresa los 6 dígitos del código')
      return
    }
    setOtpLoading(true)
    const res = await verifyEmailOtp(email, otpCode)
    setOtpLoading(false)
    if (res.success) {
      toast.success('¡Bienvenido!')
      router.push('/today')
    } else {
      toast.error(res.error || 'Código incorrecto o vencido')
    }
  }

  return (
    <div className="flex flex-col items-center justify-center min-h-screen p-4 bg-[#0a0a0f] text-slate-100">
      <div className="w-full max-w-sm p-6 bg-[#111116] border border-[#c9a84c]/25 rounded-xl shadow-2xl space-y-6">

        {/* Branding & Logo */}
        <div className="text-center space-y-2">
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img
            src="/sculpture.png"
            alt="Escultura Estoica"
            className="w-20 h-20 mx-auto rounded-full object-cover border-2 border-[#c9a84c]/40 shadow-sm"
          />
          <h1 className="text-xl font-black tracking-wider text-slate-100 mt-2">
            Stoi<span className="text-[#c9a84c]">Com</span>
          </h1>
          <p className="text-[11px] text-slate-400 uppercase tracking-widest font-semibold">
            Entrenamiento Estoico y Comunicación
          </p>
        </div>

        {/* Botón Google (Nativo en Android / Popup en Web) */}
        <button
          onClick={handleGoogleLogin}
          disabled={googleLoading}
          className="w-full flex items-center justify-center gap-3 py-3 rounded-lg border border-slate-700 bg-[#16161d] text-sm font-bold text-slate-100 hover:border-[#c9a84c]/50 transition-all disabled:opacity-50"
        >
          {googleLoading ? (
            <Loader2 className="w-4 h-4 animate-spin text-[#c9a84c]" />
          ) : (
            <svg className="w-4 h-4" viewBox="0 0 24 24" aria-hidden="true">
              <path fill="#4285F4" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92a5.06 5.06 0 0 1-2.2 3.32v2.77h3.57c2.08-1.92 3.27-4.74 3.27-8.1z"/>
              <path fill="#34A853" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/>
              <path fill="#FBBC05" d="M5.84 14.1c-.22-.66-.35-1.36-.35-2.1s.13-1.44.35-2.1V7.06H2.18A10.96 10.96 0 0 0 1 12c0 1.78.43 3.45 1.18 4.94l3.66-2.84z"/>
              <path fill="#EA4335" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.06l3.66 2.84c.87-2.6 3.3-4.52 6.16-4.52z"/>
            </svg>
          )}
          Continuar con Google
        </button>

        {/* Separador */}
        <div className="relative flex items-center justify-center">
          <div className="w-full border-t border-slate-800" />
          <span className="absolute bg-[#111116] px-3 text-[10px] uppercase tracking-wider text-slate-500">
            o con tu correo
          </span>
        </div>

        {/* Opción Código de 6 Dígitos por Email */}
        {otpStep === 'email' ? (
          <form onSubmit={handleSendOtp} className="space-y-3">
            <div className="space-y-1">
              <label htmlFor="email-input" className="text-xs text-slate-400">
                Recibir código de acceso
              </label>
              <div className="relative">
                <input
                  id="email-input"
                  type="email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  placeholder="tu@correo.com"
                  required
                  className="w-full rounded-lg border border-slate-800 bg-[#0d0d12] px-3.5 py-2.5 text-xs text-slate-100 placeholder:text-slate-600 focus:border-[#c9a84c]/60 focus:outline-none"
                />
              </div>
            </div>
            <button
              type="submit"
              disabled={otpLoading}
              className="w-full flex items-center justify-center gap-2 py-2.5 rounded-lg border border-slate-700 bg-transparent text-xs font-bold text-slate-300 hover:text-slate-100 hover:border-slate-600 transition-colors disabled:opacity-50"
            >
              {otpLoading ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <Mail className="w-3.5 h-3.5" />}
              Enviar código de 6 dígitos
            </button>
          </form>
        ) : (
          <form onSubmit={handleVerifyOtp} className="space-y-3">
            <div className="space-y-1 text-center">
              <label htmlFor="otp-input" className="text-xs text-slate-400">
                Código enviado a <strong className="text-slate-200">{email}</strong>
              </label>
              <input
                id="otp-input"
                type="text"
                maxLength={6}
                value={otpCode}
                onChange={(e) => setOtpCode(e.target.value.replace(/\D/g, ''))}
                placeholder="123456"
                required
                className="w-full text-center tracking-[0.5em] text-lg font-mono rounded-lg border border-[#c9a84c]/50 bg-[#0d0d12] px-3.5 py-2.5 text-slate-100 focus:border-[#c9a84c] focus:outline-none"
              />
            </div>
            <button
              type="submit"
              disabled={otpLoading}
              className="w-full flex items-center justify-center gap-2 py-2.5 rounded-lg bg-[#c9a84c] text-[#0a0a0f] text-xs font-bold uppercase tracking-wider hover:opacity-90 transition-opacity disabled:opacity-50"
            >
              {otpLoading ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <KeyRound className="w-3.5 h-3.5" />}
              Verificar y Entrar
            </button>
            <button
              type="button"
              onClick={() => { setOtpStep('email'); setOtpCode('') }}
              className="w-full text-center text-[10px] text-slate-500 hover:text-slate-300 underline"
            >
              Cambiar correo
            </button>
          </form>
        )}

        <p className="text-[10px] text-slate-500 text-center leading-relaxed">
          Al continuar aceptas los{' '}
          <a href="/terms" className="text-[#c9a84c] hover:underline">Términos de Servicio</a>
          {' '}y la{' '}
          <a href="/privacy" className="text-[#c9a84c] hover:underline">Política de Privacidad</a>.
        </p>

        {/* Memento Mori Footer */}
        <div className="text-center pt-2 border-t border-slate-800/80">
          <p className="text-[9px] text-slate-500 uppercase tracking-widest font-black">
            Memento Mori · Carpe Diem
          </p>
        </div>

      </div>
    </div>
  )
}
