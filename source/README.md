# Srk Soft Tools - how it works
`python build.py` (inside this folder) builds the website into `dist/`. Upload/push `dist/` to Cloudflare Pages.

## First time
1. Open **config.py**: set `SITE` (your real address), `MAIL` (your real email) and check `LINKS`.
2. Optional but recommended: `python get_libs.py` (downloads 3 helper libraries into `vendor/` so the site does not depend on a CDN).
3. `python build.py`, then test with `npx serve dist`.

| File | What it is |
|---|---|
| config.py | site address, email, your social links |
| tools.py | the LIST of tools: title, text, options, FAQ, about, tips. One dict per tool |
| js/core.js | shared engine for file tools (drop zone, list, progress, downloads) |
| js/<tool>.js | the logic of ONE tool |
| css/style.css | the look (colors are at the top) |
| build.py | makes every page, sitemap, robots.txt and security headers |

## Add a tool in 3 steps
1. **tools.py** - add a dict to `TOOLS` (copy a similar one). Set `s` (url name), `n`, `t` (title under 60 chars), `d`, `intro`, `steps`, `faq`, `o` (options HTML). Add `ICONS[...]`, `GROUP[...]` and an `about`/`tips` entry in `EXTRA`.
   `kind="file"` = drop-zone tool (default), `kind="text"` = your own HTML in `o`.
   A *shortcut page* (like webp-to-jpg) reuses an existing tool: use `shortcut(...)` and `js="existing-tool"`.
2. **js/<slug>.js** - file tool: `Core.start({ each: async file => ({ blob, name }) })` (see convert-image.js). Text tool: use the element ids from `o`.
3. `python build.py`, test, `git push`.

## Security notes
- `_headers` (made by build.py) sets a strict Content-Security-Policy. If you add Google AdSense or analytics later, add their domains to `CSP` in build.py.
- If the HEIC tool shows a script error in the browser console, tell me; the fix is a small CSP change.

## Keep Google happy
Unique title and description per page, real helpful text (no copy-paste), no fake ratings or reviews, no empty ad boxes, a privacy policy that mentions ad cookies before you turn ads on.
