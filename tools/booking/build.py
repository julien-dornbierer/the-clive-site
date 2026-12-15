# Builds the unlisted booking page site/booking/<SLUG>/{index,fr,de,en} from content.py.
# Usage (from the repo root): python tools/booking/build.py
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import (LANGS, SLUG, Z19_VIDEO, A02_VIDEO, A10_CLIP, ALBUM, EPK, SPOTIFY,
                     INSTAGRAM, YOUTUBE, MAIL, PLOT, PLOT_PRINT)

OUT = os.path.join("site", "booking", SLUG)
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
<link rel="stylesheet" href="/assets/style.css?v=7">
<style>
/* Unlisted booking page: video embeds, language switch, live facts, stage plot */
.video{{position:relative;width:100%;aspect-ratio:16/9;background:var(--surface);border:1px solid var(--line)}}
.video iframe{{position:absolute;inset:0;width:100%;height:100%;border:0}}
.lang{{display:flex;gap:var(--s3);margin:0 0 var(--s4)}}
.lang a{{text-decoration:none;color:var(--muted);border-bottom:1px solid transparent;padding-bottom:2px}}
.lang a[aria-current="page"]{{color:var(--ink);border-bottom-color:var(--accent-hi)}}
.lang a:hover{{color:var(--accent-hi)}}
.clip+.clip{{margin-top:var(--s6)}}
.clip .caps{{margin:var(--s4) 0 0;font-size:15px}}
.clip .caps:first-child{{margin-top:0}}
.plot{{display:block;width:100%;height:auto;margin-top:var(--s5);border:1px solid var(--line)}}
.facts+.actions,.prose+.actions{{margin-top:var(--s4)}}
.keyfacts{{margin-top:var(--s5)}}
</style>
</head>
<body>
<div class="wrap">
<header>
  <a class="wordmark" href="/" aria-label="The Clive, home"><img src="/assets/logo.svg" alt="The Clive" width="175" height="15"></a>
  <nav class="label" aria-label="Main">
    <a href="/">Home</a>
    <a href="/press/">Press <span class="sl">/</span>/ EPK</a>
    <a href="/#booking">Booking</a>
  </nav>
</header>
<main>
"""

FOOT = """</main>
<footer>
  <div class="links label">
    <a href="{spotify}" target="_blank" rel="noopener">Spotify</a>
    <a href="https://music.apple.com/us/artist/the-clive/514469053" target="_blank" rel="noopener">Apple Music</a>
    <a href="https://theclivemusic.bandcamp.com/" target="_blank" rel="noopener">Bandcamp</a>
    <a href="{youtube}" target="_blank" rel="noopener">YouTube</a>
    <a href="{instagram}" target="_blank" rel="noopener">Instagram</a>
  </div>
  <p class="muted" style="margin:0">© 2026 The Clive · <a href="/privacy/">Privacy</a> · Zwicky Records</p>
