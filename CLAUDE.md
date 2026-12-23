# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Astro Starlight documentation site. Uses Astro v5 with the Starlight integration for structured documentation.

## Git

Branch off `main` using the naming convention `main.<feature>` (e.g. `main.ci-fixes`).

## Commands

| Command | Action |
|---|---|
| `npm run dev` | Start dev server at `localhost:4321` |
| `npm run build` | Production build to `./dist/` |
| `npm run preview` | Preview production build locally |
| `npm run astro -- --help` | Astro CLI help |

No test framework is configured.

## Architecture

- **Framework:** Astro 5 + Starlight (`@astrojs/starlight`)
- **Config:** `astro.config.mjs` — Starlight plugin config, sidebar structure, site metadata
- **Content:** `src/content/docs/` — Markdown/MDX files, file paths map directly to URL routes
- **Content schema:** `src/content.config.ts` — uses Starlight's `docsLoader()` and `docsSchema()`
- **Static assets:** `public/` for files served as-is, `src/assets/` for processed images
- **TypeScript:** Strict mode via `astro/tsconfigs/strict`

## Sidebar Configuration

The sidebar is defined in `astro.config.mjs`. Sections can use explicit entries or `autogenerate` from a directory:

```js
sidebar: [
  { label: 'Guides', items: [{ label: 'Example Guide', slug: 'guides/example' }] },
  { label: 'Reference', autogenerate: { directory: 'reference' } },
]
```

The **Software** section is listed by hand, grouped and ordered like the tabs in the sndwrks local app (Overview, Haze Watch, Router, Macros, Devices, Chat, Utility, Settings). A new page under `products/sndwrks-local/software/` must be added to that list in `astro.config.mjs` or it will not appear in the sidebar.

## Adding Content

Add `.md` or `.mdx` files to `src/content/docs/`. Each file needs frontmatter with at least `title`. MDX files can import and use Starlight components (e.g., `<Card>`, `<CardGrid>`).

## Writing

New text should read like the pages already here. Read a neighboring page before writing.

### Voice

- **"We" is sndwrks, "you" is the reader.** "We recommend one PSU into UPS power and one into non-UPS power." "We find it's helpful to add **In** or **Out** to the name."
- **Short, plain sentences with contractions.** Say what to click and what happens. "Click a key in the grid to edit it."
- **Give the reason in show terms when there is one.** "Stopping a show should be easy, and restarting it should be deliberate." "A server that comes back from a power cut and immediately starts hazing an empty room [...] is not the surprise you want."
- **Use real show examples**: a console `GO`, a Videohub going to black for a monitor blackout, `Main PA`, `Top of Show`. Never `Demo …` or `test`.
- **Steps are imperative and numbered** inside `<Steps>`. One action per step.
- **UI labels in bold, spelled exactly as the app spells them.** Keys, addresses, values and permissions in backticks.
- **Permissions in arrow style**: `devices -> tags -> view`, not dotted keys.
- **American English** in prose.
- **Leave feature flags out.** No "if this is enabled on your server". Name a permission if one applies.

### Professional whimsy

A sndwrks value is professional whimsy. The docs are fun and human, and they still get the point across first. These are the model:

> Woo hoo! You just unboxed your super sweet sndwrks server. This is all very exciting. Let's get it rocking!

> sndwrks control IRL! Plug a Stream Deck into a computer, open Boop, and blammo, you can set up and control the surface from the server.

> Well, we have a unique solution to that: the Delete Button! Wow!

> Please don't paste anything sensitive in there, or do, live your truth, just know that we read these things.

How to use it:

- **Rarely.** Most pages have none, and a long page has one or two. A page that jokes in every section is wrong.
- **Never at the expense of the point.** The second example is a joke and also tells you exactly what to do. If the playful line could be deleted without losing information the reader needs, that is fine; if the information only exists inside the joke, rewrite it.
- **Put it where the reader has room for it**: a page or section opener, a "That's it!" at the end. Keep it out of numbered steps, tables, permission lists, and danger or caution asides.
- **It sounds like a person on the crew**, not marketing copy. No puns for their own sake, no emoji, no forced enthusiasm on a dry reference section.
- **When in doubt, leave it out.** A plain page is fine. A try-hard page is not.

### Leave out the obvious

Don't document what the user will plainly see for themselves. If someone doing the step can't miss it, leave it out. Examples that were cut from the device tags section:

- "The color is picked for you." Creating a tag shows it with a color.
- "Every device type can be tagged." Nothing suggests otherwise.
- "You can tag a new device before you save it for the first time." The field is right there on a new device.
- Listing what a dialog contains (a name, eight colors, a delete button) next to a screenshot of it.
- Restating how Save and Discard work on a dialog that has Save and Discard buttons.

Write what they need to do and what would surprise them: limits, permissions, things that can't be undone, behavior that isn't visible on screen. A source work order listing a fact is not a reason to include it.
