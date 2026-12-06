'use client'
import Link from 'next/link'
import { useRef, useState, useEffect } from 'react'
import { AnimatePresence, motion, MotionConfig, useScroll, useSpring } from 'framer-motion'
import { BedDouble, Bath, Check, ChevronDown, Phone, X, ArrowRight, Home, KeyRound, Building2 } from 'lucide-react'
import { LISTINGS, PHONE, TEL, type Listing } from '@/lib/data'

const EASE = [0.23, 1, 0.32, 1] as const

export function Motion({ children }: { children: React.ReactNode }) {
  return <MotionConfig reducedMotion="user" transition={{ duration: 0.25, ease: EASE }}>{children}</MotionConfig>
}

/* ---------- Hero quick-action card with three audiences ---------- */
export function QuickCard() {
  const tabs = [
    { id: 'find', label: 'Find a Home', icon: Home },
    { id: 'sell', label: 'Sell My House', icon: KeyRound },
    { id: 'manage', label: 'Manage Property', icon: Building2 },
  ] as const
  const [tab, setTab] = useState<(typeof tabs)[number]['id']>('find')
  return (
    <div className="card shadow-float p-3 sm:p-4">
      <div role="tablist" aria-label="What brings you here" className="relative grid grid-cols-3 gap-1 rounded-xl bg-subtle p-1">
        {tabs.map((t) => (
          <button key={t.id} role="tab" aria-selected={tab === t.id} aria-controls={`panel-${t.id}`} id={`tab-${t.id}`} onClick={() => setTab(t.id)} className="relative flex min-h-11 items-center justify-center gap-2 rounded-lg px-2 text-[13px] font-semibold sm:text-sm">
            {tab === t.id && <motion.span layoutId="tabpill" className="absolute inset-0 rounded-lg bg-surface shadow-sm" transition={{ duration: 0.25, ease: EASE }} />}
            <span className={`relative flex items-center gap-2 ${tab === t.id ? 'text-ink' : 'text-ink2'}`}>{t.label}</span>
          </button>
        ))}
      </div>
      <AnimatePresence mode="wait" initial={false}>
        <motion.div key={tab} role="tabpanel" id={`panel-${tab}`} aria-labelledby={`tab-${tab}`} initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0 }} transition={{ duration: 0.18 }} className="mt-4 grid gap-3 sm:grid-cols-2">
          {tab === 'find' && (<>
            <Field label="Looking to"><select className="input" defaultValue="any"><option value="any">Rent or buy</option><option>Rent</option><option>Buy</option></select></Field>
            <Field label="Area"><select className="input" defaultValue="any"><option value="any">Anywhere in the tri-state</option><option>New York</option><option>New Jersey</option><option>Connecticut</option></select></Field>
            <Field label="Bedrooms"><select className="input" defaultValue="any"><option value="any">Any</option><option>1+</option><option>2+</option><option>3+</option><option>4+</option></select></Field>
            <div className="flex items-end"><Link href="/properties/" className="btn btn-solid w-full">Search homes<ArrowRight size={18} strokeWidth={1.5} /></Link></div>
          </>)}
          {tab === 'sell' && (<>
            <Field label="Town or ZIP"><input className="input" placeholder="Where is the house?" autoComplete="postal-code" /></Field>
            <Field label="Condition"><select className="input" defaultValue="any"><option value="any">Any condition</option><option>Needs repairs</option><option>Vacant</option><option>Inherited</option><option>Move-in ready</option></select></Field>
            <div className="sm:col-span-2"><Link href="/#contact" className="btn btn-solid w-full">Tell us about your property<ArrowRight size={18} strokeWidth={1.5} /></Link></div>
          </>)}
          {tab === 'manage' && (<>
            <Field label="Town or ZIP"><input className="input" placeholder="Where is the property?" autoComplete="postal-code" /></Field>
            <Field label="Property type"><select className="input" defaultValue="any"><option value="any">Select type</option><option>Single-family</option><option>Multi-family</option><option>Apartment building</option><option>Condominium</option><option>Commercial</option></select></Field>
            <div className="sm:col-span-2"><Link href="/#contact" className="btn btn-dark w-full">Request a free consultation<ArrowRight size={18} strokeWidth={1.5} /></Link></div>
          </>)}
        </motion.div>
      </AnimatePresence>
    </div>
  )
}
function Field({ label, children }: { label: string; children: React.ReactNode }) {
  return <label className="block text-sm font-medium text-ink2"><span className="mb-1.5 block">{label}</span>{children}</label>
}

