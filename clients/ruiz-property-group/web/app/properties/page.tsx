import { Listings } from '@/components/Interactive'
import { Head, CtaBand } from '@/components/Bits'
export const metadata = { title: 'Available homes | Ruiz Property Group' }
export default function Page() {
  return (<>
    <section className="section pb-10 pt-12 lg:pt-20"><div className="wrap"><h1>Available homes</h1><p className="mt-5 max-w-xl text-lg text-ink2">Rentals we manage and houses we have renovated, across the New York tri-state area.</p></div></section>
    <section className="pb-20 lg:pb-28"><div className="wrap"><Listings /></div></section>
    <CtaBand title="Don't see the right home?" sub="Tell us what you are looking for. We are always looking at new opportunities." cta="Get in touch" href="/#contact" />
  </>)
}
