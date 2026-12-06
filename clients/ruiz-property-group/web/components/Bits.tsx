import Link from 'next/link'
import { ArrowRight, Check } from 'lucide-react'
export function Photo({ src, alt, ratio = 'aspect-[4/3]', className = '' }: { src: string; alt: string; ratio?: string; className?: string }) {
  // eslint-disable-next-line @next/next/no-img-element
  return <div className={`${ratio} overflow-hidden rounded-2xl ${className}`}><img src={src} alt={alt} className="img-edge h-full w-full object-cover" /></div>
}
export function Head({ title, sub, center }: { title: string; sub?: string; center?: boolean }) {
  return <div className={center ? 'mx-auto max-w-2xl text-center' : 'max-w-2xl'}><h2>{title}</h2>{sub && <p className="mt-4 text-lg text-ink2">{sub}</p>}</div>
}
export function Checks({ items }: { items: string[] }) {
  return <ul className="space-y-3">{items.map((i) => (<li key={i} className="flex items-start gap-3"><Check size={20} strokeWidth={1.5} className="mt-1 shrink-0 text-brick" /><span>{i}</span></li>))}</ul>
}
export function PageHero({ title, sub, cta, href, img, alt }: { title: string; sub: string; cta: string; href: string; img: string; alt: string }) {
  return (
    <section className="section pt-12 lg:pt-20">
      <div className="wrap grid items-center gap-12 lg:grid-cols-12">
        <div className="lg:col-span-6"><h1>{title}</h1><p className="mt-6 max-w-xl text-lg text-ink2">{sub}</p><Link href={href} className="btn btn-solid mt-8">{cta}<ArrowRight size={18} strokeWidth={1.5} /></Link></div>
        <div className="lg:col-span-6"><Photo src={img} alt={alt} ratio="aspect-[16/10]" /></div>
      </div>
    </section>
  )
}
export function CtaBand({ title, sub, cta, href }: { title: string; sub: string; cta: string; href: string }) {
  return (
    <section className="section pt-0"><div className="wrap"><div className="rounded-3xl bg-bluestone px-8 py-14 text-white sm:px-14">
      <h2 className="max-w-xl">{title}</h2><p className="mt-4 max-w-xl text-white/75">{sub}</p>
      <Link href={href} className="btn btn-solid mt-8">{cta}<ArrowRight size={18} strokeWidth={1.5} /></Link>
    </div></div></section>
  )
}
