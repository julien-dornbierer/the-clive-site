"""PROPOSAL (not published): one-page stage plot + input list, landscape A4, as touring riders do it.

Run: python3 tools/booking/stageplan2.py -> /tmp/sp2/TheClive_stage-plot-2027.svg
Stage coordinates in metres: x from stage right (0) to stage left (8), y from the back wall (0) to the edge (6).
Sources: tech.py (patch), "Light Show - Matériel setup B3" (fixtures, cases), Julien's corrections of 16.12.2026.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tech import PATCH  # noqa: E402

DIRECT = {2, 4, 5}   # fiche v1: kick out, snare bottom, hi-hat go straight to the venue stage box; 4th line still to confirm

ROOT = Path(__file__).resolve().parents[2]
OUT = Path("/tmp/sp2")

CW, CH = 2400, 1697                 # landscape A4 ratio
INK, PAPER, MUTE = "#16171a", "#fbfaf7", "#8a8c8e"
GREY, GREY_L = "#cfcdc6", "#ecebe6"
ACC, ACC_L = "#d0761c", "#fbe6cf"   # the band's light rig, nothing else
FONT = "Jost, Futura, Arial, sans-serif"

S = 168                              # px per metre
X0, Y0 = 92, 300                     # stage top-left (stage right / upstage corner)
W, H = 8, 6
o = []


def P(x, y):
    return X0 + x * S, Y0 + y * S


def add(s):
    o.append(s)


def t(x, y, s, size=20, anchor="middle", weight=400, fill=INK, ls=0, m=True):
    if m:
        x, y = P(x, y)
    sp = f' letter-spacing="{ls}"' if ls else ""
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}"{sp}>{s}</text>')


def r(x, y, w, h, fill="none", stroke=INK, sw=2, dash=None, rx=0, c=True):
    if c:
        x, y = x - w / 2, y - h / 2
    px, py = P(x, y)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<rect x="{px:.1f}" y="{py:.1f}" width="{w*S:.1f}" height="{h*S:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def ci(x, y, rad, fill="none", stroke=INK, sw=2, dash=None):
    px, py = P(x, y)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{rad*S:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def ln(x1, y1, x2, y2, stroke=INK, sw=2, dash=None, arrow=None, m=True):
    if m:
        x1, y1 = P(x1, y1)
        x2, y2 = P(x2, y2)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    a = f' marker-end="url(#{arrow})"' if arrow else ""
    add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"{d}{a}/>')


def chip(x, y, label, dark=True):
    """Input number(s) in a small black box, as on console scribble strips."""
    w = 14 + 12.5 * len(label)
    px, py = P(x, y)
    add(f'<rect x="{px - w/2:.1f}" y="{py - 15:.1f}" width="{w:.1f}" height="30" rx="3" fill="{INK if dark else PAPER}" stroke="{INK}" stroke-width="2"/>')
    t(px, py + 7.5, label, size=20, weight=600, fill=PAPER if dark else INK, m=False)


def power(x, y, label):
    """230 V drop: the plug outline with its circuit name, the way power drops are marked on riders."""
    px, py = P(x, y)
    add(f'<rect x="{px - 30:.1f}" y="{py - 15:.1f}" width="60" height="30" rx="15" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
        f'<path d="M{px - 18:.1f},{py:.1f} l7,-9 l-2,7 h6 l-7,9 l2,-7 z" fill="{INK}"/>')
    t(px + 9, py + 7, label, size=17, weight=600, m=False)


def vmic(x, y, n):
    """Vocal mic: crossed circle (the usual rider symbol) and its input."""
    px, py = P(x, y)
    rr = 15
    add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{rr}" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>'
        f'<path d="M{px-10.6:.1f},{py-10.6:.1f} L{px+10.6:.1f},{py+10.6:.1f} M{px-10.6:.1f},{py+10.6:.1f} L{px+10.6:.1f},{py-10.6:.1f}" stroke="{INK}" stroke-width="2"/>')
    chip(x + 0.27, y, n)


def drum(x, y, rad):
    """Shell seen from above: hoop, head and a few lugs."""
    ci(x, y, rad, fill=PAPER, sw=2.2)
    ci(x, y, rad * 0.84, fill="#ffffff", sw=1)
    import math
    for k in range(6):
        a = k * math.pi / 3 + 0.3
        px, py = P(x + math.cos(a) * rad, y + math.sin(a) * rad)
        add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3" fill="{INK}"/>')


def cym(x, y, rad):
    """Cymbal: thin disc over the kit, grooves, bell."""
    px, py = P(x, y)
    R = rad * S
    add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{R:.1f}" fill="#efe7cf" fill-opacity="0.85" stroke="#7d6b3a" stroke-width="1.6"/>'
        f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{R*0.68:.1f}" fill="none" stroke="#b5a271" stroke-width="0.9"/>'
        f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{R*0.3:.1f}" fill="#d9caa0" stroke="#7d6b3a" stroke-width="1.2"/>'
        f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.6" fill="{INK}"/>')


def bulb(x, y):
    ci(x, y, 0.065, fill=ACC_L, stroke=ACC, sw=2)
    ci(x, y, 0.022, fill=ACC, stroke=ACC, sw=0)


def person(x, y, name):
    ci(x, y, 0.3, fill=PAPER, sw=2)
    t(x, y + 0.02, name, size=20, weight=600, ls=1)
    t(x, y + 0.17, "IEM", size=16, weight=500, fill=MUTE, ls=1)


def logo(x, y, h, fill):
    src = (ROOT / "site/assets/logo.svg").read_text()
    d = re.search(r'<path[^>]* d="([^"]+)"', src).group(1)
    k = h / 700
    add(f'<path transform="translate({x},{y}) scale({k:.5f})" fill="{fill}" d="{d}"/>')


def plot():
    # dimension lines, outside the stage
    yd = Y0 - 34
    ln(X0, yd, X0 + W * S, yd, sw=1.4, arrow="ar", m=False)
    ln(X0 + W * S, yd, X0, yd, sw=1.4, arrow="ar", m=False)
    add(f'<rect x="{X0 + W*S/2 - 46}" y="{yd - 14}" width="92" height="28" fill="{PAPER}"/>')
    t(X0 + W * S / 2, yd + 7, "8 m", size=19, weight=500, m=False)
    xd = X0 - 40
    ln(xd, Y0, xd, Y0 + H * S, sw=1.4, arrow="ar", m=False)
    ln(xd, Y0 + H * S, xd, Y0, sw=1.4, arrow="ar", m=False)
    add(f'<rect x="{xd - 16}" y="{Y0 + H*S/2 - 30}" width="32" height="60" fill="{PAPER}"/>')
    add(f'<text transform="translate({xd + 7},{Y0 + H*S/2}) rotate(-90)" font-size="19" font-weight="500" text-anchor="middle">6 m</text>')

    r(0, 0, W, H, fill="#ffffff", sw=3, c=False)
    t(4, 0.24, "UPSTAGE", size=17, weight=500, fill=MUTE, ls=4)

    # backdrop and its uplights
    ln(1, 1.0, 7, 1.0, sw=6, dash="16 9")
    t(4, 0.62, "WHITE BACKDROP 6 × 4 m  ·  OPTIONAL", size=20, weight=600, ls=1)
    t(4, 0.84, "only if the venue has a pipe or truss at ~4 m; the uplights go with it", size=18, fill=MUTE)
    for x in (1.7, 6.3):
        r(x, 1.5, 0.25, 0.25, fill=ACC_L, stroke=ACC, sw=2.4, dash="6 4")
        ln(x, 1.36, x, 1.12, stroke=ACC, sw=2.4, arrow="aa")
        t(x, 1.86, "uplight", size=18, fill=ACC, weight=500)

    # bar case behind the riser, hazer next to it
    r(4, 1.72, 1.24, 0.45, fill=GREY_L, stroke=INK, sw=2)
    for x in (3.64, 4.36):
        r(x, 1.72, 0.52, 0.215, fill=ACC_L, stroke=ACC, sw=2.4)
    t(4, 1.37, "2 LED bars · 12 moving heads, on their case on the floor", size=18, fill=ACC, weight=500)
    r(5.0, 1.72, 0.32, 0.39, fill=ACC_L, stroke=ACC, sw=2.4, dash="6 4")
    t(5.22, 1.7, "hazer", size=18, fill=ACC, weight=500, anchor="start")
    t(5.22, 1.86, "optional", size=15, fill=MUTE, anchor="start")

    # riser and kit
    r(4, 2.95, 3, 2, fill="url(#hatch)", sw=2.4)
    t(4, 4.13, "RISER ~3 × 2 m (2 × 2 m OK) · h 40 cm", size=17, weight=500, fill=MUTE, ls=1)
    # throne
    ci(4.0, 2.42, 0.17, fill=GREY, sw=1.6)
    ci(4.0, 2.42, 0.09, fill=GREY_L, sw=1.2)
    # kick, seen from above: shell between two hoops, front head towards the audience; strobe inside
    r(4.0, 3.2, 0.56, 0.42, fill=PAPER, sw=2.2, rx=6)
    for yy in (3.03, 3.37):
        ln(3.75, yy, 4.25, yy, sw=1.4)
    ci(4.0, 3.2, 0.05, fill=ACC, stroke=ACC, sw=0)
    # shells: floor tom (drummer's right = stage right), toms on the kick, snare and hi-hat on his left
    for (x, y, rad) in ((3.48, 2.78, 0.2), (3.83, 2.93, 0.15), (4.17, 2.93, 0.16), (4.44, 2.68, 0.18)):
        drum(x, y, rad)
    cym(4.8, 2.6, 0.18)                  # hi-hat
    cym(4.66, 3.22, 0.23)                # crash
    cym(3.26, 3.2, 0.27)                 # ride
    # drummer's MIDI controller: starts songs, samples and light cues; cable to the computer in the rack
    r(4.47, 2.3, 0.3, 0.2, fill=PAPER, sw=2.2, rx=4)      # above the snare, within the drummer's reach
    t(4.47, 2.345, "MIDI", size=14, weight=600)
    ln(4.62, 2.3, 5.85, 2.3, sw=1.8, dash="4 4")
    t(4, 3.72, "DRUMS", size=21, weight=600, ls=1)
    chip(4, 2.13, "1–10")

    # X32 rack and stage box
    r(6.35, 2.45, 1.0, 0.62, fill=PAPER, sw=2.6)
    t(6.35, 2.33, "X32 RACK", size=20, weight=600, ls=1)
    t(6.35, 2.52, "IEM · split · DMX", size=16, fill=MUTE)
    chip(6.35, 2.66, "16 · 17")
    r(7.45, 2.45, 0.6, 0.42, fill=PAPER, sw=2, dash="7 5")
    t(7.45, 2.42, "STAGE", size=15, weight=600)
    t(7.45, 2.58, "BOX", size=15, weight=600)
    ln(6.86, 2.45, 7.14, 2.45, sw=2, dash="7 5")
    t(7.45, 2.9, "venue · ≤ 3 m", size=15, fill=MUTE)

    # Nukes on their cases
    for x in (2.15, 5.85):
        r(x, 3.55, 0.62, 0.62, fill=GREY_L, sw=2)
        r(x, 3.62, 0.42, 0.17, fill=ACC_L, stroke=ACC, sw=2.4)
        t(x, 3.45, "NUKE", size=16, weight=600, fill=ACC, ls=1)
        ln(x, 3.92, x, 4.3, stroke=ACC, sw=2.4, arrow="aa")

    # amps, performers, pedalboards, vocal mics
    for x, name, n in ((1.05, "BASS AMP", "13"), (6.95, "GTR AMP", "15")):
        r(x, 3.45, 0.95, 0.46, fill=GREY, sw=2)
        t(x, 3.47, name, size=17, weight=600)
        chip(x, 3.62 + 0.01, n, dark=False)
    person(1.6, 4.62, "BASS")
    person(4.0, 4.62, "VOCALS")
    person(6.4, 4.62, "GUITAR")
    r(1.6, 5.1, 0.74, 0.24, fill=GREY_L, sw=1.8)
    chip(1.6, 5.1, "11 · 12")
    r(6.4, 5.1, 0.74, 0.24, fill=GREY_L, sw=1.8)
    chip(6.4, 5.1, "14")
    vmic(1.6, 5.52, "18")
    vmic(4.0, 5.32, "19")
    vmic(6.4, 5.52, "20")

    # side washes: on the floor in the wings, level with the band, firing straight across (house does the front)
    for x in (0.3, 7.7):
        r(x, 4.62, 0.3, 0.3, fill=ACC_L, stroke=ACC, sw=2.4)
        ln(x + (0.2 if x < 4 else -0.2), 4.62, x + (0.88 if x < 4 else -0.88), 4.62, stroke=ACC, sw=2.4, arrow="aa")
        t(x, 4.98, "side", size=17, fill=ACC, weight=500)

    # 230 V drops
    for x, y, lab in ((0.42, 4.05, "L1"), (7.58, 4.05, "L2"), (2.85, 1.62, "L3"),
                      (0.42, 2.75, "S"), (7.5, 1.72, "S"), (2.3, 5.1, "S"), (5.7, 5.1, "S")):
        power(x, y, lab)

    # edges
    by = Y0 + H * S
    t(X0, by + 40, "STAGE RIGHT", size=19, weight=500, anchor="start", ls=2, m=False)
    t(X0 + W * S, by + 40, "STAGE LEFT", size=19, weight=500, anchor="end", ls=2, m=False)
    t(X0 + W * S / 2, by + 44, "AUDIENCE  ·  FOH", size=22, weight=600, ls=6, m=False)

    # key, one line
    ky = by + 100
    kx = X0
    items = [("acc", "Band's lights, on the floor"), ("case", "Flight case"), ("pw", "230 V drop: L = light, S = sound"),
             ("chip", "FOH input"), ("opt", "Optional")]
    for kind, lab in items:
        if kind == "acc":
            add(f'<rect x="{kx}" y="{ky - 18}" width="30" height="22" fill="{ACC_L}" stroke="{ACC}" stroke-width="2.4"/>')
            w = 40
        elif kind == "case":
            add(f'<rect x="{kx}" y="{ky - 18}" width="30" height="22" fill="{GREY_L}" stroke="{INK}" stroke-width="2"/>')
            w = 40
        elif kind == "pw":
            add(f'<rect x="{kx}" y="{ky - 22}" width="60" height="30" rx="15" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
                f'<path d="M{kx + 12},{ky - 7} l7,-9 l-2,7 h6 l-7,9 l2,-7 z" fill="{INK}"/>')
            t(kx + 39, ky, "S", size=17, weight=600, m=False)
            w = 70
        elif kind == "opt":
            add(f'<rect x="{kx}" y="{ky - 18}" width="30" height="22" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>')
            w = 40
        elif kind == "bulb":
            add(f'<circle cx="{kx + 12}" cy="{ky - 7}" r="11" fill="{ACC_L}" stroke="{ACC}" stroke-width="2"/><circle cx="{kx + 12}" cy="{ky - 7}" r="3.7" fill="{ACC}"/>')
            w = 32
        else:
            add(f'<rect x="{kx}" y="{ky - 22}" width="40" height="30" rx="3" fill="{INK}"/>')
            t(kx + 20, ky, "18", size=20, weight=600, fill=PAPER, m=False)
            w = 50
        t(kx + w, ky, lab, size=19, anchor="start", m=False)
        kx += w + 18 + len(lab) * 9.3


def inputs():
    x0, y0, wid = 1500, 300, 812
    cols = [("#", 46), ("Source", 196), ("Mic / DI", 246), ("Stand", 188), ("Via", 100), ("48V", 36)]
    t(x0, y0 - 30, "INPUT LIST", size=24, weight=600, anchor="start", ls=3, m=False)
    t(x0 + wid, y0 - 30, "20 inputs + talkback", size=19, anchor="end", fill=MUTE, m=False)
    add(f'<line x1="{x0}" y1="{y0 - 14}" x2="{x0 + wid}" y2="{y0 - 14}" stroke="{INK}" stroke-width="3"/>')
    rh = 40
    y = y0 + 14
    cx = x0
    for name, w in cols:
        t(cx + 6, y, name.upper(), size=15, weight=600, anchor="start", fill=MUTE, ls=1.5, m=False)
        cx += w
    y += 14
    groups = {1: "DRUMS", 11: "BASS", 14: "GUITAR", 16: "SAMPLES", 18: "VOCALS"}
    rows = [(n, src[2], (mic if isinstance(mic, str) else mic[2]).replace("Darkglass Anagram", "Darkglass"), p48, stand[2]) for n, src, mic, p48, stand, _ in PATCH]
    rows.append(("TB", "Talkback", "FOH → X32 rack", False, "—"))
    for i, (n, src, mic, p48, stand) in enumerate(rows):
        if n in groups and n != 1:
            add(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + wid}" y2="{y:.1f}" stroke="{INK}" stroke-width="1.4"/>')
        elif i:
            add(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + wid}" y2="{y:.1f}" stroke="{GREY}" stroke-width="1"/>')
        if n == "TB":
            add(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + wid}" y2="{y:.1f}" stroke="{INK}" stroke-width="1.4"/>')
        by = y + rh / 2 + 7
        if i % 2 == 0:
            pass
        cx = x0
        via = "" if n == "TB" else ("direct" if n in DIRECT else "X32 split")
        vals = [str(n), src, mic, stand.replace(" (inside the kick)", ", in kick").replace("none (clip)", "clip"), via, "●" if p48 else ""]
        for j, ((_, w), v) in enumerate(zip(cols, vals)):
            if j == 0:
                add(f'<rect x="{cx + 2}" y="{by - 22}" width="{34 if n != "TB" else 38}" height="28" rx="3" fill="{INK}"/>')
                t(cx + (19 if n != "TB" else 21), by - 1, v, size=17, weight=600, fill=PAPER, m=False)
            elif j == 4 and v:
                d = v == "direct"
                add(f'<rect x="{cx + 2}" y="{by - 21}" width="{90}" height="27" rx="13.5" fill="{PAPER if d else GREY_L}" stroke="{INK if d else GREY}" stroke-width="{2 if d else 1}"/>')
                t(cx + 47, by - 2, v, size=16.5, weight=600 if d else 400, fill=INK if d else "#55575a", m=False)
            else:
                t(cx + 6, by, v, size=18.5, anchor="start", weight=500 if j == 1 else 400, fill=INK if j < 3 else "#3b3d40", m=False)
            cx += w
        y += rh
    add(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + wid}" y2="{y:.1f}" stroke="{INK}" stroke-width="3"/>')

    # notes, four short blocks
    notes = [
        ("MONITORING", "In-ear only, from our X32 rack and split. No wedges, no monitor desk."),
        ("FOH", "Lines marked direct go straight to your stage box. The 16 others leave our X32 split on our 16-ch XLR multicore (3 m)."),
        ("POWER", "230 V: 3 separate lighting circuits (L1–L3), sound on its own circuit (S)."),
        ("SHOW CONTROL", "The drummer starts each song from a MIDI controller on the riser: click, samples and our light cues follow."),
        ("LIGHT", "Our rig, all on the floor, run from the rack over DMX. House keeps front and house lights."),
    ]
    y += 52
    for head, body in notes:
        t(x0, y, head, size=16, weight=600, anchor="start", ls=2, m=False)
        words, line, lines = body.split(), "", []
        for wd in words:
            if len(line) + len(wd) > 58:
                lines.append(line)
                line = wd
            else:
                line = (line + " " + wd).strip()
        lines.append(line)
        for k, l in enumerate(lines):
            t(x0 + 170, y + k * 28, l, size=19.5, anchor="start", m=False)
        y += 28 * len(lines) + 20


def build():
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" width="{CW}" height="{CH}" font-family="{FONT}">')
    add('<defs>'
        f'<pattern id="hatch" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="12" height="12" fill="#f4f3ef"/><line x1="0" y1="0" x2="0" y2="12" stroke="{GREY}" stroke-width="2"/></pattern>'
        f'<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,1 L9,5 L0,9" fill="none" stroke="{INK}" stroke-width="1.6"/></marker>'
        f'<marker id="aa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker>'
        '</defs>')
    add(f'<rect width="100%" height="100%" fill="{PAPER}"/>')
    # header band
    add(f'<rect x="0" y="0" width="{CW}" height="168" fill="{INK}"/>')
    logo(X0, 58, 52, PAPER)
    t(CW - 88, 84, "STAGE PLOT &amp; INPUT LIST 2027", size=34, weight=600, anchor="end", fill=PAPER, ls=4, m=False)
    t(CW - 88, 124, "Indicative layout, adapted to each stage  ·  drawn to scale on 8 × 6 m  ·  version 16.12.2026",
      size=20, anchor="end", fill="#b9bab6", m=False)
    plot()
    inputs()
    # footer
    add(f'<line x1="{X0}" y1="{CH - 78}" x2="{CW - 88}" y2="{CH - 78}" stroke="{INK}" stroke-width="1.4"/>')
    t(X0, CH - 40, "Booking &amp; advance: booking@zwickyrecords.com  ·  zwickyrecords.com", size=20, anchor="start", m=False)
    t(CW - 88, CH - 40, "THE CLIVE · the-clive.com", size=20, anchor="end", weight=600, ls=2, m=False)
    add('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "TheClive_stage-plot-2027.svg").write_text(build(), encoding="utf-8")
    print("ok")
