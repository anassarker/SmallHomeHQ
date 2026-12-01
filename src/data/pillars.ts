export interface Pillar {
  slug: string;
  name: string;
  tagline: string;
  intro: string;
  promise: string;
}

export const pillars: Pillar[] = [
  {
    slug: 'kitchen-systems',
    name: 'Kitchen Systems',
    tagline: 'Storage, sinks, fridges and pantries that work in a small kitchen',
    intro:
      'Small kitchens fail at the systems level, not the size level. This hub covers under-sink storage, drawer and cabinet organisation, fridge zoning and rental-friendly pantry setups — every guide starts with measuring your actual space and works with what you already have.',
    promise: 'Measure first, buy last — and only what fits.',
  },
  {
    slug: 'cleaning-systems',
    name: 'Cleaning Systems',
    tagline: 'Room-by-room routines and problem cleaning, done safely',
    intro:
      'Cleaning works best as a system, not a marathon. This hub covers room-by-room reset routines and problem cleaning — hard-water stains, grout, glass and tile — plus simple eco swaps. Every method here follows label directions and basic safety rules: one product at a time, and we never recommend mixing cleaning chemicals.',
    promise: 'Short routines, safe methods, no miracle claims.',
  },
  {
    slug: 'small-space-organisation',
    name: 'Small-Space Organisation',
    tagline: 'Closets, bathrooms and entryways — no-drill and deposit-safe',
    intro:
      'Organisation that respects your lease. This hub covers renter-friendly closet systems, under-bed and under-sink storage, entryways with no closet, and small bathrooms shared by two people — every guide leads with freestanding, pressure-fit and hook-over solutions that lift out on moving day. If something needs a drill or risks your deposit, we say so up front.',
    promise: 'No-drill first. Deposit-safe always.',
  },
  {
    slug: 'smart-easy-home',
    name: 'Smart & Easy Home',
    tagline: 'Beginner-friendly lights, plugs and labels — no hub, no hassle',
    intro:
      'Beginner tech that earns its place: smart plugs that run a lamp or a fan on a schedule, motion-sensor lights you can stick up in a rental, and simple labelling systems. Every guide here is hub-free, rental-friendly, and safety-first — certified gear, loads checked against the rating printed on the device, and nothing high-draw ever plugged into a gadget. We keep this corner deliberately small and low-tech — if it needs an engineer, it does not belong here.',
    promise: 'Helpful tech only, set up in minutes.',
  },
];

export const pillarBySlug = (slug: string): Pillar =>
  pillars.find((p) => p.slug === slug) ?? pillars[0];
