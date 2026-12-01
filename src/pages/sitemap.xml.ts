import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { SITE_URL } from '../config';
import { pillars } from '../data/pillars';

export const GET: APIRoute = async () => {
  const posts = await getCollection('blog');
  const staticPaths = [
    '/',
    '/about/',
    '/contact/',
    '/privacy-policy/',
    '/affiliate-disclosure/',
    ...pillars.map((p) => `/categories/${p.slug}/`),
  ];
  const urls = [
    ...staticPaths.map((p) => `<url><loc>${SITE_URL}${p}</loc></url>`),
    ...posts.map(
      (post) =>
        `<url><loc>${SITE_URL}/blog/${post.id}/</loc><lastmod>${post.data.pubDate.toISOString().slice(0, 10)}</lastmod></url>`
    ),
  ];
  const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.join('\n')}\n</urlset>\n`;
  return new Response(xml, { headers: { 'Content-Type': 'application/xml' } });
};
