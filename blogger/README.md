# LEADER website on Blogger

A Blogger copy of https://leader-app.github.io, built from the site files in this repo. The GitHub Pages site itself is not touched: this folder is separate and nothing links to it.

| File | What it is |
|---|---|
| `leader-blogger-theme.xml` | The theme. Blogger, Theme, Restore. Holds the CSS, menu, footer, scripts and the content of the **Home** page and all five pages. |
| `pages/*.html` | The same five page bodies as separate files, for reference. Not needed to install: the theme already contains them. |
| `pages/PAGES.md` | The title, permalink and search description to give each page. |
| `preview/*.html` | The same pages as plain HTML, to look at in a browser. Not for Blogger. |
| `build_blogger_theme.py` | The generator. Re-run it after the site changes. |

Rebuild, from the root of this repo: `python3 blogger/build_blogger_theme.py --site . --out blogger`

## Install

1. Create a blog at blogger.com (or use an existing one). Settings, Language: English.
2. **Theme**, the arrow next to Customize, **Restore**, **Upload**, choose `leader-blogger-theme.xml`.
3. Theme, the gear next to Customize, **Mobile settings**: choose **No. Show desktop theme on mobile devices** (the theme is already responsive).
4. **Pages**, New page, once per row of `pages/PAGES.md`. Each page's content is built into the theme and chosen by its address, so the body can be any short
   text (for example "Features"). What matters is the **permalink**:
   - Title as listed.
   - Right side, **Permalink**, Custom permalink: the value listed (for example `features.html`), so the page opens at `/p/features.html`.
   - Right side, **Search description**: as listed. Publish.
5. **Settings**, Meta tags: add the description from the site home page. Set Settings, Title to `Leader | The Political Journey`.
6. Open the blog. The home page and the five pages come from the theme.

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
3. **Ads wording.** On 11 December 2026 the site text (privacy, terms, download, features, home badges) was changed from "no ads" to optional AdMob ads, to match the app. Keep it that way in both places.

## Updating the content later

The pages are built into the theme, so a change on the site reaches Blogger only when you rebuild the theme and upload it again. The GitHub files are the single source of truth.

1. **Change the site files** in this repo: `index.html`, `features.html`, `download.html`, `privacy.html`, `terms.html`, `contact.html`, `style.css`. Keep the existing structure (the generator looks for the menu bar at the top and the `<footer>` at the bottom of each page).
2. **New or changed pictures and videos:** put them in `img/` or `video/`, refer to them as `img/name.webp` in the HTML, then **commit and push to GitHub `main` first**. Blogger loads them from there. jsDelivr keeps a copy for about 12 hours; to see a change sooner, open `https://purge.jsdelivr.net/gh/leader-app/leader-app.github.io@main/img/name.webp` once.
3. **Rebuild the theme**, from the root of this repo:
   ```
   python3 blogger/build_blogger_theme.py --site . --out blogger
   ```
   It prints `theme: NN KB` and writes `blogger/leader-blogger-theme.xml`. Open `blogger/preview/home.html` (and the other files there) in a browser to check the result before uploading.
4. **Upload to Blogger:** blogger.com, your blog, **Theme**, the arrow next to Customize, **Backup** (download the current theme first), then **Edit HTML**. Click in the editor, select all (Ctrl+A or Cmd+A), paste the whole of `leader-blogger-theme.xml`, and click **Save**. (**Restore** also works, but Edit HTML is what worked here.)
5. **Check:** open the blog and each page address in a private window. A page that shows only the menu and footer means the theme was not saved, or the permalink of its Blogger Page differs from the list in `pages/PAGES.md`.
6. Commit the changed files, including `blogger/`, to git.

**Add a page:** create the HTML file in the repo, add it to `PAGES` and the menu `LINKS` list at the top of `build_blogger_theme.py`, rebuild and upload, and create a Blogger Page with the same permalink (its body can be any text). **Quick fix straight in Blogger** (Theme, Edit HTML, then Ctrl+F) works for a typo, but it is lost the next time you upload a rebuilt theme, so make the same change in the repo.

**ads.txt and app-ads.txt** live in Blogger, Settings, Monetization (custom ads.txt) and Settings, Custom redirects (`/app-ads.txt` to `/ads.txt`, permanent). They are not part of the theme.

## Not tested

The XML parses and every page renders correctly from the preview files (desktop and phone widths). The theme has **not** been uploaded to
a real blog from here, so Blogger's own checks (Restore) are the first real test. If Restore reports an error, send me its message.
Pasting HTML into a Blogger page can reformat it a little; the layout is built from CSS classes, so this should not show.
