# Portfolio UI patterns: project cards and perspective grid

Reusable notes for two visual patterns from the William Jiang portfolio:

1. Project cards with image previews, per-project color, and GitHub metadata.
2. A tilted perspective wireframe grid behind the hero section.

The production source is in `client/src/components/sections/Projects.tsx`, `client/src/components/sections/Hero.tsx`, and `client/src/index.css`.

## 1. Project preview cards

### Pattern

Each card is one external GitHub link. It combines a wide image preview and tinted overlay with a compact content panel. The preview has a frosted “Project preview” label, a GitHub mark, and the repository name. The content panel shows the localized project title and description, tags, language, star/fork badges, and an external-link arrow.

The `FEATURED` and `OTHERS` arrays share one `renderCard` function, so layout and interaction stay consistent as projects are added.

### Data model

```ts
type Project = {
  key: ProjectKey;        // translation key for title and description
  icon: string;           // small visual mark
  image: string;          // e.g. /projects/my-project.webp
  accent: string;         // six-digit hex color, e.g. #568f91
  repo: string;           // GitHub repo name
  tags: string[];
  lang: string;
  langColor: string;
};
```

Keep display copy in both `en` and `zh` in `client/src/lib/translations.ts`. The card key must be added to the `Project` key union and the translation type.

### Preview layout

The preview is deliberately wide. `object-cover` crops the image into a `2:1` box on small screens and a `2.2:1` box from `sm` up. Set `object-position` when a screenshot's focal point needs to move.

```tsx
{% raw %}
<a
  href={`https://github.com/williamjxj/${project.repo}`}
  target="_blank"
  rel="noreferrer"
  className="project-card group flex h-full flex-col overflow-hidden rounded-3xl"
>
  <div className="relative isolate aspect-[2/1] overflow-hidden sm:aspect-[2.2/1]">
    <img
      src={project.image}
      alt=""
      loading="lazy"
      decoding="async"
      className="h-full w-full object-cover transition-transform duration-700 group-hover:scale-[1.045]"
    />
    <div
      aria-hidden="true"
      className="absolute inset-0"
      style={{
        backgroundImage: `linear-gradient(180deg, ${project.accent}55, transparent 52%), linear-gradient(0deg, rgba(7, 12, 23, .66), transparent 68%)`,
      }}
    />
    {/* Add preview label, GitHub icon, project icon, and repo name above the image. */}
  </div>
  <div className="flex flex-1 flex-col p-6 sm:p-7">
    {/* Localized title and description, tags, language, and GitHub badges. */}
  </div>
</a>
{% endraw %}
```

`accent` needs to be a six-digit hex value because the overlay adds alpha by appending `55`. Keep the screenshot itself visible: the top tint and bottom gradient should add atmosphere and readability without obscuring important UI.

### Image sourcing and optimization

- Prefer an actual interface screenshot from the project's README when it clearly shows the product.
- Use matching project artwork from another portfolio page when a useful screenshot is unavailable.
- Keep the “Project preview” label generic so concept artwork is not presented as a literal screenshot.
- Save images locally under `client/public/projects/` so cards do not depend on an external image host at runtime.
- WebP at up to about 1100 px wide and quality 78–80 keeps previews sharp and light. With `cwebp`:

  ```sh
  cwebp -q 80 -resize 1100 0 source.png -o client/public/projects/my-project.webp
  ```

### Responsive behavior and accessibility

The project section uses a one-column grid until `md`, then two columns. Every card uses the same image ratio and footer structure. The image is decorative (`alt=""`) because the enclosing link already exposes the project title and summary. Lazy loading and asynchronous decoding keep off-screen previews from delaying the page.

The card lifts on hover, the image zooms slightly, and the arrow shifts to reinforce that the full card opens the repository. Keep the entire visual treatment inside the single anchor so keyboard focus and click behavior stay predictable.

### Add a project

1. Add and optimize a preview image under `client/public/projects/`.
2. Add `image`, `accent`, repository name, tags, and language fields to a `Project` object in `FEATURED` or `OTHERS`.
3. Extend the `Project` key union and add English and Chinese title/description strings to `translations.ts`.
4. Check the image crop at desktop and mobile widths, and confirm the title, tags, and badges fit in both languages.

## 2. Tilted perspective grid

### Layering

The hero section clips overflow. Its background wrapper is absolutely positioned and ignores pointer input; the content sits in a separate `relative z-10` layer. This lets the decorative grid and ambient glows pass behind the hero content without blocking links or buttons.

```tsx
<section className="relative min-h-screen overflow-hidden">
  <div className="pointer-events-none absolute inset-0" aria-hidden="true">
    <div className="hero-network-grid absolute" />
    {/* Optional blurred accent glows and tiny particles. */}
  </div>
  <div className="container relative z-10">...</div>
</section>
```

### Grid CSS

Place these styles in the project's existing component layer. Two perpendicular linear gradients draw the grid; radial gradients add violet and mint light. The transform creates depth, while the mask fades the grid before it reaches the hero edges.

```css
.hero-network-grid {
  inset: -30% -20% -8%;
  transform: perspective(900px) rotateX(54deg) rotateZ(-5deg) scale(1.22);
  transform-origin: 50% 46%;
  background-image:
    linear-gradient(rgba(46, 66, 98, 0.2) 1px, transparent 1px),
    linear-gradient(90deg, rgba(46, 66, 98, 0.2) 1px, transparent 1px),
    radial-gradient(ellipse at 48% 42%, rgba(139, 92, 246, 0.16), transparent 43%),
    radial-gradient(ellipse at 78% 68%, rgba(62, 207, 142, 0.12), transparent 40%);
  background-size: 54px 54px, 54px 54px, 100% 100%, 100% 100%;
  mask-image: radial-gradient(ellipse 88% 78% at 50% 48%, black 24%, transparent 78%);
  -webkit-mask-image: radial-gradient(ellipse 88% 78% at 50% 48%, black 24%, transparent 78%);
  opacity: 0.56;
}

.dark .hero-network-grid {
  background-image:
    linear-gradient(rgba(201, 214, 235, 0.2) 1px, transparent 1px),
    linear-gradient(90deg, rgba(201, 214, 235, 0.2) 1px, transparent 1px),
    radial-gradient(ellipse at 48% 42%, rgba(139, 92, 246, 0.2), transparent 43%),
    radial-gradient(ellipse at 78% 68%, rgba(62, 207, 142, 0.16), transparent 40%);
  opacity: 0.72;
}
```

### Tuning guide

- `perspective(900px)` controls depth; lower values exaggerate the tilt.
- `rotateX(54deg)` controls how strongly the grid recedes; `rotateZ(-5deg)` adds a slight diagonal.
- `scale(1.22)` and the negative inset prevent the rotated corners from exposing empty space.
- `background-size: 54px 54px` controls grid density.
- The radial mask's size and stop points control where the grid fades out.
- Tune line alpha and overall opacity together; the grid should stay behind text and imagery.
- Keep the light and `.dark` versions aligned so the geometry stays fixed while contrast changes with the theme.

## Verification checklist

- Check both light and dark modes; the grid lines should remain subtle but visible.
- Check the hero at desktop and mobile widths; no rotated edge should show through the section.
- Confirm that the background wrapper has `pointer-events-none` and the hero content has a higher stacking layer.
- Check all six project previews, especially the crop and contrast of their overlaid labels.
- Run `pnpm check` and `pnpm build` after code changes.
