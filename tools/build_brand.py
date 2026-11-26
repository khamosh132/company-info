#!/usr/bin/env python3
"""Builds every UHK Studios logo file (SVG + PNG) from one source.

Usage (from the repo root):
    python3 tools/build_brand.py

Needs: Python 3 and `rsvg-convert` (librsvg) for PNGs, plus Pillow for the
store graphics that must not have an alpha channel.

The lettering ("UHK", "STUDIOS") is stored as vector outlines in
tools/glyphs.json, so the files look the same everywhere and need no font.
tools/make_glyphs.py regenerates them from Montserrat if the wording changes.
"""
import json
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = json.load(open(os.path.join(ROOT, "tools", "glyphs.json")))

NAVY = "#141B3A"
ORANGE = "#FF7A12"
BLUE = "#1E88FF"
WHITE = "#FFFFFF"
LIGHT_BG = "#F5F6FA"
DARK_BG = "#0A0F22"

TOP = "M116 157 L256 84 L384 153 L359 169 L256 116 L147 171 Z"
BOT = "M149 310 L188 292 L256 328 L359 280 L384 300 L256 363 Z"

DEFS = """<defs>
<linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1FC8F0"/><stop offset="0.5" stop-color="#2B3FE0"/><stop offset="1" stop-color="#7A1FD6"/></linearGradient>
<linearGradient id="rimWarm" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#2563EB"/><stop offset="0.6" stop-color="#3B5BFF"/><stop offset="1" stop-color="#FF8A00"/></linearGradient>
<linearGradient id="rimOB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF8A00"/><stop offset="1" stop-color="#22B8FF"/></linearGradient>
<linearGradient id="ringG" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#FF3D0A"/><stop offset="0.45" stop-color="#FFB000"/><stop offset="0.6" stop-color="#22B8FF"/><stop offset="1" stop-color="#1D4ED8"/></linearGradient>
<linearGradient id="topG" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#FF3D0A"/><stop offset="0.55" stop-color="#FF8A00"/><stop offset="1" stop-color="#FFD400"/></linearGradient>
<linearGradient id="botG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22E1FF"/><stop offset="0.6" stop-color="#1D7BFF"/><stop offset="1" stop-color="#4338CA"/></linearGradient>
<linearGradient id="topP" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#FF5A00"/><stop offset="1" stop-color="#FFA81F"/></linearGradient>
<linearGradient id="botP" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3BB8FF"/><stop offset="1" stop-color="#1D5FFF"/></linearGradient>
<linearGradient id="metal" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="0.5" stop-color="#E3E7F3"/><stop offset="1" stop-color="#8E99C4"/></linearGradient>
<pattern id="stripes" width="36" height="36" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)"><rect width="36" height="36" fill="#1A2450"/><rect width="2" height="36" fill="#26336B"/></pattern>
<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="soft" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="5" stdDeviation="5" flood-color="#141B3A" flood-opacity="0.2"/></filter>
</defs>"""


def mark(ink, letters="solid", chev="solid", glow=False, depth=False, polish=False):
    """The UHK mark (two chevrons + letters) in a 512 grid."""
    f_mark = ' filter="url(#soft)"' if polish else (' filter="url(#glow)"' if glow else "")
    top = {"solid": "url(#topP)" if polish else ORANGE, "gradient": "url(#topG)", "outline": "none",
           "orange-white": ORANGE}[chev]
    bot = {"solid": "url(#botP)" if polish else BLUE, "gradient": "url(#botG)", "outline": "none",
           "orange-white": WHITE}[chev]
    cs_top = ' stroke="#FFA41B" stroke-width="4" stroke-linejoin="round"' if chev == "outline" else ""
    cs_bot = ' stroke="#22B8FF" stroke-width="4" stroke-linejoin="round"' if chev == "outline" else ""
    if letters == "outline":
        txt = f'<path d="{G["uhk"]}" fill="none" stroke="{WHITE}" stroke-width="4" stroke-linejoin="round"/>'
    else:
        fill = "url(#metal)" if letters == "metal" else ink
        stroke = ' stroke="#C9D0EA" stroke-width="2"' if letters == "metal" else ""
        f_txt = ' filter="url(#soft)"' if polish else ""
        txt = f'<path d="{G["uhk"]}" fill="{fill}"{stroke}{f_txt}/>'
    out = ""
    if depth:
        out += ('<g><path d="M116 165 L256 92 L384 161 L359 177 L256 124 L147 179 Z" fill="#5A1400"/>'
                '<path d="M149 318 L188 300 L256 336 L359 288 L384 308 L256 371 Z" fill="#0F1A5A"/>'
                f'<path d="{G["uhk"]}" fill="#060A1C" transform="translate(6,8)"/></g>')
    out += f'<path d="{TOP}" fill="{top}"{cs_top}{f_mark}/>'
    out += f'<path d="{BOT}" fill="{bot}"{cs_bot}{f_mark}/>'
    out += txt
    return out


def studios(ink, lines=True, y_shift=0, polish=False):
    h = 4 if polish else 3
    s = ""
    if lines:
        s += f'<rect x="66" y="{395 + y_shift}" width="48" height="{h}" rx="2" fill="{ink}"/>'
        s += f'<rect x="398" y="{395 + y_shift}" width="48" height="{h}" rx="2" fill="{ink}"/>'
    s += f'<path d="{G["studios"]}" fill="{ink}" transform="translate(0,{y_shift})"/>'
    return s


def svg(body, vb=(0, 0, 512, 512)):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str, vb))}" '
            f'width="{vb[2]}" height="{vb[3]}">{DEFS}{body}</svg>\n')