/* ---------- Filterable listings with slide-over drawer ---------- */
export function Listings({ limit }: { limit?: number }) {
  const [kind, setKind] = useState<'All' | 'Rental' | 'For sale'>('All')
  const [sel, setSel] = useState<Listing | null>(null)
  const list = LISTINGS.filter((l) => kind === 'All' || l.kind === kind).slice(0, limit)
  useEffect(() => {
    if (!sel) return
    const k = (e: KeyboardEvent) => e.key === 'Escape' && setSel(null)
    window.addEventListener('keydown', k); return () => window.removeEventListener('keydown', k)
  }, [sel])
  return (
    <div>
      <div className="flex flex-wrap gap-2" role="group" aria-label="Filter homes">
        {(['All', 'Rental', 'For sale'] as const).map((k) => (
          <button key={k} aria-pressed={kind === k} onClick={() => setKind(k)} className={`pill min-h-11 px-5 text-sm transition-colors ${kind === k ? 'bg-bluestone text-white' : 'bg-surface text-ink shadow-[inset_0_0_0_1px_var(--color-hairline)] hover:bg-subtle'}`}>{k === 'Rental' ? 'For rent' : k}</button>
        ))}
      </div>
      <p className="mt-4 text-sm text-ink2">Sample homes shown for the design preview.</p>
      <div className="mt-6 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
        {list.map((l) => (
          <article key={l.id} className="card group overflow-hidden transition-shadow duration-300 hover:shadow-float">
            <div className="relative aspect-[4/3] overflow-hidden">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img src={l.img} alt={`${l.title}, ${l.type.toLowerCase()}`} loading="lazy" className="img-edge h-full w-full object-cover transition-transform duration-500 group-hover:scale-[1.03]" />
              <span className={`pill absolute left-3 top-3 ${l.kind === 'Rental' ? 'bg-surface text-ink' : 'bg-brick text-white'}`}>{l.kind === 'Rental' ? 'For rent' : 'For sale'}</span>
            </div>
            <div className="p-5">
              <h3>{l.title}</h3>
              <p className="mt-1 text-sm text-ink2">{l.type} · {l.area}</p>
              <div className="mt-4 flex items-center gap-5 text-sm text-ink2 tabular">
                <span className="flex items-center gap-1.5"><BedDouble size={18} strokeWidth={1.5} />{l.beds} bed</span>
                <span className="flex items-center gap-1.5"><Bath size={18} strokeWidth={1.5} />{l.baths} bath</span>
              </div>
              <button onClick={() => setSel(l)} className="btn btn-ghost mt-5 w-full">View details</button>
            </div>
          </article>
        ))}
      </div>
      <AnimatePresence>
        {sel && (<>
          <motion.div key="bd" initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} onClick={() => setSel(null)} className="fixed inset-0 z-50 bg-ink/40" />
          <motion.aside key="dr" role="dialog" aria-modal="true" aria-label={sel.title} initial={{ x: '100%' }} animate={{ x: 0 }} exit={{ x: '100%' }} transition={{ duration: 0.32, ease: EASE }} className="fixed inset-y-0 right-0 z-50 flex w-full max-w-md flex-col overflow-y-auto bg-canvas shadow-float">
            <div className="relative aspect-[4/3] shrink-0">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img src={sel.img} alt="" className="h-full w-full object-cover" />
              <button onClick={() => setSel(null)} aria-label="Close details" className="absolute right-3 top-3 grid h-11 w-11 place-items-center rounded-full bg-surface"><X size={20} strokeWidth={1.5} /></button>
            </div>
            <div className="flex flex-1 flex-col p-6">
              <span className={`pill w-fit ${sel.kind === 'Rental' ? 'bg-subtle text-ink' : 'bg-brick text-white'}`}>{sel.kind === 'Rental' ? 'For rent' : 'For sale'}</span>
              <h3 className="mt-3 text-2xl">{sel.title}</h3>
              <p className="mt-1 text-ink2">{sel.type} · {sel.area}</p>
              <p className="mt-4">{sel.blurb}</p>
              <ul className="mt-5 space-y-2">{sel.features.map((f) => (<li key={f} className="flex items-start gap-2"><Check size={18} strokeWidth={1.5} className="mt-1 shrink-0 text-brick" />{f}</li>))}</ul>
              <div className="mt-auto grid gap-3 pt-8">
                <a href={TEL} className="btn btn-solid"><Phone size={18} strokeWidth={1.5} />Call {PHONE}</a>
                <Link href="/#contact" onClick={() => setSel(null)} className="btn btn-ghost">Ask about this home</Link>
              </div>
            </div>
          </motion.aside>
        </>)}
      </AnimatePresence>
    </div>
  )
}

