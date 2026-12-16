"""Draws the 2027 stage plan (top view, to scale) as a plain drafting-style SVG.

Source: "THE CLIVE - FICHE TECHNIQUE SON & LUMIÈRE 2027 (v1)" of 27.11.2026.
Run: python3 tools/booking/stageplan.py  -> site/booking/tc-4d81b7/media/TheClive_stage-plan-2027.svg
Stage coordinates are in metres: x from jardin (0) to cour (8), y from the back wall (0) to the stage edge (6).
"""
from pathlib import Path

S = 104           # pixels per metre
X0, Y0 = 56, 150  # top-left corner of the stage
W, H = 8, 6       # stage, metres
INK = "#1d1d1b"
PAPER = "#f6f4ee"
SND, SND_F = "#2b6496", "#dde8f1"    # sound
LGT, LGT_F = "#c8741e", "#f7e4cc"    # light
PWR = "#b8322a"                     # 230 V
GEAR_F = "#e7e4dc"                  # backline
FONT = "Jost, Futura, 'Century Gothic', Arial, sans-serif"

out = []


def P(x, y):
    return X0 + x * S, Y0 + y * S


def add(s):
    out.append(s)


def text(x, y, s, size=11, anchor="middle", weight=400, spacing=0, px=False, c=INK):
    if not px:
        x, y = P(x, y)
        size = size * 1.42
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{c}"{ls}>{s}</text>')


def rect(x, y, w, h, fill="none", sw=1.4, dash=None, rx=0, center=True, c=INK):
    if center:
        x, y = x - w / 2, y - h / 2
    px, py = P(x, y)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<rect x="{px:.1f}" y="{py:.1f}" width="{w*S:.1f}" height="{h*S:.1f}" rx="{rx}" fill="{fill}" stroke="{c}" stroke-width="{sw}"{d}/>')


def circle(x, y, r, fill="none", sw=1.4, dash=None, c=INK):
    px, py = P(x, y)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r*S:.1f}" fill="{fill}" stroke="{c}" stroke-width="{sw}"{d}/>')


