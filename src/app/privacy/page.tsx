import Link from 'next/link'

export const metadata = {
  title: 'Política de Privacidad · StoiCom',
}

// Página pública (listada en el proxy): visible sin sesión.

const UPDATED = '13 de diciembre de 2026'

export default function PrivacyPage() {
  return (
    <div className="max-w-2xl mx-auto px-4 py-10 space-y-6 text-sm leading-relaxed text-[var(--foreground)]">
      <div>
        <h1 className="text-2xl font-black tracking-wide">Política de Privacidad</h1>
        <p className="text-xs text-slate-500 mt-1">Última actualización: {UPDATED}</p>
      </div>

      <section className="space-y-2">
        <h2 className="font-bold text-base">1. Qué datos guardamos</h2>
        <ul className="list-disc pl-5 space-y-1">
          <li><span className="font-semibold">Cuenta:</span> tu correo y nombre de tu cuenta de Google (no vemos tu contraseña).</li>
          <li><span className="font-semibold">Progreso:</span> qué días del programa completas, retos y fechas de inicio.</li>
          <li><span className="font-semibold">Diario:</span> las entradas que escribes, incluido tu estado de ánimo si lo registras.</li>
          <li><span className="font-semibold">Preferencias:</span> zona horaria, horarios de correo y suscripciones de notificaciones push.</li>
          <li><span className="font-semibold">Uso:</span> eventos básicos de producto (p. ej. &ldquo;completó un día&rdquo;, &ldquo;guardó una entrada&rdquo;) para mejorar la aplicación. La app no muestra publicidad. Sobre la medición de anuncios en el sitio web, mira la sección 6.</li>
          <li><span className="font-semibold">Voz (opcional):</span> si usas el dictado, la grabación se envía para transcribirla y <span className="font-semibold">no se almacena</span>: guardamos únicamente el texto resultante dentro de tu diario, más los minutos consumidos para aplicar el tope mensual. Si usas la medición de voz, guardamos la transcripción y los números de cada medición (muletillas, palabras por minuto, silencios largos) para compararlas; puedes borrar cada medición cuando quieras.</li>
        </ul>
      </section>

      <section className="space-y-2">
        <h2 className="font-bold text-base">2. Para qué los usamos</h2>
        <p>
          Exclusivamente para prestarte el servicio: mostrar tu progreso, enviarte
          tus correos y notificaciones diarias, y generar tu contenido personalizado.
          No vendemos tus datos. La única excepción a &ldquo;no compartir&rdquo; es la
          medición de anuncios del sitio web, explicada en la sección 6; la app de
          Android no envía nada a plataformas de publicidad.
        </p>
      </section>

      <section className="space-y-2">
        <h2 className="font-bold text-base">3. Inteligencia artificial y transferencia internacional</h2>
        <p>
          Dos funciones envían texto o audio tuyo a proveedores fuera de Colombia.
          Te lo detallamos porque la Ley 1581 exige que sepas a dónde va tu
          información antes de que salga:
        </p>
        <ul className="list-disc pl-5 space-y-1">
          <li>
            <span className="font-semibold">Lecciones y lectura de tu diario (DeepSeek).</span>{' '}
            Para escribir tu lección diaria enviamos los datos del ejercicio. Para la
            lectura mensual de tu diario —que solo se genera cuando tú la pides—
            enviamos las entradas de ese mes. Se procesan para devolverte el
            resultado y no las usamos para entrenar modelos.
          </li>
          <li>
            <span className="font-semibold">Dictado y medición de voz (Deepgram).</span> Son
            opcionales y están desactivados hasta que los autorices de forma expresa
            dentro de la aplicación. Al autorizarlos, el audio que grabes se envía a
            Deepgram únicamente para convertirlo en texto. Puedes usar el diario
            escribiendo a mano y no perderás ninguna función.
          </li>
        </ul>
        <p>
          Ambos proveedores tratan los datos por cuenta nuestra y no los emplean para
          entrenar sus modelos. Si prefieres no usarlas, la lectura del diario no se
          genera sola y el dictado no se activa sin tu autorización.
        </p>
      </section>

      <section className="space-y-2">
        <h2 className="font-bold text-base">4. Dónde viven tus datos</h2>
        <p>
          Usamos proveedores de infraestructura estándar: Supabase (base de datos y
          autenticación), Vercel (alojamiento), Resend (envío de correo) y, si te
          suscribes desde la app de Android, Google Play y RevenueCat (cobro y estado
          de la suscripción; nunca vemos los datos de tu tarjeta). Cada uno
          procesa solo lo necesario para su función. Tus datos de progreso y diario
          están protegidos por aislamiento por usuario (Row Level Security): ninguna
          otra cuenta puede leerlos.
        </p>
      </section>

      <section className="space-y-2">
        <h2 className="font-bold text-base">5. Tus derechos</h2>
        <p>
          Conforme a la Ley 1581 de 2012 (Colombia) y, si aplica, el RGPD europeo,
          puedes solicitar acceso, corrección o eliminación de tus datos en cualquier
          momento. Borrar tu cuenta elimina en cascada tu progreso, diario,
          preferencias y suscripciones. Escríbenos al correo desde el que recibes las
          notificaciones del servicio y respondemos en un máximo de 15 días hábiles.
        </p>
      </section>

      <section className="space-y-2">
        <h2 className="font-bold text-base">6. Cookies</h2>
        <p>
          La app de Android solo usa las cookies estrictamente necesarias para
          mantener tu sesión iniciada. No carga rastreadores de terceros.
        </p>
        <p>
          El sitio web stoicom.app usa además el Pixel de TikTok para medir si
          nuestros anuncios en TikTok funcionan: registra las visitas a la página y
          acciones como dejar tu correo, iniciar un pago o completarlo. Cuando haces
          una de esas acciones en la web, le enviamos a TikTok tu correo cifrado con
          un hash (SHA-256), no en texto plano, para atribuir la conversión al
          anuncio. TikTok trata esos datos según su propia política de privacidad.
          Si no quieres esta medición, bloquea las cookies de terceros en tu
          navegador o usa la app de Android, que no la tiene.
        </p>
      </section>

      <div className="pt-4 border-t border-[var(--border-color)] flex gap-4 text-xs">
        <Link href="/terms" className="text-[var(--primary-gold)] hover:underline">Términos de Servicio</Link>
        <Link href="/login" className="text-slate-500 hover:underline">Volver al inicio</Link>
      </div>
    </div>
  )
}
