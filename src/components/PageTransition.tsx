'use client'

import { useEffect } from 'react'
import { motion } from 'framer-motion'
import { usePathname } from 'next/navigation'
import type { ReactNode } from 'react'

// Se pone en true tras el primer montaje en el cliente. En el servidor nunca
// cambia, así que el HTML inicial sale sin opacity:0.
let hasMounted = false

// Transición de entrada a nivel de página: un fade + leve subida al navegar.
// Se re-anima al cambiar de ruta (key = pathname), NUNCA en los re-renders
// internos de la página (buscar, filtrar, marcar) — por eso no se siente
// "saltón". Enter-only a propósito: sin salida, evita el parpadeo de
// salir-y-entrar entre páginas.
//
// La primera carga NO se anima: con initial opacity:0 el HTML del servidor
// llegaba invisible y la página quedaba en blanco hasta hidratar y correr la
// animación (en la app Android se veía la pantalla vacía).
export default function PageTransition({ children }: { children: ReactNode }) {
  const pathname = usePathname()
  useEffect(() => {
    hasMounted = true
  }, [])
  return (
    <motion.div
      key={pathname}
      initial={hasMounted ? { opacity: 0, y: 6 } : false}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3, ease: [0.22, 1, 0.36, 1] }}
    >
      {children}
    </motion.div>
  )
}
