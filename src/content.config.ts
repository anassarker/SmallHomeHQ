import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const blog = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/blog' }),
  schema: ({ image }) =>
    z.object({
      title: z.string(),
      description: z.string(),
      tldr: z.string(),
      heroImage: image(),
      heroAlt: z.string(),
      pillar: z.enum([
        'kitchen-systems',
        'cleaning-systems',
        'small-space-organisation',
        'smart-easy-home',
      ]),
      pubDate: z.coerce.date(),
      updatedDate: z.coerce.date().optional(),
    }),
});

export const collections = { blog };
