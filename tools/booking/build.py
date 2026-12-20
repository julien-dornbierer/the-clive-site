# Builds the booking pages from content.py.
# Usage (from the repo root):
#   python tools/booking/build.py          -> unlisted page site/booking/<SLUG>/{index,fr,de,en}
#   python tools/booking/build.py public   -> public page site/booking/{index,fr,de,en}
#     (same validated texts, without the A10 video, the album section and the album artwork)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "i18n"))
import switch
from tech import section as tech_section
from content import (LANGS, SLUG, Z19_VIDEO, A02_VIDEO, A10_VIDEO, TRACKS, SPOTIFY,
                     INSTAGRAM, YOUTUBE, MAIL, MEDIA, MEDIA_PRIVATE, PRESS_PHOTOS, BIOS, LINEUP,
                     PUBLIC, BIOS_PUBLIC)

IS_PUBLIC = len(sys.argv) > 1 and sys.argv[1] == "public"
OUT = os.path.join("site", "booking") if IS_PUBLIC else os.path.join("site", "booking", SLUG)
ORDER = ["fr", "de", "en"]
NAMES = {"fr": "Français", "de": "Deutsch", "en": "English"}

HEAD = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
{robots}
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="theme-color" content="#0b0d10">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/jost-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v=8">
{canonical}<style>
/* Booking pages: video embeds, language switch, live facts, stage plot */
.video{{position:relative;width:100%;aspect-ratio:16/9;background:var(--surface);border:1px solid var(--line)}}
.video iframe{{position:absolute;inset:0;width:100%;height:100%;border:0}}
.lang{{display:flex;gap:var(--s3);margin:0 0 var(--s4)}}
.lang a{{text-decoration:none;color:var(--muted);border-bottom:1px solid transparent;padding-bottom:2px}}
.lang a[aria-current="page"]{{color:var(--ink);border-bottom-color:var(--accent-hi)}}
.lang a:hover{{color:var(--accent-hi)}}
.clip+.clip{{margin-top:var(--s6)}}
.clip .caps{{margin:var(--s4) 0 0;font-size:15px}}
.clip .caps:first-child{{margin-top:0}}
.thumbs{{display:grid;grid-template-columns:1fr 1fr;gap:var(--s4);margin-top:var(--s4)}}
.thumbs.three{{grid-template-columns:repeat(3,1fr)}}
@media (max-width:560px){{.thumbs,.thumbs.three{{grid-template-columns:1fr}}}}
.thumbs figure{{margin:0}}
.thumbs img{{display:block;width:100%;height:auto;border:1px solid var(--line)}}
.thumbs figcaption{{margin-top:var(--s2);font-size:14px;line-height:20px;display:flex;flex-wrap:wrap;justify-content:space-between;gap:0 var(--s3)}}
.thumbs figcaption a{{color:var(--ink)}}
.thumbs figcaption a:hover{{color:var(--accent-hi)}}
ul.dl{{list-style:none;margin:var(--s4) 0 0;padding:0}}
ul.dl li{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:0 var(--s4);padding-block:var(--s2);font-size:14px;line-height:20px;border-bottom:1px solid var(--line)}}
ul.dl li a{{text-decoration:none;color:var(--ink)}}
ul.dl li a:hover{{color:var(--accent-hi)}}
ul.dl li .when{{color:var(--muted)}}
.bio{{margin-top:var(--s4);padding:var(--s4);background:var(--surface);border:1px solid var(--line)}}
.bio p{{margin:0}}
.bio .head{{display:flex;justify-content:space-between;align-items:center;margin-bottom:var(--s2)}}
.bio-text{{font-size:15px;line-height:24px}}
.sub{{margin:var(--s5) 0 0}}
.facts+.actions,.prose+.actions{{margin-top:var(--s4)}}
.keyfacts{{margin-top:var(--s5)}}
h3.sub{{margin:var(--s5) 0 var(--s3)}}
.needs{{margin:0;padding-left:1.1em;font-size:15px;line-height:24px}}
.needs li{{margin:0 0 var(--s1)}}
.plan{{margin:0}}
.plan img{{display:block;width:100%;height:auto}}
.patch-wrap{{overflow-x:auto;-webkit-overflow-scrolling:touch}}
.patch{{width:100%;border-collapse:collapse;font-size:14px;line-height:20px;min-width:560px}}
.patch th{{text-align:left;font-weight:500;color:var(--muted);font-size:12px;letter-spacing:.08em;text-transform:uppercase;padding:var(--s2) var(--s2) var(--s2) 0;border-bottom:1px solid var(--line)}}
.patch td{{padding:var(--s2) var(--s2) var(--s2) 0;border-bottom:1px solid var(--line);vertical-align:top}}
.patch td:first-child,.patch td:nth-child(4){{color:var(--muted);font-variant-numeric:tabular-nums;white-space:nowrap}}
.cover{{margin:var(--s4) 0 0}}
.cover img{{display:block;width:100%;height:auto}}
.cover figcaption{{margin-top:var(--s2)}}
.tracks{{list-style:none;margin:var(--s4) 0 0;padding:0;counter-reset:t}}
.tracks .side{{margin:var(--s4) 0 var(--s2);font-size:13px;letter-spacing:.14em}}
.tracks .side:first-child{{margin-top:0}}
.tracks button{{all:unset;box-sizing:border-box;cursor:pointer;width:100%;display:grid;grid-template-columns:2.2em minmax(0,1fr) auto;gap:var(--s3);align-items:baseline;padding:var(--s2) 0;border-bottom:1px solid var(--line);font-size:15px;line-height:22px;color:var(--ink)}}
.tracks button .n,.tracks button .d{{color:var(--muted);font-variant-numeric:tabular-nums}}
.tracks button:hover,.tracks button:focus-visible{{color:var(--accent-hi)}}
.tracks button[aria-current="true"]{{color:var(--accent-hi)}}
.tracks button[aria-current="true"] .n{{color:var(--accent-hi)}}
.drive{{position:relative;margin-top:var(--s4);height:200px;background:var(--surface);border:1px solid var(--line);overflow:hidden}}
.drive iframe{{position:absolute;inset:0;width:100%;height:100%;border:0}}
.drive .now{{position:absolute;left:var(--s3);top:var(--s2);z-index:1;font-size:12px;letter-spacing:.14em;color:var(--muted);pointer-events:none}}
</style>
</head>
<body>
<div class="wrap">
<header>
  <a class="wordmark" href="/" aria-label="The Clive, home"><img src="/assets/logo.svg" alt="The Clive" width="175" height="15"></a>
  <nav class="label" aria-label="Main">
    <a href="{home}">{home_l}</a>
    <a href="{press}">{press_l} <span class="sl">/</span>/ EPK</a>
    <a href="/booking/"{nav_cur}>Booking</a>
  </nav>
