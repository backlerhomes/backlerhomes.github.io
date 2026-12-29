# Backler Homes repository guide

Keep this guide specific to the testbed. See [README.md](README.md) for
preview, maintenance and Pages setup.

## Sources and workflow

- Use Make for Docker Compose builds and previews. Keep Hugo pinned in
  `compose.yaml` and GitHub Actions pinned to full commit SHAs.
- Edit site settings in `hugo.toml`, copy in `content/`, choices in `data/`,
  markup in `layouts/` and styles in `assets/`. Never hand-edit `public/`
  or `resources/_gen/`.
- Share content across themes. Scope experiments to their own partials
  and styles. Use Hugo URL helpers for local assets and links.
- Run `make check` before submitting changes. For layout or interaction
  changes, use `make serve` and check all three studio themes at phone and desktop
  widths. Tab to each group, use arrow keys to change choices and verify
  visible focus, siding changes and selection across theme switches.

## Preview boundaries

- Keep the GitHub Pages URL, noindex directive and deployment gate until
  publication plans change. Leave backlerhomes.com, DNS and CNAME alone.
- Label illustrative work. Publish only approved project photos and
  testimonials. Preserve quotations and attribution. Remove location
  metadata and identifying details from public media unless approved.
- Keep private originals, credentials and API tokens out of the repository
  and browser. Prefer local assets. Give third-party feeds a usable fallback
  and load embeds only after a visitor opts in.

## Commits

Use imperative Conventional Commit subjects of at most 72 characters.
Use scopes only for established areas. Explain non-obvious decisions in
short lowercase bullets. Keep branch-wide issue references in the PR.

## Project galleries

- Follow the [project model](README.md#projects-and-renovations). Keep one
  bundle per project and assign all relevant renovation slugs to it.
- Gallery originals are public. Keep the example label on stock imagery.
  Test the room links, enlarged photos and keyboard controls after changes.
