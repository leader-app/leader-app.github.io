#!/usr/bin/env python3
"""
Builds a Blogger version of the LEADER website (https://leader-app.github.io) from a checkout of that repository.

    python3 blogger/build_blogger_theme.py --site . --out blogger

Writes into --out:
  leader-blogger-theme.xml   the theme (Blogger, Theme, Restore): CSS, menu, footer, scripts and the home page
  pages/*.html               the body of the five Blogger Pages (features, download, privacy, terms, contact)
  preview/*.html             the same pages assembled as plain HTML, for a quick look in a browser (not for Blogger)

Images and videos are not part of a Blogger theme, so every asset URL points at --base (default: the jsDelivr copy of the GitHub repo).
Nothing is changed in the GitHub repo; the original site stays as it is.
"""
import argparse
import html
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

PAGES = {  # file -> (Blogger page title, Blogger permalink, search description)
    "features.html": ("Features | Leader", "features.html", "Everything in Leader: The Political Journey, from the campaign trail to the coalition talks."),
    "download.html": ("Download | Leader", "download.html", "Get Leader: The Political Journey on Google Play."),
    "privacy.html": ("Privacy | Leader", "privacy.html", "The privacy policy of Leader: The Political Journey."),
    "terms.html": ("Terms | Leader", "terms.html", "The terms of service of Leader: The Political Journey."),
    "contact.html": ("Contact | Leader", "contact.html", "Contact Blacktree Soft, the makers of Leader: The Political Journey."),
}
LINKS = [("/", "Home"), ("/p/features.html", "Features"), ("/p/download.html", "Download"), ("/p/privacy.html", "Privacy"), ("/p/terms.html", "Terms"), ("/p/contact.html", "Contact")]
VOID = {"img", "br", "hr", "input", "meta", "link", "source", "area", "base", "col", "embed", "param", "track", "wbr"}
DEFAULT_BASE = "https://cdn.jsdelivr.net/gh/leader-app/leader-app.github.io@main/"


def rewrite_urls(text: str, base: str) -> str:
    """Site-relative links become Blogger URLs; img/ and video/ become absolute asset URLs."""
    for f in ["index", "features", "download", "privacy", "terms", "contact"]:
        target = "/" if f == "index" else f"/p/{f}.html"
        text = text.replace(f'href="{f}.html"', f'href="{target}"').replace(f"href={f}.html", f'href="{target}"')
    text = re.sub(r'''(src|poster)=(["'])((?:img|video)/)''', lambda m: f"{m.group(1)}={m.group(2)}{base}{m.group(3)}", text)
    text = re.sub(r"url\(((?:img|video)/)", lambda m: f"url({base}{m.group(1)}", text)
    return text


