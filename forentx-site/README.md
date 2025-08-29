# ForentX Marketing Site (Static)

Responsive, DoorLoop-inspired marketing homepage for ForentX (HK, MY, SG). Semantic HTML, modern CSS, minimal JS. No build step.

## Structure

- `index.html` – Homepage sections: hero, features, solutions, regions, integrations, testimonials, pricing, resources, contact
- `styles.css` – Responsive styles, tokens, grids
- `script.js` – Mobile nav, tabs, smooth scrolling, dynamic year
- `assets/` – Logos and placeholders

## Run locally

Open `index.html` directly or serve the folder:

```bash
python3 -m http.server 8080 --directory /workspace/forentx-site
# or: npx http-server /workspace/forentx-site -p 8080 --cors -c-1
```

Visit `http://localhost:8080`.

## Customize

- Replace `assets/forentx-logo.svg`, `assets/hero-placeholder.svg`, and `assets/og-image.svg`
- Update copy in `index.html` and colors in `styles.css`
- Update `sitemap.xml` `loc` values for your final URLs

## SEO

Meta tags are in `index.html`. `robots.txt` and `sitemap.xml` included.

## License

© ForentX. All rights reserved.