def line(x1, y1, x2, y2, sw=1.4, dash=None, arrow=False, c=INK):
    a, b = P(x1, y1)
    e, d_ = P(x2, y2)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = (' marker-end="url(#arrL)"' if c == LGT else ' marker-end="url(#arr)"') if arrow else ""
    add(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{e:.1f}" y2="{d_:.1f}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"{d}{m}/>')


def mic(x, y, n):
    """Mic stand seen from above: base, boom towards the musician, input number in a small circle."""
    circle(x, y, 0.05, fill=SND, sw=1, c=SND)
    line(x, y, x, y - 0.32, sw=1.4, c=SND)
    circle(x + 0.24, y + 0.06, 0.11, fill=SND_F, sw=1.2, c=SND)
    text(x + 0.24, y + 0.1, n, size=10, weight=600, c=SND)


def socket(x, y, label):
    """230 V outlet: circle with the two pins, label next to it."""
    circle(x, y, 0.1, fill="#f6dcd9", sw=1.4, c=PWR)
    for dx in (-0.035, 0.035):
        circle(x + dx, y, 0.012, fill=PWR, sw=0, c=PWR)
    text(x, y + 0.27, label, size=9.5, weight=600, c=PWR)


def bulb(x, y):
    circle(x, y, 0.07, fill=LGT_F, sw=1.2, c=LGT)
    line(x - 0.05, y - 0.05, x + 0.05, y + 0.05, sw=1, c=LGT)
    line(x - 0.05, y + 0.05, x + 0.05, y - 0.05, sw=1, c=LGT)


def build():
    cw, ch = X0 * 2 + W * S, Y0 + H * S + 320
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {cw:.0f} {ch:.0f}" width="{cw:.0f}" height="{ch:.0f}" '
        f'font-family="{FONT}" fill="{INK}">')
    add('<defs><pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        f'<line x1="0" y1="0" x2="0" y2="7" stroke="{INK}" stroke-width="0.6" opacity="0.45"/></pattern>'
        f'<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0,1 L9,5 L0,9" fill="none" stroke="{INK}" stroke-width="1.4"/></marker>'
        f'<marker id="arrL" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0,1 L9,5 L0,9" fill="none" stroke="{LGT}" stroke-width="1.4"/></marker></defs>')
    add(f'<rect width="100%" height="100%" fill="{PAPER}"/>')

    # header
    text(X0, 56, "THE CLIVE", size=15, anchor="start", weight=500, spacing=4, px=True)
    text(X0, 96, "Stage plan 2027", size=32, anchor="start", weight=500, px=True)
    text(X0 + W * S, 50, "Indicative layout, adapted to each stage", size=16, anchor="end", weight=600, px=True)
    text(X0 + W * S, 76, "Top view, to scale · drawn on 8 × 6 m", size=16, anchor="end", px=True)
    text(X0 + W * S, 102, "In-ear only, no wedges · numbers = FOH inputs", size=16, anchor="end", px=True)

    # 1 m grid and stage outline
    for i in range(1, W):
        add(f'<line x1="{P(i,0)[0]:.1f}" y1="{P(i,0)[1]:.1f}" x2="{P(i,H)[0]:.1f}" y2="{P(i,H)[1]:.1f}" stroke="{INK}" stroke-width="0.5" opacity="0.18"/>')
    for j in range(1, H):
        add(f'<line x1="{P(0,j)[0]:.1f}" y1="{P(0,j)[1]:.1f}" x2="{P(W,j)[0]:.1f}" y2="{P(W,j)[1]:.1f}" stroke="{INK}" stroke-width="0.5" opacity="0.18"/>')
    rect(0, 0, W, H, sw=2, center=False)

    # backdrop, uplights on the floor in front of it aiming at it
    line(1, 1.0, 7, 1.0, sw=3.2)
    text(4, 0.45, "white backdrop 6 × 4 m", size=10.5, weight=500)
    text(4, 0.72, "needs a pipe or truss at ~4 m", size=10)
    for x in (1.7, 6.3):
        rect(x, 1.5, 0.25, 0.25, fill=LGT_F, sw=1.5, c=LGT)
        line(x, 1.36, x, 1.1, sw=1.4, arrow=True, c=LGT)
        text(x, 1.8, "uplight", size=10, weight=500, c=LGT)

    # hazer, behind the drums
    rect(5.0, 1.72, 0.32, 0.39, fill=LGT_F, sw=1.5, dash="5 3", c=LGT)        # behind the drums, next to the bar case
    text(5.22, 1.77, "hazer (optional)", size=9.5, weight=500, anchor="start", c=LGT)

    # drum riser 3 x 2 m (1 m clear in front of the backdrop), the two LED bars on it, the kit
    rect(4, 2.95, 3, 2, fill="url(#hatch)", sw=1.8)
    rect(4, 1.72, 1.24, 0.45, fill=GEAR_F, sw=1.3)              # bar case, on the floor behind the riser
    for x in (3.64, 4.36):
        rect(x, 1.72, 0.52, 0.215, fill=LGT_F, sw=1.5, c=LGT)    # 6-head bar, 52 cm
    text(4, 1.3, "2 LED bars · 12 moving heads, on their case", size=9.5, weight=500, c=LGT)
    circle(4, 2.62, 0.12, fill=PAPER, sw=1.1)                       # throne
    rect(4, 3.33, 0.5, 0.36, fill=PAPER, sw=1.5, rx=8)              # kick
    circle(4, 3.37, 0.05, fill=LGT, sw=0, c=LGT)                    # strobe in the kick
    circle(3.95, 2.97, 0.12, fill=PAPER, sw=1.1)                    # rack tom
    circle(4.55, 2.82, 0.19, fill=PAPER, sw=1.1)                    # floor tom
    circle(3.6, 2.87, 0.15, fill=PAPER, sw=1.1)                     # snare
    circle(3.22, 2.77, 0.15, fill=PAPER, sw=1.1)                    # hi-hat
    circle(3.22, 2.77, 0.05, sw=0.8)
    circle(3.38, 3.25, 0.2, sw=1, dash="3 2")                       # crash
    circle(4.72, 3.27, 0.22, sw=1, dash="3 2")                      # ride
    rect(5.2, 2.28, 0.34, 0.24, fill=SND_F, sw=1.4, c=SND, rx=3)   # drummer's MIDI controller (song, sample and light triggers)
    text(5.2, 2.32, "MIDI", size=7.5, weight=600, c=SND)
    line(5.37, 2.28, 5.85, 2.28, sw=1.2, dash="3 3", c=SND)
    text(4, 3.72, "DRUMS · 1–10", size=10.5, weight=600, c=SND)
    text(4, 4.14, "riser ~3 × 2 m (2 × 2 m OK) · h 40 cm", size=9.5)

    # band's X32 rack back cour: in-ear mixes, samples (16-17) and DMX from the band's computer; stage box, multicore
    rect(6.35, 2.45, 1.0, 0.62, fill=SND_F, sw=1.6, c=SND)
    text(6.35, 2.3, "X32 RACK", size=9.5, weight=600, c=SND)
    text(6.35, 2.47, "in-ear · samples", size=8, c=SND)
    text(6.35, 2.64, "16 · 17 · DMX", size=8, weight=500, c=SND)
    rect(7.45, 2.45, 0.6, 0.4, fill=SND_F, sw=1.4, dash="5 3", c=SND)
    text(7.45, 2.5, "STAGE", size=7.5, weight=600, c=SND)
    text(7.45, 2.62, "BOX", size=7.5, weight=600, c=SND)
    line(6.85, 2.45, 7.15, 2.45, sw=1.4, dash="5 3", c=SND)
    text(7.45, 2.98, "≤ 3 m", size=9.5, c=SND)
    # DMX from the rack to the band's lights
    line(5.85, 2.3, 5.55, 2.3, sw=1.5, dash="2 3", c=LGT)
    text(5.72, 2.2, "DMX", size=8, weight=600, c=LGT)

    # Nuke 2 on their cases, facing the audience
    for x in (2.15, 5.85):
        rect(x, 3.55, 0.62, 0.62, fill=GEAR_F, sw=1.3)          # Thon case 62 x 62 cm (Thomann)
        rect(x, 3.62, 0.42, 0.17, fill=LGT_F, sw=1.5, c=LGT)     # Nuke 2, 42 x 17 cm, facing the audience
        text(x, 3.47, "NUKE", size=8.5, weight=600, c=LGT)
        line(x, 3.9, x, 4.3, sw=1.4, arrow=True, c=LGT)

    # bass, jardin
    rect(1.05, 3.45, 0.95, 0.46, fill=GEAR_F, sw=1.5)
    text(1.05, 3.51, "AMP · 13", size=9, weight=500)
    circle(1.6, 4.62, 0.32, sw=1.1, dash="3 3")
    text(1.6, 4.68, "BASS", size=10, weight=600)
    rect(1.6, 5.05, 0.7, 0.24, fill=SND_F, sw=1.3, c=SND)
    text(1.6, 5.1, "11 · 12", size=9, weight=600, c=SND)
    mic(1.6, 5.5, "18")

    # guitar, cour
    rect(6.95, 3.45, 0.95, 0.46, fill=GEAR_F, sw=1.5)
    text(6.95, 3.51, "AMP · 15", size=9, weight=500)
    circle(6.4, 4.62, 0.32, sw=1.1, dash="3 3")
    text(6.4, 4.68, "GUITAR", size=10, weight=600)
    rect(6.4, 5.05, 0.7, 0.24, fill=SND_F, sw=1.3, c=SND)
    text(6.4, 5.1, "14", size=9, weight=600, c=SND)
    mic(6.4, 5.5, "20")

    # lead vocals, centre
    circle(4, 4.62, 0.32, sw=1.1, dash="3 3")
    text(4, 4.68, "VOCALS", size=10, weight=600)
    mic(4, 5.3, "19")

    # side washes on the floor in the wings, level with the band, straight across (the venue does the front)
    for x in (0.3, 7.7):
        rect(x, 4.62, 0.3, 0.3, fill=LGT_F, sw=1.5, c=LGT)
        line(x + (0.2 if x < 4 else -0.2), 4.62, x + (0.88 if x < 4 else -0.88), 4.62, sw=1.4, arrow=True, c=LGT)
        text(x, 5.0, "side", size=9.5, weight=500, c=LGT)

    # 230 V: 3 separate lighting circuits (L1-L3), sound on its own (S)
    socket(0.4, 3.95, "L1")
    socket(7.6, 3.95, "L2")
    socket(2.9, 1.65, "L3")
    socket(0.4, 2.85, "S")
    socket(2.25, 5.1, "S")     # bass pedalboard
    socket(5.75, 5.1, "S")     # guitar pedalboard
    socket(7.45, 1.75, "S")

    # stage edge, audience, sides
    by = Y0 + H * S
    text(X0 + W * S / 2, by + 40, "AUDIENCE", size=17, weight=500, spacing=6, px=True)
    text(X0, by + 26, "STAGE RIGHT", size=15, anchor="start", px=True)
    text(X0 + W * S, by + 26, "STAGE LEFT", size=15, anchor="end", px=True)

    # legend and title block
    ly = by + 96
    lx = X0
    add(f'<line x1="{lx}" y1="{ly - 22}" x2="{X0 + W * S}" y2="{ly - 22}" stroke="{INK}" stroke-width="0.8"/>')
    items = [
        ("sw", SND, SND_F, "Sound: X32 rack (in-ear, samples), mics, stage box"),
        ("sw", LGT, LGT_F, "Light: band's rig on the floor, DMX from the rack"),
        ("sw", INK, GEAR_F, "Backline"),
        ("case", None, None, "Flight case, to scale: Nukes and LED bars stand on them"),
        ("mic", None, None, "Vocal mic + FOH input"),
        ("sock", None, None, "230 V · L1–L3 lighting (separate) · S sound"),
    ]
    for i, (kind, c1, c2, label) in enumerate(items):
        y = ly + i * 30
        sx, sy = lx + 12, y - 4
        if kind == "case":
            add(f'<rect x="{sx - 12}" y="{sy - 9}" width="24" height="18" fill="{GEAR_F}" stroke="{INK}" stroke-width="1.3"/>'
                f'<rect x="{sx - 7}" y="{sy - 5}" width="14" height="10" fill="{LGT_F}" stroke="{LGT}" stroke-width="1.3"/>')
        elif kind == "sw":
            add(f'<rect x="{sx - 10}" y="{sy - 7}" width="20" height="14" fill="{c2}" stroke="{c1}" stroke-width="1.5"/>')
        elif kind == "mic":
            add(f'<circle cx="{sx}" cy="{sy}" r="9" fill="{SND_F}" stroke="{SND}" stroke-width="1.2"/>'
                f'<text x="{sx}" y="{sy + 3.5}" font-size="9" text-anchor="middle" font-weight="600" fill="{SND}">18</text>')
        elif kind == "sock":
            add(f'<circle cx="{sx}" cy="{sy}" r="9" fill="#f6dcd9" stroke="{PWR}" stroke-width="1.4"/>'
                f'<circle cx="{sx - 3}" cy="{sy}" r="1.2" fill="{PWR}"/><circle cx="{sx + 3}" cy="{sy}" r="1.2" fill="{PWR}"/>')
        else:
            add(f'<circle cx="{sx}" cy="{sy}" r="6.5" fill="{LGT_F}" stroke="{LGT}" stroke-width="1.2"/>'
                f'<path d="M{sx-4.5},{sy-4.5} L{sx+4.5},{sy+4.5} M{sx-4.5},{sy+4.5} L{sx+4.5},{sy-4.5}" stroke="{LGT}" stroke-width="1"/>')
        text(lx + 36, y, label, size=15, anchor="start", px=True)

    tx, tw, th = X0 + W * S - 270, 270, 150
    add(f'<rect x="{tx}" y="{ly - 10}" width="{tw}" height="{th}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
    add(f'<line x1="{tx}" y1="{ly + 34}" x2="{tx + tw}" y2="{ly + 34}" stroke="{INK}" stroke-width="0.8"/>')
    add(f'<line x1="{tx}" y1="{ly + 74}" x2="{tx + tw}" y2="{ly + 74}" stroke="{INK}" stroke-width="0.8"/>')
    text(tx + 14, ly + 16, "THE CLIVE · STAGE PLAN 2027", size=14, anchor="start", weight=500, spacing=1, px=True)
    text(tx + 14, ly + 56, "Version 16.12.2026", size=14, anchor="start", px=True)
    text(tx + 14, ly + 98, "booking@zwickyrecords.com", size=14, anchor="start", px=True)
    # scale bar
    sx0 = tx + 14
    add(f'<line x1="{sx0}" y1="{ly + 124}" x2="{sx0 + S}" y2="{ly + 124}" stroke="{INK}" stroke-width="1.6"/>'
        f'<line x1="{sx0}" y1="{ly + 119}" x2="{sx0}" y2="{ly + 129}" stroke="{INK}" stroke-width="1.2"/>'
        f'<line x1="{sx0 + S}" y1="{ly + 119}" x2="{sx0 + S}" y2="{ly + 129}" stroke="{INK}" stroke-width="1.2"/>')
    text(sx0 + S + 10, ly + 129, "1 m", size=14, anchor="start", px=True)

    add('</svg>')
    return "\n".join(out)


if __name__ == "__main__":
    dest = Path(__file__).resolve().parents[2] / "site/booking/tc-4d81b7/media/TheClive_stage-plan-2027.svg"
    dest.write_text(build(), encoding="utf-8")
    print("wrote", dest)
