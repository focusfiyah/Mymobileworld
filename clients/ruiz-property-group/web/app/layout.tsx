import type { Metadata } from 'next'
import '@fontsource-variable/plus-jakarta-sans'
import '@fontsource-variable/inter'
import './globals.css'
import { Header, Footer, CallBar } from '@/components/Chrome'
import { Motion } from '@/components/Interactive'

export const metadata: Metadata = {
  title: 'Ruiz Property Group | Buy, renovate, manage',
  description: 'Ruiz Property Group buys, renovates and manages homes across the New York tri-state area. Call (516) 233-0110.',
  robots: { index: false, follow: false },
}
export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <a href="#main" className="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-50 focus:rounded-lg focus:bg-surface focus:p-3">Skip to content</a>
        <Motion><Header /><main id="main" className="pb-20 lg:pb-0">{children}</main><Footer /><CallBar /></Motion>
      </body>
    </html>
  )
}
