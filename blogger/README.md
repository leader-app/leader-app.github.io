# LEADER website on Blogger

A Blogger copy of https://leader-app.github.io, built from the site files in this repo. The GitHub Pages site itself is not touched: this folder is separate and nothing links to it.

| File | What it is |
|---|---|
| `leader-blogger-theme.xml` | The theme. Blogger, Theme, Restore. Holds the CSS, menu, footer, scripts and the **Home** page. |
| `pages/features.html`, `download.html`, `privacy.html`, `terms.html`, `contact.html` | The body of the five Blogger **Pages**. Paste each into a page's HTML view. |
| `pages/PAGES.md` | The title, permalink and search description to give each page. |
| `preview/*.html` | The same pages as plain HTML, to look at in a browser. Not for Blogger. |
| `build_blogger_theme.py` | The generator. Re-run it after the site changes. |

Rebuild, from the root of this repo: `python3 blogger/build_blogger_theme.py --site . --out blogger`

## Install

1. Create a blog at blogger.com (or use an existing one). Settings, Language: English.
2. **Theme**, the arrow next to Customize, **Restore**, **Upload**, choose `leader-blogger-theme.xml`.
3. Theme, the gear next to Customize, **Mobile settings**: choose **No. Show desktop theme on mobile devices** (the theme is already responsive).
4. **Pages**, New page, once per row of `pages/PAGES.md`:
   - Title as listed. In the composer switch to **HTML view** (the pencil icon, then HTML view) and paste the file from `pages/`.
   - Right side, **Permalink**, Custom permalink: the value listed (for example `features.html`), so the page opens at `/p/features.html`.
   - Right side, **Search description**: as listed. Publish.
5. **Settings**, Meta tags: add the description from the site home page. Set Settings, Title to `Leader | The Political Journey`.
6. Open the blog. The home page is built into the theme, so it needs no page.

## Images and videos

A Blogger theme cannot contain files, so every picture and video is loaded from the jsDelivr copy of the GitHub repo
(`https://cdn.jsdelivr.net/gh/leader-app/leader-app.github.io@main/`). It checked out (200 OK) for images and videos. Notes:
- The look is identical because the files are the same files. jsDelivr caches `@main` for about 12 hours after a change.
- To use another host, re-run the generator with `--base https://your-host/` (it must end with `/`).
- Do not delete `img/` and `video/` from the GitHub repo while the Blogger site uses them.

## What is different from the GitHub site

- **URLs change.** `index.html` becomes `/`, and `features.html` becomes `/p/features.html` (same for download, privacy, terms, contact).
  The old links on leader-app.github.io keep working because that site stays. Anything that points at a page (the Play listing, AdMob,
  the app) needs the right address, see the next section.
- The menu highlight, scroll animations, trailer button and the "latest version" line on Download work through the theme's script.
- The Blogger "navbar" is hidden by CSS.

## Before you switch anything over

1. **app-ads.txt.** AdMob reads `app-ads.txt` from the developer website you set in Google Play. Blogger on `blogspot.com` does not serve
   it at `/app-ads.txt`. Keep `https://leader-app.github.io/app-ads.txt` as the developer website, or check **Blogger, Settings, Monetization**
   for a custom app-ads.txt field on a custom domain. Do not change the developer website in Play Console and AdMob until it is served.
2. **Privacy and Terms addresses.** The Play Console privacy policy URL and the in-app links point to the GitHub site. If you move them to
   Blogger, update Play Console, AdMob and the store listing at the same time.
3. **The site text is out of date for ads.** `privacy.html` and the home page still say "no ads", "no tracking" and no advertising ID.
   The app now uses Google AdMob. The text must change on **both** sites (the new wording is in `docs/privacy-policy.html` in the LeaderApp repo).
   This guide copied the pages as they are, as asked.

## Not tested

The XML parses and every page renders correctly from the preview files (desktop and phone widths). The theme has **not** been uploaded to
a real blog from here, so Blogger's own checks (Restore) are the first real test. If Restore reports an error, send me its message.
Pasting HTML into a Blogger page can reformat it a little; the layout is built from CSS classes, so this should not show.
