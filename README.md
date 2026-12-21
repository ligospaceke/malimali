# Mali Mali Kimana website

A fast, static, SEO-friendly website: Home, Shop, Gallery, About, Contact and a Cart that sends the order to WhatsApp. No framework, no build tools beyond one Python script.

## Put it online (GitHub Pages)
1. Create a GitHub repository and upload everything in this folder.
2. Repository Settings > Pages > Deploy from branch > `main` / root.
3. Your site appears at `https://YOUR-USERNAME.github.io/REPO-NAME/`.

## First things to edit
- `js/config.js`: your WhatsApp number (format `2547XXXXXXXX`).
- `build.py` (top): `SITE` URL, `PHONE_DISPLAY`, `ADDRESS`, `HOURS`, then every `[BRACKETED]` placeholder in the copy (founding story, exact address, delivery fees, breakage policy).
- Photos: drop JPGs into `img/gallery/1.jpg` ... `8.jpg` and `img/hero/story.jpg`, `about.jpg`, `map.jpg`. Placeholders disappear automatically when the file exists. Keep each photo under about 200 KB.

## Prices and products
- Prices live in `data/prices.json`, keyed by product id then pack size, as the price **per item** at that pack size:
  `{"sufuria-36cm": {"piece": 1500, "dozen": 1300}}`
  Product ids are in `data/products.json`. Pack sizes: `piece`, `half_dozen`, `dozen`, `carton`.
- Products, descriptions and carton quantities are defined at the top of `build.py`.
- After any change run `python3 build.py`, then commit the regenerated files.
- Anything without a price shows "Price on WhatsApp" and is added to the order as "price to confirm".

## SEO checklist
- Set `SITE` in `build.py`, rebuild, then submit `sitemap.xml` in Google Search Console.
- Add your shop to Google Business Profile with the same name, address and phone.
- Replace the placeholder text and photos with real ones, and add descriptive alt text.

## Next phase (from the architecture doc)
Cloudflare Worker + Hono + D1 for an admin panel to edit prices and stock without code, with a price audit log and optional order reference logging. The current `data/products.json` shape is designed to map straight onto the `products` and `product_prices` tables.
