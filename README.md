# jxjwilliam.github.io

This is the independent GitHub Pages site for `https://jxjwilliam.github.io/`.

## Pages

- `/` — bilingual AI consulting and full-stack engineering profile.
- `/william-selected-work/` — bilingual selected-work portfolio, built from the local project list and media in that folder.

Both pages are plain static HTML, CSS, and JavaScript. The root page does not redirect. The portfolio page is served from this repository path. The Cloudflare `pages.dev` websites are references only; this project has no Cloudflare deployment or routing configuration.

## Content sources

- `index.html`, `styles.css`, and `script.js` contain the root profile page.
- `william-selected-work/index.html`, `portfolio.css`, and `portfolio.js` contain the portfolio page.
- `william-selected-work/list.md` is the portfolio content source. `william-selected-work/assets/` contains local copies of its background textures, hero videos, X-Muse video, and project previews; the page references these local assets at runtime.

The portfolio video frames preserve each source video's proportions. The hero uses its landscape version on desktop and portrait version on mobile, while the X-Muse clip is shown in a complete 16:9 frame.

Open `index.html` directly or serve this directory as static files to preview it. GitHub Pages can publish the directory as-is from the repository root.
