"""Gives every page the shared BusinessBuy look: the stylesheet link and the site header.
Safe to run again. Runs in .github/workflows/product-carousel.yml, so new blog posts get it too.
Help: https://docs.github.com/actions"""
import pathlib, re
CSS = '<link rel="stylesheet" href="/assets/look.css?v=1">'
L = [("/#listings", "For sale"), ("/#check", "Would it pay you?"), ("/services/", "How to buy"), ("/blog/", "Guides"), ("/tools/", "Tools"), ("/contact/", "Contact")]
links = "".join(f'<a href="{h}">{t}</a>' for h, t in L)
HEADER = ('<header class="bbh"><a class="lg" href="/"><img src="/assets/brand/businessbuy-mark.svg" width="42" height="42" alt="BusinessBuy logo">BusinessBuy</a>'
          f'<nav aria-label="Main">{links}</nav><details><summary>Menu</summary><div>{links}</div></details></header>')
# the older top bars, headers and phone menus this replaces
OLD = [r'<div class="topbar">.*?</div></div></div>\s*', r'<div class="bb-top">.*?</div></div>\s*', r'<div class="bb-hdr".*?</div></div>\s*(?=<div class="bb-menu")',
       r'<div class="bb-menu".*?</div>\s*', r'<nav class="mobile-menu".*?</nav>\s*', r'<script id="bb-menu-js">.*?</script>\s*', r'<header(?: class="bb-header")?>.*?</header>\s*']
if __name__ == "__main__":
    n = 0
    for p in sorted(pathlib.Path(".").rglob("*.html")):
        if any(x.startswith(".") for x in p.parts) or p.name.startswith("google"):
            continue
        s = p.read_text(encoding="utf-8")
        if 'http-equiv="refresh"' in s or "<body" not in s or "look.css" in s:
            continue
        i = s.index("<body")
        head, body = s[:i], s[i:]
        for o in OLD:
            body = re.sub(o, "", body, count=1, flags=re.S)
        body = re.sub(r"(<body[^>]*>)", lambda m: m[1] + HEADER, body, count=1)
        s = head.replace("</head>", CSS + "\n</head>", 1) + body
        p.write_text(s, encoding="utf-8")
        n += 1
    print("pages given the shared look:", n)
