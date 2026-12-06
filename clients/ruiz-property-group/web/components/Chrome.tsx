'use client'
import Link from 'next/link'
import { useState } from 'react'
import { AnimatePresence, motion } from 'framer-motion'
import { Menu, Phone, X } from 'lucide-react'
import { PHONE, TEL } from '@/lib/data'

const NAV = [
  { href: '/properties/', label: 'Available Homes' },
  { href: '/we-buy-houses/', label: 'We Buy Houses' },
  { href: '/property-management/', label: 'Property Management' },
  { href: '/owners/', label: 'For Owners' },
]

export function Logo({ light = false }: { light?: boolean }) {
  return (
    <Link href="/" aria-label="Ruiz Property Group, home" className="flex items-center gap-3">
      <svg viewBox="0 0 48 52" width="36" height="39" aria-hidden="true"><path d="M24 2 46 18v32H2V18Z" fill="#B7432A" /><path d="M15 38V15h10.5c5 0 8 2.7 8 6.9 0 3.2-1.9 5.4-5 6.3L34 38h-6.2l-4.6-9H20.5v9Zm5.5-13.6h4.4c1.8 0 2.8-.9 2.8-2.4s-1-2.4-2.8-2.4h-4.4Z" fill="#fff" /></svg>
      <span className="leading-none"><b className={`block font-display text-xl tracking-tight ${light ? 'text-white' : 'text-ink'}`}>RUIZ</b><span className={`block text-[11px] font-medium tracking-wide ${light ? 'text-white/70' : 'text-ink2'}`}>Property Group</span></span>
    </Link>
  )
}

export function Header() {
  const [open, setOpen] = useState(false)
  return (
    <header className="sticky top-0 z-40 border-b border-hairline bg-canvas/90 backdrop-blur-md">
      <div className="wrap flex h-20 items-center justify-between gap-6">
        <Logo />
        <nav aria-label="Main" className="hidden items-center gap-8 lg:flex">
          {NAV.map((n) => (<Link key={n.href} href={n.href} className="text-[15px] font-medium text-ink2 transition-colors hover:text-ink">{n.label}</Link>))}
        </nav>
        <div className="hidden items-center gap-3 lg:flex">
          <a href={TEL} className="btn btn-ghost" aria-label={`Call ${PHONE}`}><Phone size={18} strokeWidth={1.5} />{PHONE}</a>
          <Link href="/#contact" className="btn btn-solid">Tell us about your property</Link>
        </div>
        <button type="button" className="grid h-11 w-11 place-items-center rounded-xl lg:hidden" aria-expanded={open} aria-controls="menu" aria-label={open ? 'Close menu' : 'Open menu'} onClick={() => setOpen(!open)}>
          {open ? <X size={24} strokeWidth={1.5} /> : <Menu size={24} strokeWidth={1.5} />}
        </button>
      </div>
      <AnimatePresence>
        {open && (
          <motion.div id="menu" initial={{ opacity: 0, y: -8 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -8 }} transition={{ duration: 0.2, ease: [0.23, 1, 0.32, 1] }} className="border-t border-hairline bg-canvas lg:hidden">
            <div className="wrap flex flex-col gap-1 py-4">
              {NAV.map((n) => (<Link key={n.href} href={n.href} onClick={() => setOpen(false)} className="rounded-xl px-2 py-3 text-lg font-medium">{n.label}</Link>))}
              <a href={TEL} className="btn btn-dark mt-2"><Phone size={18} strokeWidth={1.5} />Call {PHONE}</a>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </header>
  )
}

export function CallBar() {
  return (
    <div className="fixed inset-x-0 bottom-0 z-30 border-t border-hairline bg-canvas/95 p-3 backdrop-blur-md lg:hidden">
      <a href={TEL} className="btn btn-solid w-full"><Phone size={18} strokeWidth={1.5} />Call {PHONE}</a>
    </div>
  )
}

export function Footer() {
  return (
    <footer className="bg-bluestone pb-28 pt-16 text-white lg:pb-16">
      <div className="wrap grid gap-12 md:grid-cols-2 lg:grid-cols-4">
        <div className="lg:col-span-1">
          <Logo light />
          <p className="mt-5 max-w-xs text-sm text-white/70">Buying, renovating and managing homes across the New York tri-state area.</p>
          <a href={TEL} className="mt-5 inline-flex min-h-11 items-center gap-2 text-lg font-semibold"><Phone size={18} strokeWidth={1.5} />{PHONE}</a>
        </div>
        <FooterCol title="Homes" links={[['Available homes', '/properties/'], ['We buy houses', '/we-buy-houses/']]} />
        <FooterCol title="Owners" links={[['Property management', '/property-management/'], ['For owners', '/owners/']]} />
        <FooterCol title="Company" links={[['Get in touch', '/#contact']]} />
      </div>
      <div className="wrap mt-14 border-t border-white/15 pt-6 text-sm text-white/60">© Ruiz Property Group LLC. Listings and figures shown while this site is in preview are samples.</div>
    </footer>
  )
}
function FooterCol({ title, links }: { title: string; links: [string, string][] }) {
  return (<div><p className="font-display text-base font-semibold">{title}</p><ul className="mt-4 space-y-1">{links.map(([l, h]) => (<li key={h}><Link href={h} className="inline-flex min-h-10 items-center text-sm text-white/70 transition-colors hover:text-white">{l}</Link></li>))}</ul></div>)
}
