# Builds site/press/z19-aec50db2/{index,fr,de,en} from content.py. Usage (from the repo root): python tools/press-z19/build.py site/press/z19-aec50db2
import sys, os, html
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "i18n"))
import switch
from content import LANGS, DOCS, PRESAVE, YT, MP3, VIDEO_ID

OUT = sys.argv[1]
ORDER = ["fr", "de", "en"]
NAMES = {"fr": "Français", "de": "Deutsch", "en": "English"}

HEAD = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="robots" content="noindex,nofollow">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="theme-color" content="#0b0d10">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/jost-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v=8">
<style>
/* Unlisted press page: video embed, downloads, language switch, press release */
.video{{position:relative;width:100%;aspect-ratio:16/9;background:var(--surface);border:1px solid var(--line)}}
.video iframe{{position:absolute;inset:0;width:100%;height:100%;border:0}}
ul.dl{{list-style:none;margin:0;padding:0}}
ul.dl li{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:0 var(--s4);padding-block:var(--s2);font-size:14px;line-height:20px;border-bottom:1px solid var(--line)}}
ul.dl li a{{text-decoration:none;color:var(--ink)}}
ul.dl li a:hover{{color:var(--accent-hi)}}
ul.dl li .when{{color:var(--muted);font-weight:400;letter-spacing:.04em;text-transform:none}}
.lang{{display:flex;gap:var(--s3);margin:0 0 var(--s4)}}
.lang a{{text-decoration:none;color:var(--muted);border-bottom:1px solid transparent;padding-bottom:2px}}
.lang a[aria-current="page"]{{color:var(--ink);border-bottom-color:var(--accent-hi)}}
.lang a:hover{{color:var(--accent-hi)}}
.pr-head{{margin:0 0 var(--s4);font-size:17px;line-height:26px;letter-spacing:.06em}}
.pr-links{{margin:var(--s4) 0 0;padding:0;list-style:none}}
.pr-links li{{margin:0 0 var(--s1)}}
</style>
</head>
<body>
<div class="wrap">
<header>
  <a class="wordmark" href="/" aria-label="The Clive, home"><img src="/assets/logo.svg" alt="The Clive" width="175" height="15"></a>
  <nav class="label" aria-label="Main">
    <a href="/">Home</a>
    <a href="/press/">Press <span class="sl">/</span>/ EPK</a>
    <a href="/booking/">Booking</a>
  </nav>
</header>
<main>
"""

FOOT = """</main>
<footer>
  <div class="links label">
    <a href="https://open.spotify.com/artist/47yrP8BFVfdiWrKkcgoHmh" target="_blank" rel="noopener">Spotify</a>
    <a href="https://music.apple.com/us/artist/the-clive/514469053" target="_blank" rel="noopener">Apple Music</a>
    <a href="https://theclivemusic.bandcamp.com/" target="_blank" rel="noopener">Bandcamp</a>
    <a href="https://www.youtube.com/@TheCliveMusic" target="_blank" rel="noopener">YouTube</a>
    <a href="https://www.instagram.com/theclivemusic/" target="_blank" rel="noopener">Instagram</a>
  </div>
  <p class="muted" style="margin:0">© 2026 The Clive · <a href="/privacy/">Privacy</a> · Zwicky Records</p>
