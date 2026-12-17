# Adventures in Colour

Static site for [adventuresincolour.co.uk](https://www.adventuresincolour.co.uk) —
seasonal colour analysis with Aliss Andersen, Exeter.

Converted from Wix to plain HTML/CSS. No build step, no framework, no
dependencies: what's in the repo is what gets served.

## Structure

```
index.html                      Home
find-your-colours/              Individual consultations
group-sessions/                 Group colour sessions
about-me/                       About Aliss
get-in-touch/                   Contact form
copy-of-find-your-colours-1/    Redirect stub for the old Wix URL
404.html                        Not-found page

assets/css/style.css            All styling (design tokens at the top)
assets/js/nav.js                Mobile menu toggle
assets/js/contact.js            Contact form submission
assets/img/                     Photography and artwork

CNAME                           Custom domain for GitHub Pages
.nojekyll                       Serve files as-is, skip Jekyll processing
robots.txt, sitemap.xml         Search engines
tools/fetch-missing-images.sh   Recovers two images the scrape missed
```

## Editing

Everything is hand-written HTML. To change wording, open the relevant
`index.html` and edit the text.

Colours, fonts and spacing all come from custom properties at the top of
`assets/css/style.css`:

| Token                         | Value                  | Used for                         |
| ----------------------------- | ---------------------- | -------------------------------- |
| `--indigo`                    | `#526098`              | Site title, headings, lead text  |
| `--periwinkle`                | `#9CA8D8`              | Signature, accents, form borders |
| `--button` / `--button-hover` | `#7B92EE` / `#5A6BB0`  | Pill buttons                     |
| `--panel`                     | `rgba(90,107,176,.28)` | Tinted content blocks            |
| `--ink`                       | `#2A2A2A`              | Body text                        |

### Fonts

The original Wix site used three commercially licensed fonts. Their EULAs
don't permit shipping the binaries in a public repo, so two of them have
open-licence stand-ins from Google Fonts, picked to match the originals'
structure rather than just their vibe:

| Original            | Licence                           | Stand-in            | Why                                                                                         |
| ------------------- | --------------------------------- | ------------------- | ------------------------------------------------------------------------------------------- |
| Garet Book          | Type Forward, all rights reserved | **Poppins**         | Both geometric with a single-storey `a` and a circular `o`                                  |
| Duase Light Display | Álvaro Thomaz, MyFonts EULA       | **Julius Sans One** | Light, wide, and unicase — Duase's lowercase sit at cap height, and Julius does the same    |
| Thesignature        | Khurasan, see below               | **SVG artwork**     | Original lettering, outlined; no font file in the repo                                      |

The stand-ins are loaded from the Google Fonts CDN via a `<link>` in each page's
`<head>`. To swap any of them, change the `<link>` and the matching
`--font-*` token in `assets/css/style.css` — nothing else references the font
names.

One deliberate difference: Garet Book was a _light_ (300) face, and the
original site rendered body copy in it. Body text here is Poppins 400 instead,
because 300 at this size can look weak on Windows. If you want the airier
original feel, add `300` to the `<link>` and set `font-weight: 300` on `body`.

`--weight-bold` is 600 because Poppins 600 reads closer to Garet Book than a
full 700.

**Script lines.** "Aliss Andersen" and "Colourful things coming your way" are
Thesignature lettering converted to outlines: `assets/img/signature.svg` and
`assets/img/banner-script.svg`. Changing the wording means generating a new
SVG and updating the `alt` text on every page. Source:
[Thesignature on FontSpace](https://www.fontspace.com/thesignature-font-f86307),
whose description says it is free "for personal use and commercial use". Its
"License Info" line says "Freeware, commercial use requires donation"; we've
taken the description as the correct one.

**Going back to the original fonts** is a one-line change per font _if_ you
clear the licensing — see "Known gaps" below.

**Self-hosting instead of the CDN.** The Google Fonts CDN sends visitors' IP
addresses to Google, which is a grey area under UK/EU data protection rules
(a German court ruled against it in 2022). It's also one fewer third-party
request if you self-host. To do that: download the woff2 files from
[google-webfonts-helper](https://gwfh.mranftl.com/fonts), drop them in
`assets/fonts/`, add `@font-face` rules to the top of `style.css`, and delete
the three `<link>` tags. Worth doing before you promote the site widely.

The header and footer are duplicated across the five pages (no templating —
that's the trade-off for having no build step). If you change the nav, change
it in all of them.

### Preview locally

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>. Use a server rather than opening the files
directly — paths are root-relative (`/assets/...`) and won't resolve over
`file://`.

## Contact form

The Wix form posted to Wix's backend, which is gone. It now posts to
[Formspree](https://formspree.io) instead — free tier, 50 submissions/month, no
server needed.

**Setup (two minutes):**

1. Sign up at [formspree.io](https://formspree.io) with
   `aliss@adventuresincolour.co.uk`.
2. Create a new form; copy its endpoint (`https://formspree.io/f/xxxxxxxx`).
3. In `get-in-touch/index.html`, replace `YOUR_FORM_ID` in the form's `action`
   with that ID.
4. Submit the form once and confirm the address when Formspree emails you.

Until step 3 is done the form disables itself and shows the email address
instead, so it never silently swallows a message.

Submissions are sent via `fetch` so the visitor stays on the page and sees
"Thanks, I'll be in touch soon!" — matching the original. A hidden honeypot
field catches naive bots. [Web3Forms](https://web3forms.com) works as a
drop-in alternative if you'd rather not have a submission cap.

## Deploying to GitHub Pages

```bash
git init
git add .
git commit -m "Convert site from Wix to static HTML"
git branch -M main
git remote add origin git@github.com:<you>/<repo>.git
git push -u origin main
```

Then in the repo: **Settings → Pages → Source: Deploy from a branch → `main` /
(root)**.

### Custom domain

`CNAME` is already set to `www.adventuresincolour.co.uk`. At your DNS provider:

| Type  | Name  | Value             |
| ----- | ----- | ----------------- |
| CNAME | `www` | `<you>.github.io` |
| A     | `@`   | `185.199.108.153` |
| A     | `@`   | `185.199.109.153` |
| A     | `@`   | `185.199.110.153` |
| A     | `@`   | `185.199.111.153` |

The `A` records make the apex `adventuresincolour.co.uk` redirect to `www`.
Once DNS resolves, tick **Enforce HTTPS** in the Pages settings.

The domain is currently registered through Wix, so you'll need to either move
the nameservers or edit the DNS records there.

## Known gaps

**Two images are low-resolution placeholders.** The scrape only captured Wix's
blurred loading placeholders for them, not the originals:

- `assets/img/banner-LOWRES.jpg` — background of the "colourful things coming
  your way" strip. Currently sitting under a colour gradient that hides most of
  the blur, so it reads acceptably, but it isn't the real photo.
- `assets/img/lipstick-LOWRES.jpg` — a "lipstick swatch test" photo used on the
  home page. **Not currently placed on any page**, since 115×172 blurred is too
  degraded to use.

Run `./tools/fetch-missing-images.sh` to pull the full-resolution originals from
the Wix CDN (still serving them at the time of writing), then update the
`.banner` rule in `assets/css/style.css`.

**The original fonts are not in this repo.** Garet Book and Duase Light Display
are commercially licensed, and Thesignature's page doesn't mention
redistribution; serving them from the site is
normal licensed use, but committing the binaries to a public repo is
redistribution, which needs permission. The font files are still in the
Wix export on disk (`static.wixstatic.com/ufonts/`) if you clear the licensing
and want them back. Two of the three foundries are directly contactable —
Khurasan at khurasantype@gmail.com, Type Forward via typeforward.com; the
MyFonts licence covering Duase is the most restrictive. If you get permission,
restoring a font means adding an `@font-face` rule and changing one
`--font-*` token.

**Original page structure.** The Wix export is still on disk in
`www.adventuresincolour.co.uk/`, `static.wixstatic.com/` etc. Those folders are
gitignored, so they won't be committed — keep them as reference until you're
happy with the rebuild, then delete them.

**Wording fixes.** Two small errors in the original copy were corrected: "Your
wardrobe you wear" → "The wardrobe you wear", and a misspelt
`aliss@aventuresincolour.co.uk` (missing "d") on the contact page.
