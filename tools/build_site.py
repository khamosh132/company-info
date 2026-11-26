#!/usr/bin/env python3
"""Builds the GitHub Pages site in docs/ from the markdown in legal/.

Usage (from the repo root):  python3 tools/build_site.py
Needs: pip install markdown
"""
import os
import shutil
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")

CSS = """
:root{--navy:#141B3A;--orange:#FF7A12;--blue:#1E88FF;--light:#F5F6FA}
*{box-sizing:border-box}
body{margin:0;font-family:Montserrat,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--navy);background:var(--light);line-height:1.65}
header{background:#fff;border-bottom:1px solid #E3E6F0}
header .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap}
header img{height:56px;display:block}
nav a{margin-left:18px;font-weight:600;font-size:15px}
.wrap{max-width:860px;margin:0 auto;padding:20px 24px}
a{color:#1563D6}
main .wrap{padding-top:40px;padding-bottom:64px}
h1{font-size:2.1rem;line-height:1.2;margin:0 0 8px}
h2{margin-top:2.2rem;font-size:1.35rem}
.hero{text-align:center;padding:72px 24px 48px}
.hero img{width:min(380px,80%);height:auto}
.hero p{font-size:1.2rem;max-width:600px;margin:24px auto 0}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px;margin-top:32px}
.card{background:#fff;border:1px solid #E3E6F0;border-radius:16px;padding:20px}
.card h3{margin:0 0 6px}
.tag{display:inline-block;font-size:12px;font-weight:700;color:var(--orange);letter-spacing:1px;text-transform:uppercase}
footer{border-top:1px solid #E3E6F0;background:#fff;font-size:14px}
footer .wrap{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px}
code{background:#E9ECF5;padding:2px 6px;border-radius:6px}
"""

def page(title, body, depth=0):
    up = "../" * depth
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="icon" href="{up}assets/favicon-32.png">
<link rel="apple-touch-icon" href="{up}assets/favicon-180.png">
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<header><div class="wrap">
<a href="{up}index.html"><img src="{up}assets/uhk-studios-logo-navy.svg" alt="UHK Studios"></a>
<nav><a href="{up}index.html#apps">Apps</a><a href="{up}privacy/">Privacy</a><a href="{up}index.html#contact">Contact</a></nav>
</div></header>
<main>{body}</main>
<footer><div class="wrap"><span>© 2026 UHK Studios</span>
<span><a href="{up}privacy/">Privacy Policy</a> · <a href="{up}privacy/kids.html">Kids Privacy</a> · <a href="{up}terms.html">Terms</a></span></div></footer>
</body>
</html>
"""

def md(path):
    return markdown.markdown(open(os.path.join(ROOT, path)).read(), extensions=["tables"])

def write(rel, html):
    p = os.path.join(DOCS, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(html)

def main():
    assets = os.path.join(DOCS, "assets")
    os.makedirs(assets, exist_ok=True)
    open(os.path.join(assets, "site.css"), "w").write(CSS.strip() + "\n")
    for src in ["brand/logo/uhk-studios-logo-navy.svg", "brand/icons/favicon-32.png",
                "brand/icons/favicon-180.png", "brand/icons/favicon-192.png"]:
        shutil.copy(os.path.join(ROOT, src), assets)

    home = """
<section class="hero">
<img src="assets/uhk-studios-logo-navy.svg" alt="UHK Studios">
<p>Playful learning games for kids, creative apps for all ages, and handy tools for everyday life.</p>
</section>
<div class="wrap">
<h2 id="apps">Our apps</h2>
<div class="cards">
<div class="card"><span class="tag">Coming soon</span><h3>Little Play Hub</h3><p>Learning games for ages 3–5: letters, numbers, memory and more.</p></div>
<div class="card"><span class="tag">Coming soon</span><h3>ColorPop</h3><p>Tap-to-fill coloring with fun brushes for little artists.</p></div>
<div class="card"><span class="tag">Coming soon</span><h3>Warranty Vault</h3><p>Save receipts and get reminded before warranties run out.</p></div>
</div>
<h2 id="about">About</h2>
<p>UHK Studios is an independent app and game studio. Every app is designed to be easy to pick up, kind to your privacy and polished down to the details.</p>
<h2 id="contact">Contact</h2>
<p>Questions, feedback or support: <a href="mailto:[CONTACT EMAIL]">[CONTACT EMAIL]</a></p>
</div>"""
    write("index.html", page("UHK Studios", home))
    write("privacy/index.html", page("Privacy Policy · UHK Studios",
          f'<div class="wrap">{md("legal/privacy-policy-template.md")}</div>', 1))
    write("privacy/kids.html", page("Kids Privacy Policy · UHK Studios",
          f'<div class="wrap">{md("legal/privacy-policy-kids-template.md")}</div>', 1))
    write("terms.html", page("Terms of Use · UHK Studios",
          f'<div class="wrap">{md("legal/terms-of-service-template.md")}</div>'))
    open(os.path.join(DOCS, ".nojekyll"), "w").close()
    print("site built in docs/")

if __name__ == "__main__":
    main()
