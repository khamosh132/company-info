# UHK Studios brand guide

## The logo

![UHK Studios logo](logo/uhk-studios-logo-navy.png)

The logo has three parts:

1. **Orange chevron** on top
2. **UHK** in heavy navy letters
3. **Blue chevron** underneath, tucked behind the letters
4. **— STUDIOS —** below, with a thin line on each side

### Which file to use

| Situation | File |
|---|---|
| Light background, enough room | `logo/uhk-studios-logo-navy.svg` / `.png` |
| Dark background, enough room | `logo/uhk-studios-logo-white.svg` / `.png` |
| Small spaces (splash corner, credits, watermark) | `mark/uhk-mark-navy` or `mark/uhk-mark-white` |
| Square avatar or splash screen | `mark/uhk-mark-navy-square-1024.png` |
| Google Play developer icon | `icons/play-developer-icon-512.png` |
| Website favicon | `icons/favicon-32.png`, `icons/favicon-192.png` |
| Social profiles (X, YouTube, itch.io…) | `icons/social-avatar-800.png` |

"Polished" files add a soft shadow and gentle gradients on the chevrons. Use them on
plain, light backgrounds. Use the plain files when the logo is small or printed in one
colour.

Always prefer the **SVG** when the tool accepts it. It stays sharp at any size.

### Variants

`variants/` keeps every badge style explored so far, so they're available later
(for seasonal themes, event banners or a dark-mode splash):

| File | Style |
|---|---|
| `01-neon-frame-metal` | Dark, neon blue-to-orange frame, metallic letters, 3D shadow |
| `02-dark-flat` | Dark background, flat colours |
| `03-light-flat` | Light background, flat colours |
| `04-outline-only` | Line-art letters and chevrons, orange-to-blue frame |
| `05-navy-stripes-3d` | Navy striped background, metallic 3D letters |
| `06-dark-icon-only` | Dark, mark only |
| `07-gradient-background` | Cyan-to-purple gradient, white letters |
| `08-light-with-lines` | **Primary.** Light, flat, lines around STUDIOS |
| `08b-light-icon-only-polished` | **Primary icon.** Light, mark only, polished |
| `08c-light-with-lines-polished` | Primary logo, polished |
| `09-glowing-ring` | Dark, glowing orange-to-blue ring |

## Colours

| Name | Hex | Use |
|---|---|---|
| UHK Navy | `#141B3A` | Letters, text, lines |
| UHK Orange | `#FF7A12` | Top chevron, highlights, call-to-action buttons |
| UHK Blue | `#1E88FF` | Bottom chevron, links, secondary buttons |
| Light | `#F5F6FA` | Light backgrounds |
| Dark | `#0A0F22` | Dark backgrounds |
| White | `#FFFFFF` | Letters on dark backgrounds |

Polished gradients: orange `#FF5A00 → #FFA81F`, blue `#3BB8FF → #1D5FFF`.

Ready-made code: [`colors.json`](colors.json), [`colors.dart`](colors.dart) (Flutter),
[`UHKColors.cs`](UHKColors.cs) (Unity).

## Type

- **Logo:** Montserrat Black (UHK) and Montserrat Bold with wide letter spacing (STUDIOS).
  The logo files already have the letters converted to shapes, so no font is needed.
- **Studio text** (website, credits, store graphics): Montserrat. It's free on Google Fonts.

## Spacing

Keep clear space around the logo equal to the height of the **H** in UHK. Don't let
other text or images inside that space.

Minimum sizes: full logo 120 px wide; mark 32 px wide.

## Don'ts

- Don't stretch, squash or rotate the logo.
- Don't swap the chevron colours (orange is always on top).
- Don't put the navy logo on dark backgrounds. Use the white version.
- Don't add effects (outlines, glows) to the primary logo. Use a variant from
  `variants/` instead.
- Don't redraw "UHK" in another font.
