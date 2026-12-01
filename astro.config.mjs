// @ts-check
import { defineConfig } from 'astro/config';
import { SITE_URL } from './src/config.ts';

// Site identity lives in src/config.ts — rename there, not here.
export default defineConfig({
  site: SITE_URL,
  trailingSlash: 'ignore',
});
