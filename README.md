# UHK Studios

Shared brand and business assets for every UHK Studios app and game: logos, icons,
store copy, privacy policies and anything else that is studio-wide rather than
specific to one app.

> **Public repo.** Never commit keystores, `key.properties`, API keys, service
> account files or passwords here. `.gitignore` blocks the common ones.

## What's where

| Folder | What's inside |
|---|---|
| [`brand/logo/`](brand/logo) | Main logo ("UHK" + chevrons + "— STUDIOS —"), transparent, navy and white, plain and polished. SVG + 2048 px PNG |
| [`brand/mark/`](brand/mark) | The UHK mark on its own (no "STUDIOS"), transparent, plus a square 1024 px version |
| [`brand/icons/`](brand/icons) | Google Play developer icon (512×512), dark alternative, favicons, social avatar |
| [`brand/variants/`](brand/variants) | All 11 badge variants (neon, dark, light, outline, stripes, gradient, ring…) as SVG + 1024 px PNG |
| [`brand/README.md`](brand/README.md) | Colours, fonts, spacing and do's and don'ts |
| [`store/`](store) | Play Console checklist, developer profile text, store-listing template, sample listings, header graphic |
| [`legal/`](legal) | Privacy policy templates (general + kids), terms of use template |
| [`press/`](press) | "About UHK Studios" text in short, medium and long lengths |
| [`docs/`](docs) | Studio website + hosted privacy policies (GitHub Pages) |
| [`archive/`](archive) | Every earlier logo idea and name concept, the ChatGPT reference images, and the original design source files |
| [`tools/`](tools) | `build_brand.py` regenerates every logo file from one source |

## Quick reference

| | |
|---|---|
| Studio name | **UHK Studios** |
| Navy | `#141B3A` |
| Orange | `#FF7A12` |
| Blue | `#1E88FF` |
| Light background | `#F5F6FA` |
| Dark background | `#0A0F22` |
| Logo font | Montserrat (Black for "UHK", Bold for "STUDIOS"), already converted to outlines |
| Play developer icon | [`brand/icons/play-developer-icon-512.png`](brand/icons/play-developer-icon-512.png) |
| Play header image | [`store/graphics/play-developer-header-4096x2304.jpg`](store/graphics/play-developer-header-4096x2304.jpg) |

## Website and privacy policies (GitHub Pages)

The `docs/` folder is a ready-made website. To switch it on:

1. Repo **Settings → Pages**.
2. Source: **Deploy from a branch**, branch **main**, folder **/docs** → Save.
3. After a minute it is live at `https://khamosh132.github.io/company-info/`.

Privacy policy links for the Play Console then look like:

- General: `https://khamosh132.github.io/company-info/privacy/`
- Kids apps: `https://khamosh132.github.io/company-info/privacy/kids.html`

Search the repo for `[` placeholders (like `[CONTACT EMAIL]`) and fill them in before
using any page publicly.

## Rebuilding the logo files

```bash
python3 tools/build_brand.py
```

Needs `rsvg-convert` (librsvg) and Pillow. Change colours or shapes in
`tools/build_brand.py` and every file in `brand/` and `store/graphics/` is rebuilt.

## Rights

All logos and artwork © UHK Studios. All rights reserved. They are not licensed for
use by others.