/* ---------- Rental income estimator: the visitor's own inputs ---------- */
export function Estimator() {
  const [rent, setRent] = useState(3000)
  const [vac, setVac] = useState(5)
  const [fee, setFee] = useState(0)
  const annual = rent * 12
  const vacLoss = Math.round((annual * vac) / 100)
  const feeAmt = Math.round(((annual - vacLoss) * fee) / 100)
  const net = annual - vacLoss - feeAmt
  const f = (n: number) => '$' + n.toLocaleString('en-US')
  return (
    <div className="card grid gap-10 p-6 sm:p-8 lg:grid-cols-2 lg:p-10">
      <div className="space-y-7">
        <Slider id="rent" label="Monthly rent" value={rent} min={1000} max={8000} step={50} out={f(rent)} onChange={setRent} />
        <Slider id="vac" label="Vacancy allowance" value={vac} min={0} max={20} step={1} out={vac + '%'} onChange={setVac} />
        <Slider id="fee" label="Management fee you were quoted" value={fee} min={0} max={20} step={0.5} out={fee + '%'} onChange={setFee} />
        <p className="text-sm text-ink2">Move the sliders to your own numbers. Nothing here is a quote.</p>
      </div>
      <div className="rounded-2xl bg-subtle p-6 sm:p-8">
        <dl className="space-y-3 tabular">
          <Row k="Rent over a year" v={f(annual)} />
          <Row k="Lost to vacancy" v={'−' + f(vacLoss)} />
          <Row k="Management fee" v={'−' + f(feeAmt)} />
          <div className="border-t border-hairline pt-4"><Row k="Left before repairs and taxes" v={f(net)} big /></div>
        </dl>
        <Link href="/property-management/" className="btn btn-dark mt-7 w-full">See how we manage a property</Link>
      </div>
    </div>
  )
}
function Row({ k, v, big }: { k: string; v: string; big?: boolean }) {
  return <div className="flex items-baseline justify-between gap-4"><dt className="text-ink2">{k}</dt><dd className={big ? 'font-display text-3xl font-semibold' : 'font-semibold'}>{v}</dd></div>
}
function Slider({ id, label, value, min, max, step, out, onChange }: { id: string; label: string; value: number; min: number; max: number; step: number; out: string; onChange: (n: number) => void }) {
  return (
    <div>
      <div className="flex items-baseline justify-between"><label htmlFor={id} className="font-medium">{label}</label><output htmlFor={id} className="font-display text-lg font-semibold tabular">{out}</output></div>
      <input id={id} type="range" min={min} max={max} step={step} value={value} onChange={(e) => onChange(Number(e.target.value))} className="mt-3 h-11 w-full cursor-pointer accent-[#B7432A]" />
    </div>
  )
}

