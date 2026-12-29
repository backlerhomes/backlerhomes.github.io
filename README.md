# Backler Homes

This Hugo site is a testbed for a future replacement for backlerhomes.com.
The opening section follows [Backler Homes](https://backlerhomes.com/).
The contact link opens the live form. Verify its section ID after any
rebuild of the live site. The local preview collects no inquiries.

The [sample interior](https://images.unsplash.com/photo-1600210492486-724fe5c67fb0)
comes from Unsplash. Replace `assets/images/interior.jpg` with an approved project photo before launch.
The local Latin webfonts come from Fontsource with licenses in `static/fonts/`.

The exterior studio compares three themes for a siding color picker.
The bungalow is an illustration. The colors are approximate.

## Local preview

From this directory, use Make and Docker Compose v2 with a running Docker daemon.

```sh
make serve
```

Open [localhost:1316](http://localhost:1316/). Hugo watches the mounted
source and renders in memory. Stop the server with Ctrl+C.

- `make toolchain-status` prints the container's Hugo version.
- `make render` produces the minified Pages artifact in `public/`.
- `make check` runs the same render and Python 3 smoke checks as CI.

## Try a theme

Switch among Classic, Garden and Blueprint with the radio buttons. Choose a color
and switch themes again to compare the same exterior. On wide screens
Blueprint moves the swatches beside the illustration.

All three themes use the same Hugo template. To try another CSS theme, add a
radio with a unique ID to the theme group in `layouts/home.html` and scope
its overrides in `assets/studio.css` with `.studio:has(#your-id:checked)`.
Use the existing color and font variables. Edit `data/siding.yaml` to change
the available finishes. Use six-digit hex colors and distinct names.

For a separate Hugo theme, test the module on a branch, pin its version
and keep the same content for comparison. Keep each new interaction in
its own partial.

## GitHub Pages

The preview targets [backlerhomes.github.io](https://backlerhomes.github.io/).
Keep the custom domain blank and leave DNS for backlerhomes.com unchanged.
The preview can be public even when the source is private. The noindex
directive asks search engines to skip it and provides no access control.

### First publication

1. Check [Pages settings](https://github.com/backlerhomes/backlerhomes.github.io/settings/pages)
   and confirm that the account plan supports Pages for this repository.
   Choose **GitHub Actions** as the source. Leave the custom domain blank.
2. Check that Actions is enabled and the four pinned actions in
   [pages.yml](.github/workflows/pages.yml) are allowed. Under
   [Actions variables](https://github.com/backlerhomes/backlerhomes.github.io/settings/variables/actions),
   add the repository variable `PAGES_ENABLED` with the value `true`.
3. When ready to publish, push the local commit with `git push -u origin main`.
   Check the [workflow run](https://github.com/backlerhomes/backlerhomes.github.io/actions/workflows/pages.yml)
   and the deployed homepage, galleries and room links.

If the empty repository needs a first push before Pages can be configured,
leave the variable unset for that push. Complete the settings above and
choose **Run workflow** on `main` to publish the same commit.

Pull requests run checks only. The workflow uploads and deploys the built
`public/` directory only for enabled pushes or manual runs on `main`.
No personal token or publication branch is required. Disabling the
variable stops future deployments and leaves any published site online.

See [GitHub's Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)
before choosing hosting for the eventual business site.

## Maintenance

Update the official Hugo image tag and digest together in `compose.yaml`.
Review release changes, update action commit SHAs with their version
comments, run `make check` and repeat the browser checks in [AGENTS.md](AGENTS.md).

## Projects and renovations

The Classic homepage shows the first three projects by ascending weight.
[All projects](http://localhost:1316/projects/) lists the full collection.
[Renovations](http://localhost:1316/renovations/) groups projects by room.
The example galleries use stock photos for design studies. A gallery may
combine different properties. Each original filename is the Unsplash image
ID with the `photo-` prefix removed, for example
[the kitchen cover](https://images.unsplash.com/photo-1556912167-f556f1f39fdf).

To add a project, create `content/projects/<slug>/index.md` beside the
approved web-ready photos. Hugo publishes these originals for the enlarged
view, so remove sensitive metadata before adding files. Use this front matter
followed by the project description in Markdown.

```yaml
---
title: Garden house
weight: 20
example: true
renovations: [kitchen, living-room]
gallery:
  - file: kitchen.jpg
    alt: White kitchen beyond a pair of low sofas
    caption: The seating keeps the view into the kitchen open.
---
```

The first photo supplies the cover. Add more entries in viewing order.
Keep `example: true` on sample content. Use one project bundle even when
several rooms are involved. Define each room in
`content/renovations/<slug>/_index.md` with a display title, weight and
short introduction. Assign the slug to a project to populate the room.
Room categories describe the examples and do not establish a service list.

Check that each room links back to its projects. Open a photo, try the
previous and next buttons and arrow keys, then press Escape. With scripts
disabled, each photo links directly to its full-size file.

## Sample testimonials and social posts

The Classic homepage collects [fictional testimonials](http://localhost:1316/#testimonials)
and [simulated posts](http://localhost:1316/#updates) from project bundles.
Each project shows its own entries. No social accounts, embeds or API keys
are involved. With JavaScript disabled, all testimonials remain visible.

In a project's front matter, add an optional `sample_testimonial` with
`name` and `quote`. To include a gallery photo in the feed, add a
`sample_post` beside its caption with a quoted ISO date (`YYYY-MM-DD`)
and `text`. Hugo sorts posts newest first and links each to its photo.
See [Garden house](content/projects/garden-house/index.md) for an example.

Remove sample entries before a production launch. Keep approved customer
quotes separate from fictional examples and preserve the original wording.

## Before and after

To enable the slider, add a `before` mapping to a gallery entry in a
project's Markdown file. The gallery entry itself supplies the after photo.

```yaml
    before:
      file: comparisons/walnut-island.png
      alt: Honey oak cabinets, peach tile and brass pendant lights
      simulated: true
```

The file path is relative to `assets/`. Each demo uses an AI-generated
interpretation of the stock photo. Keep the simulation label in place.
For a real pair, use approved photos taken from the same position with
matching crops, update both descriptions and set `simulated: false`.

Drag the divider or focus it and press the arrow keys. Home shows the
entire after photo and End shows the entire before view. With JavaScript
disabled, the images appear one above the other.

The homepage shows the first comparison from each project in weight order.
Previous and Next cycle through the rooms, keeping the divider position for
each room until the page reloads. Without scripts, all pairs appear in order.
