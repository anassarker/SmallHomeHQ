import type { APIRoute } from 'astro';
import { SITE_URL } from '../config';

// Generated from the central config so a rename/domain change updates it automatically.
export const GET: APIRoute = () => {
  const body = `User-agent: *\nAllow: /\n\nSitemap: ${SITE_URL}/sitemap.xml\n`;
  return new Response(body, { headers: { 'Content-Type': 'text/plain' } });
};