def badge(bg="dark", letters="white", chev="solid", frame="none", ring=False, glow=False,
          depth=False, show_studios=True, lines=False, polish=False):
    """One square 512 badge, same options as the design canvas."""
    light = bg == "light"
    ink = NAVY if light else WHITE
    bgfill = {"dark": DARK_BG, "light": LIGHT_BG, "gradient": "url(#bgGrad)", "navy": "url(#stripes)"}[bg]
    b = f'<rect width="512" height="512" fill="{bgfill}"/>'
    if frame != "none":
        stroke = {"warm": "url(#rimWarm)", "orange-blue": "url(#rimOB)"}[frame]
        fl = ' filter="url(#glow)"' if glow else ""
        b += f'<rect x="18" y="18" width="476" height="476" rx="100" fill="none" stroke="{stroke}" stroke-width="8"{fl}/>'
    if ring:
        b += '<circle cx="256" cy="236" r="168" fill="none" stroke="url(#ringG)" stroke-width="8" filter="url(#glow)"/>'
        tf = "translate(256,236) scale(0.72) translate(-256,-224)"
    elif not show_studios:
        tf = "translate(256,256) scale(1.12) translate(-256,-224)"
    else:
        tf = "translate(0,0)"
    letter_ink = ink if letters in ("white", "navy") else ink
    b += f'<g transform="{tf}">{mark(letter_ink, letters, chev, glow and not light, depth, polish)}</g>'
    if show_studios:
        b += studios(ink, lines, 56 if ring else 0, polish)
    return svg(b)


def write(rel, content):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(content)
    return path


def png(svg_path, png_path, width):
    subprocess.run(["rsvg-convert", "-w", str(width), "-b", "none", svg_path, "-o", png_path], check=True)


def main():
    FULL = (46, 66, 420, 364)
    MARK = (46, 66, 420, 315)

    # 1. Primary logo, transparent
    for ink, name in ((NAVY, "navy"), (WHITE, "white")):
        for polish, suffix in ((False, ""), (True, "-polished")):
            p = write(f"brand/logo/uhk-studios-logo-{name}{suffix}.svg",
                      svg(mark(ink, polish=polish) + studios(ink, True, 0, polish), FULL))
            png(p, p[:-4] + ".png", 2048)
            p = write(f"brand/mark/uhk-mark-{name}{suffix}.svg", svg(mark(ink, polish=polish), MARK))
            png(p, p[:-4] + ".png", 2048)

    # 2. Square transparent mark (avatars, splash screens)
    p = write("brand/mark/uhk-mark-navy-square.svg",
              svg(f'<g transform="translate(256,256) scale(1.12) translate(-256,-224)">{mark(NAVY, polish=True)}</g>'))
    png(p, p[:-4] + "-1024.png", 1024)

    # 3. The nine canvas variants + light icon
    variants = {
        "01-neon-frame-metal": dict(bg="dark", letters="metal", chev="gradient", frame="warm", glow=True, depth=True),
        "02-dark-flat": dict(bg="dark", letters="white"),
        "03-light-flat": dict(bg="light", letters="navy"),
        "04-outline-only": dict(bg="dark", letters="outline", chev="outline", frame="orange-blue"),
        "05-navy-stripes-3d": dict(bg="navy", letters="metal", chev="gradient", depth=True),
        "06-dark-icon-only": dict(bg="dark", letters="white", show_studios=False),
        "07-gradient-background": dict(bg="gradient", letters="white", chev="orange-white"),
        "08-light-with-lines": dict(bg="light", letters="navy", lines=True),
        "08b-light-icon-only-polished": dict(bg="light", letters="navy", show_studios=False, polish=True),
        "08c-light-with-lines-polished": dict(bg="light", letters="navy", lines=True, polish=True),
        "09-glowing-ring": dict(bg="dark", letters="white", ring=True, glow=True),
    }
    for name, opts in variants.items():
        p = write(f"brand/variants/{name}.svg", badge(**opts))
        png(p, p[:-4] + ".png", 1024)

    # 4. Store / web icons (square, full background, as Google Play wants)
    icons = {
        "play-developer-icon-512": dict(bg="light", letters="navy", show_studios=False, polish=True),
        "play-developer-icon-dark-512": dict(bg="dark", letters="white", show_studios=False),
    }
    for name, opts in icons.items():
        p = write(f"brand/icons/{name}.svg", badge(**opts))
        png(p, p[:-4] + ".png", 512)
    src = os.path.join(ROOT, "brand/icons/play-developer-icon-512.svg")
    for size in (16, 32, 48, 180, 192):
        png(src, os.path.join(ROOT, f"brand/icons/favicon-{size}.png"), size)
    png(os.path.join(ROOT, "brand/variants/08c-light-with-lines-polished.svg"),
        os.path.join(ROOT, "brand/icons/social-avatar-800.png"), 800)

    # 5. Play developer page header: 4096x2304, no alpha
    hdr = (f'<rect width="4096" height="2304" fill="{LIGHT_BG}"/>'
           f'<g transform="translate(2048,1152) scale(4.2) translate(-256,-247)">'
           f'{mark(NAVY, polish=True)}{studios(NAVY, True, 0, True)}</g>')
    p = write("store/graphics/play-developer-header.svg", svg(hdr, (0, 0, 4096, 2304)))
    tmp = p[:-4] + "-rgba.png"
    png(p, tmp, 4096)
    try:
        from PIL import Image
        Image.open(tmp).convert("RGB").save(p[:-4] + "-4096x2304.png")
        Image.open(tmp).convert("RGB").save(p[:-4] + "-4096x2304.jpg", quality=92)
        os.remove(tmp)
    except ImportError:
        print("Pillow missing: header left with alpha at", tmp)
    print("done")


if __name__ == "__main__":
    main()
