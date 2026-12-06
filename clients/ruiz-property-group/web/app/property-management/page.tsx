import { PageHero, Photo, Head, Checks, CtaBand } from '@/components/Bits'
import { Wallet, Hammer, ClipboardCheck, Users, FileText, KeyRound, Building2 } from 'lucide-react'
export const metadata = { title: 'Property management | Ruiz Property Group' }
const S = [
  [Building2, 'Residential property management', 'Day-to-day management of your rental homes: tenant relations, rent collection, inspections, maintenance coordination and lease administration.'],
  [KeyRound, 'Tenant placement and leasing', 'The right tenant protects your investment. We handle marketing, rental inquiries, tenant screening, lease preparation and move-in coordination.'],
  [Wallet, 'Rent collection and financial management', 'Steady rental income starts with organized collection. We track payments and expenses and send you clear financial reports.'],
  [Hammer, 'Maintenance and repairs', 'We coordinate routine maintenance, emergency repairs and vendor work, so small problems get fixed before they become expensive ones.'],
  [ClipboardCheck, 'Property inspections', 'Regular inspections show us how your property is holding up and catch issues early.'],
  [Users, 'Tenant relations', 'We are the point of contact for your tenants. We answer questions, handle service requests and resolve concerns quickly and respectfully.'],
  [FileText, 'Lease administration', 'Renewals, notices, rental documents and lease management, handled for you.'],
] as const
export default function Page() {
  return (<>
    <PageHero title="Your property, professionally managed." sub="Property management that protects your investment, simplifies ownership and keeps your tenants happy." cta="Request a free consultation" href="/#contact" img="/img/townhouse.jpg" alt="Townhouses on a quiet street" />
    <section className="section bg-surface"><div className="wrap grid gap-12 lg:grid-cols-2">
      <div><h2>Welcome to Ruiz Property Group</h2></div>
      <div className="space-y-5 text-lg text-ink2"><p>Ruiz Property Group manages rental properties for owners across the New York tri-state area. We help you collect rent on time, keep your building in good shape and keep tenants satisfied, so owning property takes less of your time.</p><p>We manage single-family homes, multi-family buildings, apartment buildings, condominiums and commercial properties. Whatever you own, you get one dependable point of contact who knows your property.</p></div>
    </div></section>
    <section className="section"><div className="wrap">
      <Head title="Our property management services" />
      <div className="mt-10 grid gap-6 md:grid-cols-2 lg:grid-cols-3">
        {S.map(([Icon, t, d]) => (<div key={t} className="card p-7"><Icon size={26} strokeWidth={1.5} className="text-brick" /><h3 className="mt-5">{t}</h3><p className="mt-3 text-ink2">{d}</p></div>))}
      </div>
    </div></section>
    <section className="section bg-surface"><div className="wrap grid items-center gap-14 lg:grid-cols-2">
      <div><h2>Why owners choose Ruiz Property Group</h2><div className="mt-6"><Checks items={['We protect and maintain your investment', 'We help reduce vacancies and improve rental performance', 'We keep tenants satisfied and respond to maintenance requests promptly', 'We keep you informed and involved', "We tailor our management to your property's needs"]} /></div></div>
      <Photo src="/img/apartment.jpg" alt="Brick apartment building" />
    </div></section>
    <section className="section"><div className="wrap grid gap-12 lg:grid-cols-2">
      <div><h2>Our mission</h2><p className="mt-4 text-lg text-ink2">To give property owners confidence in their investment through dependable, high-quality management. We look after the property, support the tenants and help owners reach their real estate goals.</p></div>
      <div><h2>Let us manage your property</h2><p className="mt-4 text-lg text-ink2">Whether you are a first-time landlord or an experienced investor, we can take over the daily work of managing your property while you focus on growing your portfolio.</p></div>
    </div></section>
    <CtaBand title="Your property. Our priority." sub="Contact Ruiz Property Group today to talk about your property and how we can manage it." cta="Request a free consultation" href="/#contact" />
  </>)
}