</header>
<main>
"""


NAV = {"en": ("/", "Home", "/press/", "Press"), "fr": ("/fr/", "Accueil", "/fr/press/", "Presse"),
       "de": ("/de/", "Home", "/de/press/", "Presse")}
# Public chooser /booking/: a saved choice (localStorage tc-lang) wins, otherwise the browser's first language, default English
CHOOSE = ("<script>(function(){try{var s=localStorage.getItem('tc-lang'),l=s||((navigator.languages&&navigator.languages[0])||navigator.language||'').slice(0,2).toLowerCase();"
          "if(['fr','de','en'].indexOf(l)<0)l='en';location.replace(l+'/'+location.search+location.hash)}catch(e){}})();</script>\n")
REMEMBER = ("<script>document.querySelectorAll('[data-lang]').forEach(function(a){a.addEventListener('click',function(){"
            "try{localStorage.setItem('tc-lang',a.getAttribute('data-lang'))}catch(e){}})});</script>\n")


def head(lang, title, path):
    home, home_l, press, press_l = NAV[lang]
    if IS_PUBLIC:
        robots = '<meta name="description" content="Booking The Clive: rock band from Biel/Bienne with its own light show. Videos, live facts, stage plot, press photos and contact.">'
        canonical = f'<link rel="canonical" href="https://www.the-clive.com/booking/{path}">\n'
        canonical += ''.join(f'<link rel="alternate" hreflang="{l}" href="https://www.the-clive.com/booking/{l}/">\n' for l in ORDER)
        canonical += '<link rel="alternate" hreflang="x-default" href="https://www.the-clive.com/booking/">\n'
        if path == "":
            canonical += CHOOSE
        nav_cur = ' aria-current="page"'
    else:
        robots, canonical, nav_cur = '<meta name="robots" content="noindex,nofollow">', '', ''
    return HEAD.format(lang=lang, title=title, robots=robots, canonical=canonical, nav_cur=nav_cur,
                       home=home, home_l=home_l, press=press, press_l=press_l)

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
document.querySelectorAll('.copy').forEach(function(b){{var lab=b.textContent;b.addEventListener('click',function(){{var t=b.getAttribute('data-copy')||document.getElementById(b.getAttribute('data-target')).innerText;function sel(){{var c=b.getAttribute('data-target')?document.getElementById(b.getAttribute('data-target')):b.previousElementSibling,r=document.createRange();r.selectNodeContents(c);var g=getSelection();g.removeAllRanges();g.addRange(r)}}function done(){{b.textContent=b.getAttribute('data-done');setTimeout(function(){{b.textContent=lab}},1600)}}try{{navigator.clipboard.writeText(t).then(done,sel)}}catch(e){{sel()}}}})}});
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
    c = dict(LANGS[code], **(PUBLIC[code] if IS_PUBLIC else {}))
    bios = BIOS_PUBLIC if IS_PUBLIC else BIOS
    o = [head(c["html_lang"], c["page_title"], f"{code}/")]

    o.append('  <section aria-labelledby="h-top" style="padding-top:var(--s5)">\n')
    o.append(f'    <nav class="lang label" aria-label="{c["lang_aria"]}">\n')
    for l in ORDER:
        cur = ' aria-current="page"' if l == code else ''
        dl = f' data-lang="{l}"' if IS_PUBLIC else ''
        o.append(f'      <a href="../{l}/" hreflang="{l}" lang="{l}"{dl}{cur}>{NAMES[l]}</a>\n')
    o.append('    </nav>\n')
    if IS_PUBLIC:
        o.append('    ' + REMEMBER)
    o.append(f'    <p class="label muted" style="margin:0 0 var(--s2)">{c["top_label"]}</p>\n')
    o.append('    <h1 class="album" id="h-top" style="margin-bottom:var(--s5)">The Clive</h1>\n')
    o.append('    <div class="prose">\n' + ''.join(f'      <p>{p}</p>\n' for p in c["intro"]) + '    </div>\n')
    o.append('    <div class="keyfacts">\n' + facts(c["keyfacts"]) + '    </div>\n  </section>\n\n')

    o.append(f'  <section aria-labelledby="h-videos">\n    <h2 class="label" id="h-videos">{c["h_videos"]}</h2>\n')
    if not IS_PUBLIC:
      o.append('    <div class="clip">\n')
      o.append(yt(A10_VIDEO, f'The Clive, {c["a10_title"]}, {c["video_word"]}'))
      o.append(f'    <p class="caps">{c["a10_title"]}</p>\n    <p class="caption muted">{c["a10_caption"]}</p>\n    </div>\n')
    o.append('    <div class="clip">\n')
    o.append(yt(Z19_VIDEO, f'The Clive, {c["z19_title"]}, {c["video_word"]}'))
    o.append(f'    <p class="caps">{c["z19_title"]}</p>\n    <p class="caption muted">{c["z19_caption"]}</p>\n    </div>\n')
    o.append('    <div class="clip">\n')
    o.append(yt(A02_VIDEO, f'The Clive, {c["a02_title"]}, {c["video_word"]}'))
    o.append(f'    <p class="caps">{c["a02_title"]}</p>\n    <p class="caption muted">{c["a02_caption"]}</p>\n    </div>\n  </section>\n\n')

    if not IS_PUBLIC:
        o.append(f'  <section aria-labelledby="h-album">\n    <h2 class="label" id="h-album">{c["h_album"]}</h2>\n')
        o.append(f'    <div class="prose"><p>{c["album_text"]}</p></div>\n')
        o.append(f'    <figure class="cover"><img src="{MEDIA_PRIVATE}album_mockup.jpg" alt="{c["cover_alt"]}" width="1600" height="1040" loading="lazy"><figcaption class="caption muted">{c["cover_credit"]}</figcaption></figure>\n')
        o.append(f'    <p class="caption muted">{c["player_hint"]}</p>\n    <div class="tracks" id="tracks">\n')
        for i, (name, fid, sec) in enumerate(TRACKS):
            if i in (0, 6):
                o.append(f'      <p class="label muted side">{c["side_a"] if i == 0 else c["side_b"]}</p>\n')
            cur = ' aria-current="true"' if i == 0 else ''
            o.append(f'      <button type="button" data-id="{fid}"{cur}><span class="n">{i + 1:02d}</span><span class="caps">{name}</span><span class="d">{sec // 60}:{sec % 60:02d}</span></button>\n')
        o.append('    </div>\n')
        o.append(f'    <div class="drive"><iframe id="drive" src="https://drive.google.com/file/d/{TRACKS[0][1]}/preview" title="{TRACKS[0][0]}" loading="lazy" allow="autoplay"></iframe></div>\n')
        o.append('    <script>(function(){var f=document.getElementById("drive"),b=document.querySelectorAll("#tracks button");'
                 'b.forEach(function(x){x.addEventListener("click",function(){b.forEach(function(y){y.removeAttribute("aria-current")});'
                 'x.setAttribute("aria-current","true");f.src="https://drive.google.com/file/d/"+x.getAttribute("data-id")+"/preview";'
                 'f.title=x.querySelector(".caps").textContent})})})();</script>\n')
        o.append(f'    <div class="actions">{ext(SPOTIFY, c["spotify_btn"])}</div>\n  </section>\n\n')

    o.append(f'  <section aria-labelledby="h-live">\n    <h2 class="label" id="h-live">{c["h_live"]}</h2>\n')
    o.append(facts(c["live"]))
    o.append('  </section>\n\n')
    o.append(tech_section(code, MEDIA, facts, f'<a href="mailto:{MAIL}">{MAIL}</a>'))

    o.append(f'  <section aria-labelledby="h-refs">\n    <h2 class="label" id="h-refs">{c["h_refs"]}</h2>\n')
    o.append(f'    <div class="prose"><p>{c["refs_intro"]}</p></div>\n')
    o.append(facts([(k, f'{v} {c["more"]}') for k, v in c["refs"]]) + '  </section>\n\n')

    o.append(f'  <section aria-labelledby="h-kit">\n    <h2 class="label" id="h-kit">{c["h_kit"]}</h2>\n')
    o.append(f'    <div class="prose"><p>{c["kit_intro"]}</p><p>{c["photos_soon"]}</p></div>\n    <div class="thumbs three">\n')
    for n in PRESS_PHOTOS:
        full = f"TheClive_photo-{n}_Pierre-Daendliker.jpg"
        o.append(f'      <figure><a href="{MEDIA}{full}" download><img src="{MEDIA}thumb_p{n}.jpg" alt="{c["photo_alt"]}" width="720" height="720" loading="lazy"></a>'
                 f'<figcaption><span>{c["press_photo"]} {n}</span><a href="{MEDIA}{full}" download>{c["dl"]}</a></figcaption></figure>\n')
    o.append(f'    </div>\n    <p class="caption muted">{c["press_credit"]}.</p>\n    <ul class="dl caps">\n')
    if not IS_PUBLIC:
        o.append(f'      <li><a href="{MEDIA_PRIVATE}TheClive_album-2027_pochette.jpg" download>{c["cover_dl"]}</a> <span class="when"><a href="{MEDIA_PRIVATE}TheClive_album-2027_pochette.jpg" download>JPG</a></span></li>\n')
    o.append(f'      <li><a href="{MEDIA}TheClive_logo_blanc.png" download>{c["logo_w"]}</a> <span class="when"><a href="{MEDIA}TheClive_logo_blanc.png" download>PNG</a> · <a href="{MEDIA}TheClive_logo_blanc.svg" download>SVG</a></span></li>\n')
    o.append(f'      <li><a href="{MEDIA}TheClive_logo_noir.png" download>{c["logo_b"]}</a> <span class="when"><a href="{MEDIA}TheClive_logo_noir.png" download>PNG</a> · <a href="{MEDIA}TheClive_logo_noir.svg" download>SVG</a></span></li>\n')
    o.append('    </ul>\n')
    o.append(f'    <p class="label muted sub">{c["h_bio"]}</p>\n')
    for i, (lname, text) in enumerate(bios):
        o.append(f'    <div class="bio"><div class="head"><span class="label muted">{lname}</span>'
                 f'<button class="copy" type="button" data-target="bio-{i}" data-done="{c["copied"]}">{c["copy"]}</button></div>'
                 f'<p class="bio-text" id="bio-{i}">{text}</p></div>\n')
    o.append(f'    <p class="caption muted">{c["lineup_label"]} : {LINEUP}</p>\n  </section>\n\n'.replace(" : ", " : " if code == "fr" else ": "))

    o.append(f'  <section aria-labelledby="h-contact">\n    <h2 class="label" id="h-contact">{c["h_contact"]}</h2>\n')
    o.append(f'    <p class="label muted" style="margin:0 0 var(--s3)">{c["contact_label"]}</p>\n')
    o.append(f'    <div class="mail"><code>{MAIL}</code><button class="copy" type="button" data-copy="{MAIL}" data-done="{c["copied"]}">{c["copy"]}</button></div>\n')
    o.append(f'    <div class="actions"><a class="btn solid" href="mailto:{MAIL}">{MAIL}</a></div>\n  </section>\n')
    o.append(FOOT)
    return ''.join(o)


def chooser():
    o = [head("en" if IS_PUBLIC else "fr", "Booking — The Clive", "")]
    o.append('  <section aria-labelledby="h-top" style="padding-top:var(--s5)">\n')
    o.append('    <p class="label muted" style="margin:0 0 var(--s2)">Booking</p>\n')
    o.append('    <h1 class="album" id="h-top" style="margin-bottom:var(--s5)">The Clive</h1>\n    <div class="actions">\n')
    dl = (lambda l: f' data-lang="{l}"' if IS_PUBLIC else '')
    o.extend(f'      <a class="btn solid" href="{l}/" hreflang="{l}" lang="{l}"{dl(l)}>{NAMES[l]}</a>\n' for l in ORDER)
    if IS_PUBLIC:
        o.append('    ' + REMEMBER)
    o.append('    </div>\n  </section>\n')
    o.append(FOOT)
    return ''.join(o)


os.makedirs(OUT, exist_ok=True)
SW = [(l, (f"/booking/{l}/" if IS_PUBLIC else f"{l}/")) for l in ("en", "fr", "de")]
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8", newline="\n").write(switch.apply(chooser(), SW, None))
for l in ORDER:
    os.makedirs(os.path.join(OUT, l), exist_ok=True)
    out = switch.apply(page(l), [(c, h if IS_PUBLIC else f"../{c}/") for c, h in SW], l)
    if l != "en":  # the wordmark leads to the home page in the same language
        out = out.replace('<a class="wordmark" href="/" ', f'<a class="wordmark" href="/{l}/" ', 1)
    if l == "fr":  # French typography: no line break inside « » or before : ;
        for a, b in (("« ", "« "), (" »", " »"), (" :", " :"), (" ;", " ;")):
            out = out.replace(a, b)
    open(os.path.join(OUT, l, "index.html"), "w", encoding="utf-8", newline="\n").write(out)
print("ok", OUT)
