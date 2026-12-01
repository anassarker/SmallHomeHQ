# Deploying Small Home HQ to Cloudflare Pages

Plain-language steps for the site owner. Everything below uses **your own**
Cloudflare account — the site must live under the owner's account so that
traffic, any future ad earnings, and the domain belong to the owner.

You do **not** need to know how to code. Total time: about 15–20 minutes.

> **Free-domain phase:** SITE_URL currently points at the workers.dev
> address (`https://aged-brook-cd2d.rihankhan36410.workers.dev`). When the
> .com is registered, change SITE_URL back to https://smallhomehq.com in
> src/config.ts, rebuild, redeploy, and attach the custom domain in
> Cloudflare.

---

## What you need before you start

- An email address you control (for the Cloudflare account).
- The project folder `small-home-sorted` (this folder).
- Optional but recommended: a custom domain name (for example
  `smallhomehq.com`) bought from a registrar such as Cloudflare Registrar,
  Porkbun or Namecheap. A custom domain is strongly recommended before applying
  to Google AdSense.

## Step 1 — Create your free Cloudflare account

1. Go to https://dash.cloudflare.com/sign-up
2. Sign up with your email and a strong password.
3. Verify your email if Cloudflare asks.

Cloudflare Pages hosting for this kind of static site is free.

## Step 2 — Create the Pages project

**Option A — Upload the built site (simplest, no Git needed)**

1. First, on the computer that has this project, open a terminal in this
   folder and run:
   - `npm install` (only the first time)
   - `npm run build`
   This creates a `dist` folder — that folder *is* the website.
2. In the Cloudflare dashboard, go to **Workers & Pages → Create → Pages →
   Upload assets**.
3. Name the project (e.g. `small-home-hq`) and upload the **contents of
   the `dist` folder**.
4. Click deploy. Cloudflare gives you a free address like
   `small-home-hq.pages.dev` — open it and check the homepage, the
   About page, and one article.

**Option B — Connect a Git repository (best for ongoing publishing)**

1. Put this project in a GitHub repository under your own account.
2. In Cloudflare: **Workers & Pages → Create → Pages → Connect to Git**,
   choose the repository.
3. Set the build settings exactly:
   - **Framework preset:** Astro (or "None" with the two settings below)
   - **Build command:** `npm run build`
   - **Build output directory:** `dist`
4. Save and deploy. After this, every new article pushed to the repository
   publishes automatically.

## Step 3 — Add your custom domain (when you have one)

1. In the Pages project, open **Custom domains → Set up a custom domain**.
2. Enter your domain (e.g. `smallhomehq.com`) and follow the prompts.
   If the domain is registered at Cloudflare, DNS is set up automatically.
   Otherwise Cloudflare shows you the DNS record to add at your registrar.
3. Wait for the status to show **Active** (HTTPS is automatic and free).
4. **Important:** tell whoever maintains the code to update the domain in
   **one place** — `src/config.ts` (`SITE_URL`, and `SITE_NAME` if the name
   changes too) — then rebuild and redeploy. Menus, page titles, the sitemap
   and robots.txt all read from that file.

## Step 4 — Later: Google AdSense and ads.txt (not yet)

Do **not** do this step until the site has ~20–25 published articles.

1. Apply for Google AdSense with **your own** Google account, in your own
   name and country, with your own bank details — payouts can only go to the
   account holder.
2. After approval, Google gives you an `ads.txt` file content. It goes in the
   project's `public/` folder as `ads.txt` (so it is published at
   `https://yourdomain.com/ads.txt`), then rebuild and redeploy.
3. Real ad code is added by the developer at that point — the grey
   "Advertisement" boxes you may see on the site are reserved spaces only,
   sized so ads will not shift the page layout when they arrive.

## Step 5 — Everyday publishing (after Option B is set up)

New articles are Markdown files in `src/content/blog/`. Whoever manages the
site adds the file, runs `npm run build` to check it, and pushes it —
Cloudflare rebuilds and publishes automatically within a few minutes.

## If something goes wrong

- **Build fails on Cloudflare:** check the build command is exactly
  `npm run build` and the output directory is exactly `dist`.
- **Page looks unstyled:** the upload missed files — re-upload the *whole*
  `dist` folder contents, not just `index.html`.
- **Domain not working:** DNS changes can take a few hours; check the
  **Custom domains** tab shows **Active** before worrying.
