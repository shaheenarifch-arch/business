# BusinessBuy.site

- `assets/look.css` and `scripts/apply_look.py` give every page the same header, fonts and colors. New pages get them from the Product carousel workflow. When you change look.css, raise the `?v=` number in the pages and in `scripts/apply_look.py` so Cloudflare serves the new file.
- Home page listings: each `<li class="rw">` holds the numbers the calculators use: `data-p` (asking price, US dollars), `data-e` (yearly earnings in US dollars, 0 = the seller doesn't list them), `data-c` (us, ca, uk, au, eu) and `data-h` (the product address at worldbusinessesforsale.com). Copy figures from the listing. Never guess earnings.
- The page checks the marketplace on each visit: sold businesses disappear and prices refresh.
- `/tools/` holds the partner sections that used to be on the home page.
- Brand files and colors: `assets/brand/README.md`. Loan rate background: https://www.sba.gov/funding-programs/loans/7a-loans
