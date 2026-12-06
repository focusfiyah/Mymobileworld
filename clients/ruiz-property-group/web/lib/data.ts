export const PHONE = '(516) 233-0110'
export const TEL = 'tel:+15162330110'

export type Listing = { id: string; title: string; kind: 'Rental' | 'For sale'; type: 'Single-family' | 'Townhome' | 'Apartment'; area: string; price: string; beds: number; baths: number; img: string; blurb: string; features: string[] }

// SAMPLE listings for the design preview only. Not real properties; no addresses.
export const LISTINGS: Listing[] = [
  { id: 's1', title: 'Renovated bungalow', kind: 'For sale', type: 'Single-family', area: 'New York tri-state', price: 'Contact for details', beds: 4, baths: 2, img: '/img/house.jpg', blurb: 'A fully renovated home, finished and ready to move into.', features: ['New kitchen', 'Refinished floors', 'New roof and exterior', 'Updated plumbing and electrical'] },
  { id: 's2', title: 'Bright brick townhome', kind: 'Rental', type: 'Townhome', area: 'New York tri-state', price: 'Contact for details', beds: 3, baths: 2, img: '/img/townhouse.jpg', blurb: 'A managed rental with a dependable point of contact for the tenant.', features: ['Move-in ready', 'Maintenance coordinated for you', 'Lease handled start to finish'] },
  { id: 's3', title: 'Sunlit two-bedroom', kind: 'Rental', type: 'Apartment', area: 'New York tri-state', price: 'Contact for details', beds: 2, baths: 1, img: '/img/living.jpg', blurb: 'A clean, bright apartment in a managed building.', features: ['Regular inspections', 'Prompt maintenance response', 'Clear lease terms'] },
  { id: 's4', title: 'Updated family home', kind: 'For sale', type: 'Single-family', area: 'New York tri-state', price: 'Contact for details', beds: 3, baths: 2, img: '/img/kitchen.jpg', blurb: 'Kitchen and bathrooms redone, with the work planned and checked.', features: ['Kitchen remodel', 'Bathroom renovation', 'Fresh paint inside and out'] },
  { id: 's5', title: 'Corner apartment', kind: 'Rental', type: 'Apartment', area: 'New York tri-state', price: 'Contact for details', beds: 1, baths: 1, img: '/img/bedroom.jpg', blurb: 'A quiet one-bedroom with good light.', features: ['Managed building', 'Rent paid online', 'Maintenance requests answered promptly'] },
  { id: 's6', title: 'Restored brownstone', kind: 'For sale', type: 'Townhome', area: 'New York tri-state', price: 'Contact for details', beds: 3, baths: 2, img: '/img/apartment.jpg', blurb: 'A neglected house turned into a modern home.', features: ['Full interior renovation', 'Curb appeal upgrades', 'Structural and general repairs'] },
]
