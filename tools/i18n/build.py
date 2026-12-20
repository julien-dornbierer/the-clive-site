# Builds the French and German versions of the public site from the English pages.
# Usage (from the repo root): python tools/i18n/build.py
#
# The English pages stay the hand-edited source: site/index.html, site/press/index.html,
# site/privacy/index.html, site/unsubscribe/index.html. This script
#   1. adds (or refreshes) in each English page the hreflang links, the automatic language
#      redirect (English pages only) and the language switch in the footer, between <!--i18n:...--> markers;
#   2. writes site/fr/<page> and site/de/<page> with every string translated from strings.py,
#      internal links rewritten to the same language, and lang/canonical/og:url adjusted.
# It stops and lists every English string that has no translation in strings.py yet.
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from i18n import pieces, translatable, ATTR, META, TITLE
from strings import KEEP, T, JS

SITE = "site"
BASE = "https://www.the-clive.com"
PAGES = ["", "press/", "privacy/", "unsubscribe/"]
LANGS = ["en", "fr", "de"]
NAMES = {"en": "English", "fr": "Français", "de": "Deutsch"}
IDX = {"fr": 0, "de": 1}

REDIRECT = ("<script>/* Language: a saved choice wins, otherwise the browser's first language (fr, de) */"
            "(function(){try{var s=localStorage.getItem('tc-lang'),l=s||((navigator.languages&&navigator.languages[0])||navigator.language||'').slice(0,2).toLowerCase();"
            "if(l==='fr'||l==='de')location.replace('/'+l+location.pathname+location.search+location.hash)}catch(e){}})();</script>")
REMEMBER = ("<script>document.querySelectorAll('[data-lang]').forEach(function(a){a.addEventListener('click',function(){"
            "try{localStorage.setItem('tc-lang',a.getAttribute('data-lang'))}catch(e){}})});</script>")


def url(lang, page):
    return "/" + page if lang == "en" else f"/{lang}/{page}"


def head_block(lang, page):
    o = ["<!--i18n:head-->"]
    o += [f'<link rel="alternate" hreflang="{l}" href="{BASE}{url(l, page)}">' for l in LANGS]
    o.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}{url("en", page)}">')
    if lang == "en":
        o.append(REDIRECT)
    o.append("<!--/i18n:head-->")
    return "\n".join(o) + "\n"


def switch_block(lang, page):
    links = []
    for l in LANGS:
        cur = ' aria-current="true" style="color:var(--ink)"' if l == lang else ''
        links.append(f'<a href="{url(l, page)}" hreflang="{l}" lang="{l}" data-lang="{l}"{cur}>{NAMES[l]}</a>')
    label = {"en": "Language", "fr": "Langue", "de": "Sprache"}[lang]
    return (f'<!--i18n:switch-->\n  <nav class="links label" aria-label="{label}">\n    ' + "\n    ".join(links)
            + "\n  </nav>\n  " + REMEMBER + "\n  <!--/i18n:switch-->\n  ")


def strip_blocks(html):
    html = re.sub(r'<!--i18n:head-->.*?<!--/i18n:head-->\n', '', html, flags=re.S)
    return re.sub(r'<!--i18n:switch-->.*?<!--/i18n:switch-->\n  ', '', html, flags=re.S)


def add_blocks(html, lang, page):
    assert html.count("</head>") == 1
    html = html.replace("</head>", head_block(lang, page) + "</head>")
    anchor = '<p class="muted" style="margin:0">© '
    assert html.count(anchor) == 1, page
    return html.replace(anchor, switch_block(lang, page) + anchor)


def tr(s, lang):
    key = ' '.join(s.split())
    if key in KEEP or not translatable(key):
        return s
    lead, trail = s[:len(s) - len(s.lstrip())], s[len(s.rstrip()):]
    return lead + T[key][IDX[lang]] + trail


PROTECT = re.compile(r'(<head>.*?</head>|<script\b.*?</script>|<style\b.*?</style>|<code\b.*?</code>|<!--.*?-->)', re.S | re.I)


def translate(html, lang, page):
    # head: title, meta, lang, canonical, og:url
    html = html.replace('<html lang="en">', f'<html lang="{lang}">')
    html = TITLE.sub(lambda m: m.group(1) + tr(m.group(2), lang) + m.group(3), html)
    html = META.sub(lambda m: m.group(1) + tr(m.group(2), lang) + m.group(3), html)
    for a in ('<link rel="canonical" href="', '<meta property="og:url" content="'):
        html = html.replace(a + BASE + "/" + page + '"', a + BASE + url(lang, page) + '"')
    # inline scripts: a few quoted UI strings
    def js(m):
        s = m.group(0)
        for k, v in JS.items():
            s = s.replace(k, v[IDX[lang]])
        return s
    html = re.sub(r'<script>.*?</script>', js, html, flags=re.S)
    # body text, attributes and internal links, outside protected blocks
    parts = PROTECT.split(html)
    for i in range(0, len(parts), 2):
        p = parts[i]
        p = re.sub(r'>([^<]+)<', lambda m: '>' + tr(m.group(1), lang) + '<', p)
        p = ATTR.sub(lambda m: f'{m.group(1)}="{tr(m.group(2), lang)}"', p)
        p = re.sub(r'href="/((?:press/|privacy/|unsubscribe/)?)(#[^"]*)?"',
                   lambda m: f'href="/{lang}/{m.group(1)}{m.group(2) or ""}"', p)
        p = re.sub(r'href="/booking/(#[^"]*)?"', lambda m: f'href="/booking/{lang}/{m.group(1) or ""}"', p)
        parts[i] = p
    return ''.join(parts)


def main():
    sources = {}
    missing = []
    for page in PAGES:
        path = os.path.join(SITE, page, "index.html")
        en = strip_blocks(open(path, encoding="utf-8").read())
        en = add_blocks(en, "en", page)
        sources[page] = en
        for p in pieces(en):
            if p not in KEEP and p not in T and p not in missing:
                missing.append(p)
    if missing:
        print("Missing translations in tools/i18n/strings.py:")
        for m in missing:
            print("  " + repr(m))
        sys.exit(1)
    for page, en in sources.items():
        open(os.path.join(SITE, page, "index.html"), "w", encoding="utf-8", newline="\n").write(en)
        base = strip_blocks(en)
        for lang in ("fr", "de"):
            out = add_blocks(translate(base, lang, page), lang, page)
            d = os.path.join(SITE, lang, page)
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n").write(out)
    print("ok", ", ".join(f"{l}/{p}" for p in PAGES for l in ("fr", "de")))


main()
