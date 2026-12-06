import Link from 'next/link'
import { ArrowRight, ClipboardCheck, Hammer, Wallet, Users } from 'lucide-react'
import { QuickCard, Listings, Estimator, Process, ContactForm } from '@/components/Interactive'
import { Photo, Head, Checks } from '@/components/Bits'
import { PHONE, TEL } from '@/lib/data'

const SERVICES = [
  { icon: Wallet, t: 'Rent collection', d: 'We track payments and expenses and send you clear financial reports.' },
  { icon: Hammer, t: 'Maintenance and repairs', d: 'Small problems get fixed before they become expensive ones.' },
  { icon: ClipboardCheck, t: 'Regular inspections', d: 'We see how your property is holding up and catch issues early.' },
  { icon: Users, t: 'Tenant relations', d: 'One point of contact for your tenants, answered quickly and respectfully.' },
]
const STEPS = [
  { t: 'Find the opportunity', d: 'We look for properties with potential: homes that need repairs, updates or a full transformation.' },
  { t: 'Evaluate the property', d: 'We assess its condition, the renovation needed and its investment potential.' },
  { t: 'Purchase the property', d: 'We work toward a purchase agreement that makes sense for both the property and the seller.' },
  { t: 'Renovate and improve', d: 'We coordinate the repairs and improvements that raise function, appearance and market appeal.' },
  { t: 'Transform and resell', d: 'We prepare the finished home and connect with buyers who want a move-in-ready house.' },
]
export default function Home() {
  return (<>
    <section className="section pt-12 lg:pt-20">
      <div className="wrap grid items-center gap-12 lg:grid-cols-12">
        <div className="lg:col-span-6">
          <h1>Homes bought, renovated and managed, the right way.</h1>
          <p className="mt-6 max-w-xl text-lg text-ink2">Ruiz Property Group works across the New York tri-state area. Selling a house, renting one or handing over your property, you deal with one dependable team.</p>
          <div className="mt-8"><QuickCard /></div>
        </div>
        <div className="relative lg:col-span-6">
          <Photo src="/img/hero.jpg" alt="Brownstone homes on a tree-lined New York street" ratio="aspect-[4/3] lg:aspect-[4/5]" />
          <div className="card absolute -bottom-6 left-4 right-4 flex flex-col gap-3 p-4 shadow-float sm:left-auto sm:right-6 sm:w-80">
            <p className="font-display font-semibold">Serving the New York tri-state area</p>
            <a href={TEL} className="btn btn-dark whitespace-nowrap text-sm">Call {PHONE}</a>
          </div>
        </div>
      </div>
    </section>

    <section className="pb-20"><div className="wrap">
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {SERVICES.map((s) => (<div key={s.t} className="rounded-2xl bg-subtle p-6"><s.icon size={26} strokeWidth={1.5} className="text-brick" /><h2 className="mt-5 !text-xl !tracking-tight">{s.t}</h2><p className="mt-2 text-sm text-ink2">{s.d}</p></div>))}
      </div>
    </div></section>

    <section className="section bg-surface" id="homes"><div className="wrap">
      <Head title="Available homes" sub="Rentals we manage and renovated homes for sale." />
      <div className="mt-10"><Listings limit={6} /></div>
      <div className="mt-10"><Link href="/properties/" className="btn btn-ghost">See all homes<ArrowRight size={18} strokeWidth={1.5} /></Link></div>
    </div></section>

    <section className="section"><div className="wrap grid items-center gap-14 lg:grid-cols-2">
      <Photo src="/img/kitchen.jpg" alt="Renovated kitchen with white cabinets" />
      <div>
        <h2>We buy houses in any condition.</h2>
        <p className="mt-4 text-lg text-ink2">Repairs, an inherited property, a vacant house or a tight spot: we make selling simple and work toward a solution that fits you.</p>
        <div className="mt-6"><Checks items={['Houses that need repairs', 'Inherited and vacant properties', 'Outdated or distressed homes']} /></div>
        <Link href="/we-buy-houses/" className="btn btn-dark mt-8">How we buy, renovate and resell<ArrowRight size={18} strokeWidth={1.5} /></Link>
      </div>
    </div></section>

    <section className="section bg-surface"><div className="wrap grid items-center gap-14 lg:grid-cols-2">
      <div className="order-2 lg:order-1">
        <h2>Own rental property? We take over the daily work.</h2>
        <p className="mt-4 text-lg text-ink2">Whether you are a first-time landlord or an experienced investor, you get one point of contact who knows your property.</p>
        <div className="mt-6"><Checks items={['Rent collected and tracked', 'Maintenance and vendors coordinated', 'Tenant placement, leases and renewals', 'You stay informed and involved']} /></div>
        <Link href="/property-management/" className="btn btn-dark mt-8">Property management<ArrowRight size={18} strokeWidth={1.5} /></Link>
      </div>
      <Photo src="/img/bedroom.jpg" alt="Bright, clean bedroom in a managed rental" className="order-1 lg:order-2" />
    </div></section>

    <section className="section"><div className="wrap">
      <Head title="What would your rental keep?" sub="A calculator with your own numbers. Use the fee you have been quoted." />
      <div className="mt-10"><Estimator /></div>
    </div></section>

    <section className="section bg-surface"><div className="wrap grid gap-14 lg:grid-cols-12">
      <div className="lg:col-span-5"><Head title="How we turn a neglected house into a home" sub="Buy, renovate, transform, create value." /></div>
      <div className="lg:col-span-7"><Process steps={STEPS} /></div>
    </div></section>

    <section className="section"><div className="wrap">
      <Head title="Where we work" sub="Across the New York tri-state area." />
      <div className="mt-10 grid gap-6 md:grid-cols-3">
        {[['New York', '/img/ny.jpg'], ['New Jersey', '/img/nj.jpg'], ['Connecticut', '/img/ct.jpg']].map(([n, s]) => (
          <div key={n} className="group relative aspect-[4/3] overflow-hidden rounded-2xl">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src={s} alt={`${n} street`} className="img-edge h-full w-full object-cover transition-transform duration-500 group-hover:scale-[1.03]" />
            <div className="absolute inset-x-0 bottom-0 bg-gradient-to-t from-ink/70 to-transparent p-5 pt-16"><h3 className="text-white">{n}</h3></div>
          </div>))}
      </div>
    </div></section>

    <section className="section bg-surface" id="contact"><div className="wrap grid gap-14 lg:grid-cols-2">
      <div>
        <h2>Let&apos;s make your property our next project.</h2>
        <p className="mt-4 max-w-md text-lg text-ink2">Tell us about the house or the rental. We will get back to you, or call Luigi directly.</p>
        <a href={TEL} className="btn btn-solid mt-8">Call {PHONE}</a>
      </div>
      <ContactForm />
    </div></section>
  </>)
}
