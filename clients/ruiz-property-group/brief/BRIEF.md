# Ralph's pasted brief, verbatim (2026-12-06)

# Project Rules & Standards ($10k Clean Modern Real Estate & Property Management)

## Tech Stack
- **Framework:** Next.js (App Router) + TypeScript
- **Styling:** Tailwind CSS
- **Icons:** `lucide-react` (strictly `strokeWidth={1.5}`)
- **Motion:** `framer-motion` (subtle, fast transitions only; no heavy parallax)
- **UI Primitives:** Radix UI / Shadcn UI for accessible modals, drawers, and dropdowns

## Strict Visual & Code Rules
- **No Generic Defaults:** Never use default Tailwind colors (`bg-blue-500`, `text-gray-500`) or unstyled browser inputs. Follow `@docs/DESIGN_SYSTEM.md` tokens exclusively.
- **Dual-Audience Clarity:** Keep Property Owner flows (management services, rental analysis) and Tenant/Buyer flows (available rentals/homes, tours, applications) visually distinct from the hero down.
- **Image Discipline:** Always wrap images in explicit aspect-ratio containers (`aspect-[4/3]` for property cards, `aspect-[16/10]` for hero). Use realistic high-resolution architectural/interior Unsplash URLs—never broken links.
- **Self-Verification:** After building any page or section, run the dev server and use Playwright MCP to inspect screenshots at desktop (`1440px`) and mobile (`390px`) to verify contrast, alignment, and whitespace.

# Design System: $10k Clean Modern Tier

## 1. Aesthetic Direction
Crisp, trustworthy, and frictionless. High-whitespace editorial cleanliness paired with SaaS-level UI precision. Warm off-white surfaces keep the site approachable, while deep forest green and slate establish institutional trust.

## 2. Color Palette
(SUPERSEDED by Ralph 2026-12-06: keep the existing Ruiz colors, brick #B7432A / bluestone #1D3646 / ink #14212B / stone #F3F4F1.)
- Primary Canvas #F9F8F6; Elevated Surface #FFFFFF; Subtle Surface #F1EFEA; Primary Text #141716; Secondary Text #525855;
  Primary Accent #1E3F32; Accent Hover #152E24; Secondary Warm Accent #C86D51 (pills only); Hairline Borders #E4E1DA

## 3. Typography
- Plus Jakarta Sans (Headings & UI) + Inter (Body & Data Tables) via next/font/google.
- H1 clamp(2.5rem, 4.5vw, 3.75rem) semibold tracking -0.03em leading 1.1
- H2 clamp(1.875rem, 3vw, 2.5rem) semibold tracking -0.02em leading 1.15
- H3 1.25rem semibold tracking -0.01em
- Eyebrow / Kicker 0.75rem uppercase tracking 0.12em semibold, accent color
- Body 1rem leading 1.6 secondary text
- tabular-nums on all prices, square footage, ROI metrics

## 4. Layout, Spacing & Shapes
- Container max 1280px (max-w-7xl), px-6 md:px-10. Sections py-20 lg:py-28.
- Radii: cards 16px, buttons/inputs 12px, pills full.
- Elevation: flat 1px hairline borders by default; shadow-[0_12px_32px_-8px_rgba(20,23,22,0.08)] only on floating search bars and card hover.

## 5. Motion & Micro-Interactions
- Scroll reveals opacity 0, y 16 -> 1, 0, 0.45s easeOut, once.
- Card hover: image scale 1.03, 500ms, inside overflow-hidden.

# Site Architecture & Component Blueprint

## 1. Navigation & Global Chrome
- Sticky header h-20, frosted glass bg canvas/90 backdrop-blur-md.
- Left wordmark + geometric mark. Center: Available Rentals, For Property Owners, Neighborhoods, About.
- Right: Resident / Owner Portal (ghost button with lock icon) + Get Free Rental Analysis (solid accent CTA).

## 2. Homepage Section Flow
1. Split-Audience Hero: lg:grid-cols-12; left 6 cols copy + dual-tab quick-action card; right 6 cols rounded hero photo (4/3) with floating trust badge ("4.9★ Rated · 1,200+ Units Managed").
   - Tab 1 "Find a Home": Location dropdown, Beds selector, Max Price input, Search Properties button.
   - Tab 2 "Manage My Property": Street address input + Get Free Rental Estimate button.
2. Bento Trust & Metrics Strip: 4-column bento (subtle surface): 98.4% Average Occupancy, < 14 Days Avg. Lease-Up Time, 24/7 In-House Maintenance, $0 Hidden Leasing Fees.
3. Featured Listings Grid (Filterable): pills All / Single-Family / Townhomes / Apartments + Sort dropdown; 3-col white cards, 4/3 photo, status pill, monthly price, address, bed/bath/sqft with Lucide icons, View Details opens a slide-over detail drawer.
4. Property Owner Value Proposition (Split Feature): alternating 2-col, "Stress-Free Management" features (automated rent collection, vetted tenants, transparent owner portal, monthly statements) + UI mockup card of an Owner Financial Statement.
5. Interactive Rental Yield & Management Fee Estimator: slider for monthly rent -> projected annual net income, fee breakdown, CTA to lock in the quote.
6. Neighborhood Spotlights: 3 image cards with average rent and vacancy metrics (local SEO).
7. Verified Reviews & Dual-CTA Footer: 3 reviews (2 owners + 1 tenant), high-contrast accent conversion banner, 4-column footer.

## 3. Additional Core Pages
- /properties: split-view search (card list left, map placeholder/panel right, slide-out drawer).
- /owners: landlord page with pricing tiers (Essential 8% vs Full-Service 10% table) and FAQ accordion.
- /portals: split login gateway routing Tenants (pay rent / maintenance) and Owners (statements / reports) to external PMS portals (AppFolio/Buildium).

## Extra asks in the same message
- Look for 2-3 screenshots of clean property management sites (Webflow Showcase or Land-book).
- Build out the complete homepage with realistic sample property data and interactive drawers/calculators, verify desktop and mobile.
- Colors: keep ours (see above).
