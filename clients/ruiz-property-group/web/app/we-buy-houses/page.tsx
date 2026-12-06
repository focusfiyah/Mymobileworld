import { PageHero, Photo, Head, Checks, CtaBand } from '@/components/Bits'
import { Process } from '@/components/Interactive'
export const metadata = { title: 'We buy houses | Ruiz Property Group' }
const STEPS = [
  { t: 'Find the opportunity', d: 'We look for properties with potential: homes that need repairs, updates or a full transformation.' },
  { t: 'Evaluate the property', d: 'We assess its condition, the renovation needed and its investment potential to decide if it is the right project.' },
  { t: 'Purchase the property', d: 'We work toward a purchase agreement that makes sense for both the property and the seller.' },
  { t: 'Renovate and improve', d: "We coordinate the repairs and improvements that raise the home's function, appearance and market appeal." },
  { t: 'Transform and resell', d: 'We prepare the finished home for the market and connect with buyers who want a move-in-ready house.' },
]
export default function Page() {
  return (<>
    <PageHero title="We buy houses. We renovate. We transform." sub="Turning neglected houses into homes, and real estate opportunities into results." cta="Tell us about your property" href="/#contact" img="/img/fixer.jpg" alt="An older house that is ready for renovation" />
    <section className="section bg-surface"><div className="wrap grid gap-12 lg:grid-cols-2">
      <div><h2>Welcome to Ruiz Property Group</h2></div>
      <div className="space-y-5 text-lg text-ink2">
        <p>Ruiz Property Group is a real estate investment company that buys, renovates and sells residential properties across the New York tri-state area. We take distressed, outdated and neglected houses and turn them into modern homes with new value and purpose.</p>
        <p>Some properties need small improvements and others need a full renovation. Either way, we look for the potential in a house that others pass over, then plan the work and carry it out with quality craftsmanship.</p>
      </div>
    </div></section>
    <section className="section"><div className="wrap">
      <Head title="What we do" />
      <div className="mt-10 grid gap-6 lg:grid-cols-3">
        <div className="card p-7"><h3>We buy houses</h3><p className="mt-3 text-ink2">We buy residential properties in many conditions: houses that need repairs, outdated homes, vacant properties, inherited properties and distressed real estate.</p><p className="mt-3 text-ink2">We want selling to be simple for you. If repairs, money concerns or unexpected circumstances are making a sale hard, we will work with you to find a solution that fits.</p></div>
        <div className="card p-7"><h3>We renovate and restore</h3><p className="mt-3 text-ink2">After we buy a property, we improve its condition, how it works and how it looks. Good renovation is more than appearance. It creates safe, functional and attractive homes for the people who will live in them.</p></div>
        <div className="card p-7"><h3>We fix and flip houses</h3><p className="mt-3 text-ink2">We find properties with renovation potential, evaluate the house, build a renovation plan and make the repairs and upgrades that add the most value. Then we prepare the property for sale, so buyers get a refreshed home without taking on the renovation themselves.</p></div>
      </div>
    </div></section>
    <section className="section bg-surface"><div className="wrap grid items-center gap-14 lg:grid-cols-2">
      <Photo src="/img/reno.jpg" alt="Interior renovation work in progress" />
      <div><h2>Renovation projects can include</h2><div className="mt-6"><Checks items={['Kitchen remodeling and upgrades', 'Bathroom renovations', 'Flooring installation and replacement', 'Interior and exterior painting', 'Roofing and exterior improvements', 'Plumbing and electrical upgrades', 'Landscaping and curb appeal', 'Structural and general repairs', 'Full interior and exterior renovations']} /></div></div>
    </div></section>
    <section className="section"><div className="wrap grid gap-14 lg:grid-cols-12">
      <div className="lg:col-span-5"><Head title="Our process" /></div>
      <div className="lg:col-span-7"><Process steps={STEPS} /></div>
    </div></section>
    <section className="section bg-surface"><div className="wrap grid gap-14 lg:grid-cols-2">
      <div><h2>Our vision</h2><p className="mt-4 text-lg text-ink2">To improve neighborhoods one property at a time, by turning neglected houses into attractive, functional homes that create new opportunities for owners, buyers and communities.</p></div>
      <div><h2>Why work with us</h2><p className="mt-4 text-ink2">We value honesty, professionalism, quality and attention to detail. You can expect:</p><div className="mt-5"><Checks items={['A straightforward selling experience', 'Flexible solutions for properties in any condition', 'Careful renovation planning', 'Quality workmanship', 'A commitment to improving homes and neighborhoods']} /></div></div>
    </div></section>
    <CtaBand title="Let's make your property our next project." sub="Do you have a house you need to sell? Is your property outdated, vacant or in need of repairs? We are always looking at new opportunities." cta="Tell us about your property" href="/#contact" />
  </>)
}
