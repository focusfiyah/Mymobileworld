import { Estimator, Accordion } from '@/components/Interactive'
import { PageHero, Head, Checks, CtaBand } from '@/components/Bits'
export const metadata = { title: 'For owners | Ruiz Property Group' }
const FAQ = [
  { q: 'What kinds of property do you manage?', a: 'Single-family homes, multi-family buildings, apartment buildings, condominiums and commercial properties across the New York tri-state area.' },
  { q: 'Who finds and screens tenants?', a: 'We do. We handle marketing, rental inquiries, tenant screening, lease preparation and move-in coordination.' },
  { q: 'How do I know what is happening with my property?', a: 'We track rent and expenses and send you clear financial reports, and we keep you informed and involved.' },
  { q: 'What happens when something breaks?', a: 'We coordinate routine maintenance, emergency repairs and vendor work, and respond to maintenance requests promptly.' },
  { q: 'Can you buy my property instead?', a: 'Yes. We also buy houses in many conditions, including ones that need repairs, vacant and inherited properties.' },
  { q: 'What does it cost?', a: 'It depends on your property. Request a free consultation and we will go through it with you.' },
]
export default function Page() {
  return (<>
    <PageHero title="For property owners." sub="Keep the income. Hand off the daily work. Or sell the house to us and move on." cta="Request a free consultation" href="/#contact" img="/img/street.jpg" alt="Brick apartment buildings on a city street" />
    <section className="section bg-surface"><div className="wrap grid gap-14 lg:grid-cols-2">
      <div><h2>Two ways we help owners</h2><p className="mt-4 text-lg text-ink2">Keep the property and let us manage it, or sell it to us as it is.</p></div>
      <div className="space-y-8">
        <div><h3>Let us manage it</h3><div className="mt-4"><Checks items={['Rent collected and reported clearly', 'Maintenance and vendors coordinated', 'Tenants placed, screened and looked after', 'Leases, renewals and notices handled']} /></div></div>
        <div><h3>Sell it to us</h3><div className="mt-4"><Checks items={['Any condition, including repairs needed', 'Vacant or inherited properties', 'A simple, straightforward sale']} /></div></div>
      </div>
    </div></section>
    <section className="section"><div className="wrap"><Head title="Run your own numbers" sub="Enter your rent and the fee you have been quoted." /><div className="mt-10"><Estimator /></div></div></section>
    <section className="section bg-surface"><div className="wrap grid gap-12 lg:grid-cols-12"><div className="lg:col-span-4"><Head title="Questions owners ask" /></div><div className="lg:col-span-8"><Accordion items={FAQ} /></div></div></section>
    <CtaBand title="Talk to Luigi about your property." sub="First-time landlord or experienced investor, we will tell you what fits." cta="Request a free consultation" href="/#contact" />
  </>)
}