</footer>
</div>
</body>
</html>
"""

def esc(s):
    # Text is trusted (ours) and may contain <em>/<br>; only escape bare ampersands
    return s.replace("& ", "&amp; ")

def ext(href, text):
    return f'<a href="{href}" target="_blank" rel="noopener">{text}</a>'

def page(code):
    c = LANGS[code]
    o = [HEAD.format(lang=c["html_lang"], title=c["page_title"])]
    o.append('  <section aria-labelledby="h-single" style="padding-top:var(--s5)">\n')
    o.append(f'    <nav class="lang label" aria-label="{c["lang_aria"]}">\n')
    for l in ORDER:
        cur = ' aria-current="page"' if l == code else ''
        o.append(f'      <a href="../{l}/" hreflang="{l}" lang="{l}"{cur}>{NAMES[l]}</a>\n')
    o.append('    </nav>\n')
    o.append(f'    <p class="label muted" style="margin:0 0 var(--s2)">{c["embargo_label"]}</p>\n')
    o.append('    <h1 class="album" id="h-single" style="margin-bottom:var(--s5)">Z19 // DON\'T PANIC</h1>\n')
    o.append('    <div class="prose">\n' + ''.join(f'      <p>{esc(p)}</p>\n' for p in c["intro"]) + '    </div>\n  </section>\n\n')

    o.append(f'  <section aria-labelledby="h-listen">\n    <h2 class="label" id="h-listen">{c["h_listen"]}</h2>\n')
    o.append(f'    <div class="actions" style="margin-top:0"><a class="btn solid" href="{MP3}" target="_blank" rel="noopener">{c["btn_listen"]}</a><a class="btn" href="{PRESAVE}" target="_blank" rel="noopener">{c["btn_presave"]}</a></div>\n')
    o.append(f'    <p class="caption muted">{c["listen_caption"]}</p>\n  </section>\n\n')

    o.append(f'  <section aria-labelledby="h-video">\n    <h2 class="label" id="h-video">{c["h_video"]}</h2>\n')
    o.append(f'    <div class="video">\n      <iframe src="https://www.youtube-nocookie.com/embed/{VIDEO_ID}" title="{c["video_title"]}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>\n    </div>\n')
    o.append(f'    <p class="caption muted">{c["video_text"]}</p>\n  </section>\n\n')

    o.append(f'  <section aria-labelledby="h-release">\n    <h2 class="label" id="h-release">{c["h_release"]}</h2>\n')
    o.append(f'    <p class="caps pr-head">{esc(c["headline"])}</p>\n')
    o.append('    <div class="prose">\n')
    o.append(f'      <p><strong>{esc(c["lead"])}</strong></p>\n')
    o.extend(f'      <p>{esc(p)}</p>\n' for p in c["body"])
    o.append('    </div>\n')
    o.append(f'    <p class="label muted" style="margin:var(--s5) 0 0">{c["links_title"]}</p>\n    <ul class="pr-links">\n')
    o.extend(f'      <li>{label} : {ext(href, text)}</li>\n'.replace(' : ', ' : ' if code == "fr" else ': ') for label, href, text in c["links"])
    o.append('    </ul>\n')
    o.append(f'    <p class="caption muted">{esc(c["credits"])}</p>\n  </section>\n\n')

    o.append(f'  <section aria-labelledby="h-facts">\n    <h2 class="label" id="h-facts">{c["h_facts"]}</h2>\n    <dl class="facts">\n')
    o.extend(f'      <dt>{k}</dt><dd>{v}</dd>\n' for k, v in c["facts"])
    o.append('    </dl>\n  </section>\n\n')

    o.append(f'  <section aria-labelledby="h-kit">\n    <h2 class="label" id="h-kit">{c["h_kit"]}</h2>\n    <ul class="tracks caps dl">\n')
    for label, href, when in c["kit"]:
        if href == "DOC":
            href = DOCS[code]
            if not href:
                continue
        o.append(f'      <li>{ext(href, label)} <span class="when">{when}</span></li>\n')
    o.append(f'    </ul>\n    <p class="caption muted">{c["kit_caption"]}</p>\n  </section>\n')
    o.append(FOOT)
    return ''.join(o)

def chooser():
    o = [HEAD.format(lang="fr", title="Z19 // DON'T PANIC · Presse — The Clive")]
    o.append('  <section aria-labelledby="h-single" style="padding-top:var(--s5)">\n')
    o.append('    <p class="label muted" style="margin:0 0 var(--s2)">Presse · Press · embargo 18.12.2026</p>\n')
    o.append('    <h1 class="album" id="h-single" style="margin-bottom:var(--s5)">Z19 // DON\'T PANIC</h1>\n    <div class="actions">\n')
    o.extend(f'      <a class="btn solid" href="{l}/" hreflang="{l}" lang="{l}">{NAMES[l]}</a>\n' for l in ORDER)
    o.append('    </div>\n  </section>\n')
    o.append(FOOT)
    return ''.join(o)

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8", newline="\n").write(switch.apply(chooser(), [(c, f"{c}/") for c in ("en", "fr", "de")], None))
for l in ORDER:
    os.makedirs(os.path.join(OUT, l), exist_ok=True)
    out = page(l)
    if l == "fr":  # French typography: no line break inside « » or before : ;
        for a, b in (("« ", "«\u00a0"), (" »", "\u00a0»"), (" :", "\u00a0:"), (" ;", "\u00a0;")):
            out = out.replace(a, b)
    open(os.path.join(OUT, l, "index.html"), "w", encoding="utf-8", newline="\n").write(switch.apply(out, [(c, f"../{c}/") for c in ("en", "fr", "de")], l))
print("ok", OUT)