</footer>
</div>
<script>
document.querySelectorAll('.copy').forEach(function(b){{var lab=b.textContent;b.addEventListener('click',function(){{var t=b.getAttribute('data-copy');function sel(){{var c=b.previousElementSibling,r=document.createRange();r.selectNodeContents(c);var g=getSelection();g.removeAllRanges();g.addRange(r)}}function done(){{b.textContent=b.getAttribute('data-done');setTimeout(function(){{b.textContent=lab}},1600)}}try{{navigator.clipboard.writeText(t).then(done,sel)}}catch(e){{sel()}}}})}});
</script>
</body>
</html>
""".format(spotify=SPOTIFY, youtube=YOUTUBE, instagram=INSTAGRAM)


def ext(href, text, cls="btn"):
    return f'<a class="{cls}" href="{href}" target="_blank" rel="noopener">{text}</a>'


def yt(vid, title):
    return ('    <div class="video">\n'
            f'      <iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{title}" loading="lazy" '
            'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
            'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>\n    </div>\n')


def facts(rows):
    return '    <dl class="facts">\n' + ''.join(f'      <dt>{k}</dt><dd>{v}</dd>\n' for k, v in rows) + '    </dl>\n'


def page(code):
    c = LANGS[code]
    o = [HEAD.format(lang=c["html_lang"], title=c["page_title"])]

    o.append('  <section aria-labelledby="h-top" style="padding-top:var(--s5)">\n')
    o.append(f'    <nav class="lang label" aria-label="{c["lang_aria"]}">\n')
    for l in ORDER:
        cur = ' aria-current="page"' if l == code else ''
        o.append(f'      <a href="../{l}/" hreflang="{l}" lang="{l}"{cur}>{NAMES[l]}</a>\n')
    o.append('    </nav>\n')
    o.append(f'    <p class="label muted" style="margin:0 0 var(--s2)">{c["top_label"]}</p>\n')
    o.append('    <h1 class="album" id="h-top" style="margin-bottom:var(--s5)">The Clive</h1>\n')
    o.append('    <div class="prose">\n' + ''.join(f'      <p>{p}</p>\n' for p in c["intro"]) + '    </div>\n')
    o.append('    <div class="keyfacts">\n' + facts(c["keyfacts"]) + '    </div>\n  </section>\n\n')

    o.append(f'  <section aria-labelledby="h-videos">\n    <h2 class="label" id="h-videos">{c["h_videos"]}</h2>\n')
    o.append('    <div class="clip">\n')
    o.append(yt(Z19_VIDEO, f'The Clive, {c["z19_title"]}, {c["video_word"]}'))
    o.append(f'    <p class="caps">{c["z19_title"]}</p>\n    <p class="caption muted">{c["z19_caption"]}</p>\n    </div>\n')
    o.append('    <div class="clip">\n')
    o.append(f'    <p class="caps">{c["a10_title"]}</p>\n    <p class="caption muted">{c["a10_caption"]}</p>\n')
    o.append(f'    <div class="actions">{ext(A10_CLIP, c["a10_btn"], "btn solid")}</div>\n    </div>\n')
    o.append('    <div class="clip">\n')
    o.append(yt(A02_VIDEO, f'The Clive, {c["a02_title"]}, {c["video_word"]}'))
    o.append(f'    <p class="caps">{c["a02_title"]}</p>\n    <p class="caption muted">{c["a02_caption"]}</p>\n    </div>\n  </section>\n\n')

    o.append(f'  <section aria-labelledby="h-album">\n    <h2 class="label" id="h-album">{c["h_album"]}</h2>\n')
    o.append(f'    <div class="prose"><p>{c["album_text"]}</p></div>\n')
    o.append(f'    <div class="actions">{ext(ALBUM, c["album_btn"], "btn solid")}{ext(SPOTIFY, c["spotify_btn"])}</div>\n  </section>\n\n')

    o.append(f'  <section aria-labelledby="h-live">\n    <h2 class="label" id="h-live">{c["h_live"]}</h2>\n')
    o.append(facts(c["live"]))
    o.append(f'    <img class="plot" src="{PLOT}" alt="{c["plot_alt"]}" width="1800" height="1200" loading="lazy">\n')
    o.append(f'    <p class="caption muted">{c["plot_caption"]}</p>\n')
    o.append(f'    <div class="actions">{ext(PLOT_PRINT, c["plot_btn"])}</div>\n  </section>\n\n')

    o.append(f'  <section aria-labelledby="h-refs">\n    <h2 class="label" id="h-refs">{c["h_refs"]}</h2>\n')
    o.append(facts(c["refs"]) + '  </section>\n\n')

    o.append(f'  <section aria-labelledby="h-press">\n    <h2 class="label" id="h-press">{c["h_press"]}</h2>\n')
    o.append(f'    <div class="actions" style="margin-top:0">{ext(EPK, c["press_btn"])}</div>\n  </section>\n\n')

    o.append(f'  <section aria-labelledby="h-contact">\n    <h2 class="label" id="h-contact">{c["h_contact"]}</h2>\n')
    o.append(f'    <p class="label muted" style="margin:0 0 var(--s3)">{c["contact_label"]}</p>\n')
    o.append(f'    <div class="mail"><code>{MAIL}</code><button class="copy" type="button" data-copy="{MAIL}" data-done="{c["copied"]}">{c["copy"]}</button></div>\n')
    o.append(f'    <div class="actions"><a class="btn solid" href="mailto:{MAIL}">{MAIL}</a></div>\n  </section>\n')
    o.append(FOOT)
    return ''.join(o)


def chooser():
    o = [HEAD.format(lang="fr", title="Booking — The Clive")]
    o.append('  <section aria-labelledby="h-top" style="padding-top:var(--s5)">\n')
    o.append('    <p class="label muted" style="margin:0 0 var(--s2)">Booking</p>\n')
    o.append('    <h1 class="album" id="h-top" style="margin-bottom:var(--s5)">The Clive</h1>\n    <div class="actions">\n')
    o.extend(f'      <a class="btn solid" href="{l}/" hreflang="{l}" lang="{l}">{NAMES[l]}</a>\n' for l in ORDER)
    o.append('    </div>\n  </section>\n')
    o.append(FOOT)
    return ''.join(o)


os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8", newline="\n").write(chooser())
for l in ORDER:
    os.makedirs(os.path.join(OUT, l), exist_ok=True)
    out = page(l)
    if l == "fr":  # French typography: no line break inside « » or before : ;
        for a, b in (("« ", "« "), (" »", " »"), (" :", " :"), (" ;", " ;")):
            out = out.replace(a, b)
    open(os.path.join(OUT, l, "index.html"), "w", encoding="utf-8", newline="\n").write(out)
print("ok", OUT)