class Xhtml(HTMLParser):
    """Turns HTML into well-formed XML (Blogger themes must be XML): quoted attributes, closed void tags, escaped text."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []

    def handle_starttag(self, tag, attrs):
        parts = []
        for k, v in attrs:
            v = k if v is None else v
            parts.append(f" {k}='{html.escape(v, quote=True).replace(chr(39), '&#39;')}'")
        self.out.append(f"<{tag}{''.join(parts)}{'/' if tag in VOID else ''}>")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.out.append(f"</{tag}>")

    def handle_endtag(self, tag):
        if tag not in VOID:
            self.out.append(f"</{tag}>")

    def handle_data(self, data):
        self.out.append(html.escape(data, quote=False))

    def handle_comment(self, data):
        pass


def to_xml(fragment: str) -> str:
    p = Xhtml()
    p.feed(fragment)
    p.close()
    return "".join(p.out)


def body_of(page: str) -> str:
    """The page content between the menu bar and the footer (the original menu, footer and scripts are rebuilt by the theme)."""
    m = re.search(r'</nav></div></div>\s*(.*?)\s*<footer>', page, re.S)
    if not m:
        sys.exit("Could not find the content between the menu bar and the footer; has the site layout changed?")
    out = m.group(1)
    out = re.sub(r"<script>.*?</script>", "", out, flags=re.S)
    out = re.sub(r"<!--.*?-->", "", out, flags=re.S)
    return out.strip()


def nav_html() -> str:
    links = "".join(f'<a href="{u}">{t}</a>' for u, t in LINKS)
    return f'<div class="bar"><div class="wrap"><a class="logo" href="/"><img src="{{BASE}}img/favicon.png" alt=""/><span class="navtitle">Leader</span></a><nav>{links}</nav></div></div>'


def footer_html() -> str:
    links = "".join(f'<a href="{u}">{t}</a>' for u, t in LINKS)
    return ('<footer><div class="made"><video src="{BASE}video/blacktree.mp4" muted loop controls preload="none" playsinline></video></div>'
            f'<div class="links">{links}</div>'
            'Leader &middot; The Political Journey &middot; A work of fiction by Blacktree Soft. All parties, people and symbols are invented.<br>For players aged 18 and over.</footer>')


COMMON_JS = r"""(function(){
var path=location.pathname.replace(/\/index\.html$/,'/');
document.querySelectorAll('.lp').forEach(function(b){if(b.getAttribute('data-path')===path){b.style.display='block'}});
document.querySelectorAll('.bar nav a').forEach(function(a){if(a.pathname===path){a.classList.add('on')}});
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:.15});
document.querySelectorAll('.rv,.stats').forEach(function(n){io.observe(n)});
setTimeout(function(){document.querySelectorAll('.rv,.stats').forEach(function(n){var r=n.getBoundingClientRect();if(r.top<innerHeight*1.2)n.classList.add('on')})},1200);
var f=document.querySelector('.made video');if(f){f.muted=true;new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){f.play().catch(function(){})}else{f.pause()}})},{threshold:.3}).observe(f)}
var yb=document.getElementById('ytplay');if(yb){yb.addEventListener('click',function(){var d=document.getElementById('ytbox');d.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/sNRQczjSm8g?autoplay=1&rel=0&modestbranding=1" title="Leader gameplay trailer" allow="accelerometer; autoplay; encrypted-media; picture-in-picture" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>'})}
var v=document.querySelector('.phone video');if(v){v.play&&v.play().catch(function(){})}
var meta=document.getElementById('meta');
if(meta){fetch('https://api.github.com/repos/leader-app/leader-app.github.io/releases/latest').then(function(r){return r.ok?r.json():null}).then(function(j){
  if(!j)return;var a=(j.assets||[]).filter(function(x){return x.name==='LEADER.apk'})[0];
  var d=new Date(j.published_at).toLocaleDateString();
  meta.innerHTML='<b>Latest version: '+j.tag_name+'</b> ('+d+')'+(a?', '+(a.size/1048576).toFixed(0)+' MB':'');
  var dl=document.getElementById('dl');if(a&&dl)dl.href=a.browser_download_url;
}).catch(function(){})}
})();"""

EXTRA_CSS = """
/* Blogger wrappers: keep Blogger's own spacing and bars out of the design */
#navbar-iframe-container,#navbar{display:none!important}
.section,.widget{margin:0;padding:0}
body{margin:0}
"""


def build(site: Path, out: Path, base: str):
    css = rewrite_urls((site / "style.css").read_text(), base).strip() + "\n" + EXTRA_CSS
    index = (site / "index.html").read_text()
    home = to_xml(rewrite_urls(body_of(index), base))
    nav = to_xml(nav_html().replace("{BASE}", base))
    foot = to_xml(footer_html().replace("{BASE}", base))
    # every page is emitted once, hidden; a small script shows the one whose address matches (Blogger's address tests are unreliable here)
    branches = ""
    for name in PAGES:
        slug = PAGES[name][1]
        branches += f"<div class='lp' data-path='/p/{slug}' style='display:none'>" + to_xml(rewrite_urls(body_of((site / name).read_text()), base)) + "</div>\n"
    plain_pages = {}
    for name in PAGES:
        plain_pages[name] = rewrite_urls(body_of((site / name).read_text()), base)

    theme = f"""<?xml version="1.0" encoding="UTF-8" ?>
<!DOCTYPE html>
<html b:version='2' class='v2' expr:dir='data:blog.languageDirection' lang='en' xmlns='http://www.w3.org/1999/xhtml' xmlns:b='http://www.google.com/2005/gml/b' xmlns:data='http://www.google.com/2005/gml/data' xmlns:expr='http://www.google.com/2005/gml/expr'>
<head>
<meta content='width=device-width, initial-scale=1' name='viewport'/>
<meta content='#140f2e' name='theme-color'/>
<link href='{base}img/favicon.png' rel='icon' type='image/png'/>
<b:include data='blog' name='all-head-content'/>
<b:if cond='data:blog.url == data:blog.homepageUrl'>
<meta content='{base}img/og.jpg' property='og:image'/>
<meta content='summary_large_image' name='twitter:card'/>
</b:if>
<title><data:blog.pageTitle/></title>
<b:skin><![CDATA[
/* LEADER: The Political Journey. Blogger version of leader-app.github.io. Generated by tools/build_blogger_theme.py; edit the generator or the site, not this file. */
{css}
]]></b:skin>
</head>
<body>
{nav}
<!-- The site pages are built into the theme and chosen by address, so they do not depend on a Blogger widget being created. -->
<b:if cond='data:blog.url == data:blog.homepageUrl'>
{home}
<b:else/>
{branches}
</b:if>
<b:section class='main' id='main' maxwidgets='1' showaddelement='yes'>
<b:widget id='Blog1' locked='true' title='Blog Posts' type='Blog' version='2'>
<b:widget-settings>
<b:widget-setting name='showDateHeader'>false</b:widget-setting>
<b:widget-setting name='style.textcolor'>#ffffff</b:widget-setting>
<b:widget-setting name='showShareButtons'>false</b:widget-setting>
<b:widget-setting name='showCommentLink'>false</b:widget-setting>
<b:widget-setting name='style.urlcolor'>#ffffff</b:widget-setting>
<b:widget-setting name='showAuthor'>false</b:widget-setting>
<b:widget-setting name='style.linkcolor'>#ffcb2e</b:widget-setting>
<b:widget-setting name='style.unittype'>TextAndImage</b:widget-setting>
<b:widget-setting name='style.bgcolor'>#140f2e</b:widget-setting>
<b:widget-setting name='showAuthorProfile'>false</b:widget-setting>
<b:widget-setting name='style.layout'>1x1</b:widget-setting>
<b:widget-setting name='showLabels'>false</b:widget-setting>
<b:widget-setting name='showLocation'>false</b:widget-setting>
<b:widget-setting name='showTimestamp'>false</b:widget-setting>
<b:widget-setting name='postsPerAd'>1</b:widget-setting>
<b:widget-setting name='showBacklinks'>false</b:widget-setting>
<b:widget-setting name='style.bordercolor'>#140f2e</b:widget-setting>
<b:widget-setting name='showInlineAds'>false</b:widget-setting>
<b:widget-setting name='showReactions'>false</b:widget-setting>
</b:widget-settings>
<b:includable id='main' var='top'>
<b:if cond='data:blog.url != data:blog.homepageUrl and data:blog.pageType != &quot;static_page&quot;'>
<div class='wrap'><div class='paper'>
<b:loop values='data:posts' var='post'>
<h2><a expr:href='data:post.url'><data:post.title/></a></h2>
<data:post.body/>
</b:loop>
</div></div>
</b:if>
</b:includable>
</b:widget>
</b:section>
{foot}
<script type='text/javascript'>
//<![CDATA[
{COMMON_JS}
//]]>
</script>
</body>
</html>
"""
    out.mkdir(parents=True, exist_ok=True)
    (out / "pages").mkdir(exist_ok=True)
    (out / "preview").mkdir(exist_ok=True)
    (out / "leader-blogger-theme.xml").write_text(theme)
    for name, text in plain_pages.items():
        (out / "pages" / name).write_text(text + "\n")

    # a plain-HTML preview of every page, assembled the same way, to look at in a browser
    def local(text):
        for _, slug, *_ in [(0, "features.html"), (0, "download.html"), (0, "privacy.html"), (0, "terms.html"), (0, "contact.html")]:
            text = text.replace(f"/p/{slug}", slug)
        return text.replace('href="/"', 'href="home.html"')
    def shell(title, body):
        return ("<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
                f"<title>{html.escape(title)}</title><style>{css}</style></head><body>{local(nav_html().replace('{BASE}', base))}{local(body)}"
                f"{local(footer_html().replace('{BASE}', base))}<script>{COMMON_JS}</script></body></html>")
    (out / "preview" / "home.html").write_text(shell("Leader | The Political Journey", rewrite_urls(body_of(index), base)))
    for name, text in plain_pages.items():
        (out / "preview" / name).write_text(shell(PAGES[name][0], text))

    # the page list for Blogger (title, permalink, description)
    rows = "\n".join(f"| {t} | `{slug}` | {d} |" for _, (t, slug, d) in PAGES.items())
    (out / "pages" / "PAGES.md").write_text("| Page title | Permalink (custom) | Search description |\n|---|---|---|\n" + rows + "\n")
    return theme


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--base", default=DEFAULT_BASE, help="where img/ and video/ are served from, ending with /")
    a = ap.parse_args()
    if not a.base.endswith("/"):
        sys.exit("--base must end with /")
    t = build(a.site, a.out, a.base)
    print(f"theme: {len(t) / 1024:.0f} KB -> {a.out / 'leader-blogger-theme.xml'}")