/* ---------- The one scroll moment: process line that draws as you scroll ---------- */
export function Process({ steps }: { steps: { t: string; d: string }[] }) {
  const ref = useRef<HTMLOListElement>(null)
  const { scrollYProgress } = useScroll({ target: ref, offset: ['start 75%', 'end 55%'] })
  const h = useSpring(scrollYProgress, { stiffness: 120, damping: 28, mass: 0.4 })
  return (
    <ol ref={ref} className="relative space-y-10 pl-14 sm:pl-16">
      <span className="absolute bottom-2 left-[19px] top-2 w-0.5 bg-hairline sm:left-[23px]" aria-hidden="true" />
      <motion.span className="absolute left-[19px] top-2 w-0.5 origin-top bg-brick sm:left-[23px]" style={{ scaleY: h, bottom: 8 }} aria-hidden="true" />
      {steps.map((s, i) => (
        <li key={s.t} className="relative">
          <span className="absolute -left-14 grid h-10 w-10 place-items-center rounded-full bg-bluestone font-display font-semibold text-white tabular sm:-left-16 sm:h-12 sm:w-12">{i + 1}</span>
          <h3>{s.t}</h3><p className="mt-1 max-w-xl text-ink2">{s.d}</p>
        </li>
      ))}
    </ol>
  )
}

/* ---------- Accordion ---------- */
export function Accordion({ items }: { items: { q: string; a: string }[] }) {
  const [open, setOpen] = useState<number | null>(0)
  return (
    <div className="divide-y divide-hairline rounded-2xl bg-surface shadow-[0_0_0_1px_var(--color-hairline)]">
      {items.map((it, i) => (
        <div key={it.q}>
          <button aria-expanded={open === i} aria-controls={`acc-${i}`} onClick={() => setOpen(open === i ? null : i)} className="flex min-h-14 w-full items-center justify-between gap-4 px-5 py-4 text-left font-display text-lg font-semibold">
            {it.q}<ChevronDown size={20} strokeWidth={1.5} className={`shrink-0 transition-transform duration-200 ${open === i ? 'rotate-180' : ''}`} />
          </button>
          <AnimatePresence initial={false}>
            {open === i && (<motion.div id={`acc-${i}`} initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }} transition={{ duration: 0.28, ease: EASE }} className="overflow-hidden"><p className="px-5 pb-5 text-ink2">{it.a}</p></motion.div>)}
          </AnimatePresence>
        </div>
      ))}
    </div>
  )
}

/* ---------- Contact form (preview: no server yet) ---------- */
export function ContactForm() {
  const [sent, setSent] = useState(false)
  return (
    <form onSubmit={(e) => { e.preventDefault(); setSent(true) }} className="card grid gap-4 p-6 sm:p-8" aria-live="polite">
      {sent ? (
        <motion.div initial={{ opacity: 0, scale: 0.96 }} animate={{ opacity: 1, scale: 1 }} className="py-10 text-center">
          <span className="mx-auto grid h-14 w-14 place-items-center rounded-full bg-brick text-white"><Check size={28} strokeWidth={1.5} /></span>
          <h3 className="mt-4">Thanks, this is a preview</h3>
          <p className="mt-1 text-ink2">The live form will reach Luigi directly. For now, call <a className="font-semibold text-ink underline" href={TEL}>{PHONE}</a>.</p>
        </motion.div>
      ) : (<>
        <div className="grid gap-4 sm:grid-cols-2">
          <Field label="Name"><input required className="input" autoComplete="name" /></Field>
          <Field label="Phone"><input required type="tel" className="input" autoComplete="tel" /></Field>
        </div>
        <Field label="Email"><input type="email" className="input" autoComplete="email" /></Field>
        <Field label="I want to"><select className="input"><option>Sell a house</option><option>Have my property managed</option><option>Find a home</option><option>Something else</option></select></Field>
        <Field label="Tell us about your property"><textarea rows={4} className="input" /></Field>
        <button className="btn btn-solid" type="submit">Send</button>
      </>)}
    </form>
  )
}
