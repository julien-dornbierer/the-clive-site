"""Draws the 2027 stage plan (top view, to scale) as a plain drafting-style SVG.

Source: "THE CLIVE - FICHE TECHNIQUE SON & LUMIÈRE 2027 (v1)" of 27.11.2026.
Run: python3 tools/booking/stageplan.py  -> site/booking/tc-4d81b7/media/TheClive_stage-plan-2027.svg
Stage coordinates are in metres: x from jardin (0) to cour (8), y from the back wall (0) to the stage edge (6).
"""
from pathlib import Path

S = 92            # pixels per metre
X0, Y0 = 70, 120  # top-left corner of the stage
W, H = 8, 6       # stage, metres
INK = "#1d1d1b"
PAPER = "#f6f4ee"
FONT = "Jost, Futura, 'Century Gothic', Arial, sans-serif"

out = []


def P(x, y):
    return X0 + x * S, Y0 + y * S


def add(s):
    out.append(s)


def text(x, y, s, size=11, anchor="middle", weight=400, spacing=0, px=False):
    if not px:
        x, y = P(x, y)
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}"{ls}>{s}</text>')


def rect(x, y, w, h, fill="none", sw=1.4, dash=None, rx=0, center=True):
    if center:
        x, y = x - w / 2, y - h / 2
    px, py = P(x, y)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<rect x="{px:.1f}" y="{py:.1f}" width="{w*S:.1f}" height="{h*S:.1f}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"{d}/>')


def circle(x, y, r, fill="none", sw=1.4, dash=None):
    px, py = P(x, y)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r*S:.1f}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"{d}/>')


def line(x1, y1, x2, y2, sw=1.4, dash=None, arrow=False):
    a, b = P(x1, y1)
    c, d_ = P(x2, y2)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = ' marker-end="url(#arr)"' if arrow else ""
    add(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d_:.1f}" stroke="{INK}" stroke-width="{sw}" stroke-linecap="round"{d}{m}/>')


def mic(x, y, n):
    """Mic stand seen from above: base, boom towards the musician, input number in a small circle."""
    circle(x, y, 0.05, fill=INK, sw=1)
    line(x, y, x, y - 0.32, sw=1.2)
    circle(x + 0.24, y + 0.06, 0.11, fill=PAPER, sw=1)
    text(x + 0.24, y + 0.1, n, size=10, weight=500)


def socket(x, y, label):
    """230 V outlet: circle with the two pins, label next to it."""
    circle(x, y, 0.1, fill=PAPER, sw=1.2)
    for dx in (-0.035, 0.035):
        circle(x + dx, y, 0.012, fill=INK, sw=0)
    text(x, y + 0.27, label, size=9.5, weight=500)


def bulb(x, y):
    circle(x, y, 0.07, fill=PAPER, sw=1)
    line(x - 0.05, y - 0.05, x + 0.05, y + 0.05, sw=0.9)
    line(x - 0.05, y + 0.05, x + 0.05, y - 0.05, sw=0.9)


def build():
    cw, ch = X0 * 2 + W * S, Y0 + H * S + 250
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {cw:.0f} {ch:.0f}" width="{cw:.0f}" height="{ch:.0f}" '
        f'font-family="{FONT}" fill="{INK}">')
    add('<defs><pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        f'<line x1="0" y1="0" x2="0" y2="7" stroke="{INK}" stroke-width="0.6" opacity="0.45"/></pattern>'
        f'<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0,1 L9,5 L0,9" fill="none" stroke="{INK}" stroke-width="1.4"/></marker></defs>')
    add(f'<rect width="100%" height="100%" fill="{PAPER}"/>')

    # header
    text(X0, 52, "THE CLIVE", size=13, anchor="start", weight=500, spacing=4, px=True)
    text(X0, 82, "Stage plan 2027", size=24, anchor="start", weight=500, px=True)
    text(X0 + W * S, 52, "Top view, to scale · typical stage 8 × 6 m", size=12, anchor="end", px=True)
    text(X0 + W * S, 72, "Numbers in circles = FOH inputs (see patch list)", size=12, anchor="end", px=True)

    # 1 m grid and stage outline
    for i in range(1, W):
        line(i, 0, i, H, sw=0.4, dash="2 4")
    for j in range(1, H):
        line(0, j, W, j, sw=0.4, dash="2 4")
    rect(0, 0, W, H, sw=1.8, center=False)
    text(0.08, -0.12, "BACK WALL", size=9.5, anchor="start", spacing=2)

    # backdrop, uplights behind it, LED tubes on its edges
    line(1, 1.0, 7, 1.0, sw=3)
    for i in range(25):
        x = 1 + i * 0.25
        line(x, 0.94, x, 1.0, sw=0.8)
    text(4, 0.6, "white backdrop 6 × 4 m (B1)", size=10.5)
    text(4, 0.78, "needs a pipe or truss at ~4 m", size=10.5)
    for x in (2.5, 5.5):
        rect(x, 0.4, 0.28, 0.2, sw=1.2)
        line(x, 0.52, x, 0.88, sw=1, arrow=True)
        text(x, 0.22, "uplight", size=10)
    for x in (0.82, 7.18):
        circle(x, 1.0, 0.07, fill=INK, sw=1)
    text(0.82, 1.3, "LED tube", size=10)
    text(7.18, 1.3, "LED tube", size=10)

    # hazer, back jardin
    rect(1.25, 1.65, 0.45, 0.3, sw=1.2)
    text(1.25, 1.69, "HAZER", size=9, weight=500)

    # drum riser 3 x 2 m with the kit, the two LED bars and the mirror stand
    rect(4, 2.4, 3, 2, fill="url(#hatch)", sw=1.6)
    text(4, 3.3, "riser 3 × 2 m · h 40 cm", size=10.5)
    for x in (3.25, 4.75):
        rect(x, 1.58, 1.0, 0.13, fill=PAPER, sw=1.2)
    text(4, 1.8, "2 moving-head LED bars", size=9.5)
    circle(4, 1.18, 0.11, fill=PAPER, sw=1.2)
    circle(4, 1.18, 0.03, fill=INK, sw=0)
    text(4.62, 1.22, "mirror + pinspot", size=10)
    # kit, drummer facing the audience
    circle(4, 2.03, 0.12, fill=PAPER, sw=1.1)                        # throne
    rect(4, 2.78, 0.5, 0.36, fill=PAPER, sw=1.4, rx=8)              # kick
    circle(4, 2.82, 0.04, fill=INK, sw=0)                           # strobe in the kick
    circle(3.95, 2.42, 0.12, fill=PAPER, sw=1.1)                    # rack tom
    circle(4.55, 2.25, 0.19, fill=PAPER, sw=1.1)                    # floor tom
    circle(3.6, 2.3, 0.15, fill=PAPER, sw=1.1)                      # snare
    circle(3.22, 2.2, 0.15, fill=PAPER, sw=1.1)                     # hi-hat
    circle(3.22, 2.2, 0.05, sw=0.8)
    circle(3.38, 2.7, 0.2, sw=0.9, dash="3 2")                      # crash
    circle(4.72, 2.72, 0.22, sw=0.9, dash="3 2")                    # ride
    text(4, 3.12, "DRUMS · 1–10", size=10.5, weight=500)
    bulb(3.05, 3.1)

    # IEM rack back cour, stage box and multicore
    rect(6.35, 1.95, 0.7, 0.45, fill=PAPER, sw=1.4)
    text(6.35, 1.92, "IEM RACK", size=9, weight=500)
    text(6.35, 2.06, "16 · 17", size=9)
    rect(7.45, 1.95, 0.55, 0.32, sw=1.2, dash="4 3")
    text(7.45, 1.99, "STAGE BOX", size=7.5, weight=500)
    line(6.7, 1.95, 7.17, 1.95, sw=1.1, dash="5 3")
    text(7.45, 2.3, "FOH stage box", size=9.5)
    text(7.45, 2.43, "≤ 3 m from rack", size=9.5)

    # Nuke 2 on their cases, facing the audience
    for x in (2.05, 5.95):
        rect(x, 3.05, 0.42, 0.42, fill=PAPER, sw=1.4)
        line(x, 3.3, x, 3.72, sw=1, arrow=True)
        text(x, 3.09, "NUKE", size=8.5, weight=500)
    text(2.05, 3.9, "on case", size=9.5)
    text(5.95, 3.9, "on case", size=9.5)

    # bass, jardin
    rect(1.15, 3.0, 0.8, 0.42, fill=PAPER, sw=1.4)
    text(1.15, 3.04, "ORANGE · 13", size=9, weight=500)
    bulb(1.72, 2.84)
    circle(1.6, 4.05, 0.28, sw=1, dash="3 3")
    text(1.6, 4.09, "BASS", size=10, weight=500)
    rect(1.6, 4.55, 0.62, 0.22, fill=PAPER, sw=1.1)
    text(1.6, 4.59, "11 · 12", size=9)
    mic(1.6, 5.0, "18")

    # guitar, cour
    rect(6.85, 3.0, 0.8, 0.42, fill=PAPER, sw=1.4)
    text(6.85, 3.04, "ORANGE · 15", size=9, weight=500)
    bulb(6.28, 2.84)
    circle(6.4, 4.05, 0.28, sw=1, dash="3 3")
    text(6.4, 4.09, "GUITAR", size=10, weight=500)
    rect(6.4, 4.55, 0.62, 0.22, fill=PAPER, sw=1.1)
    text(6.4, 4.59, "14", size=9)
    mic(6.4, 5.0, "20")

    # lead vocals, centre
    circle(4, 4.55, 0.28, sw=1, dash="3 3")
    text(4, 4.59, "VOCALS", size=10, weight=500)
    mic(4, 5.25, "19")
    bulb(4.55, 4.85)

    # side washes on the floor, downstage corners, aimed at the band
    rect(0.35, 5.55, 0.32, 0.32, fill=PAPER, sw=1.3)
    line(0.55, 5.4, 1.15, 4.85, sw=1, arrow=True)
    text(0.42, 5.98 - 0.2, "", size=1)
    rect(7.65, 5.55, 0.32, 0.32, fill=PAPER, sw=1.3)
    line(7.45, 5.4, 6.85, 4.85, sw=1, arrow=True)
    text(0.95, 5.62, "side wash", size=10, anchor="start")
    text(7.05, 5.62, "side wash", size=10, anchor="end")

    # 230 V: 3 separate lighting circuits (L1-L3), sound on its own (S)
    socket(0.45, 3.55, "L1")
    socket(7.55, 3.55, "L2")
    socket(3.25, 1.2, "L3")
    socket(0.45, 2.45, "S")
    socket(6.35, 1.45, "S")

    # stage edge, audience, sides
    by = Y0 + H * S
    text(X0 + W * S / 2, by + 34, "AUDIENCE", size=13, weight=500, spacing=6, px=True)
    text(X0, by + 22, "JARDIN · stage right", size=11, anchor="start", px=True)
    text(X0 + W * S, by + 22, "COUR · stage left", size=11, anchor="end", px=True)

    # legend and title block
    ly = by + 80
    lx = X0
    add(f'<line x1="{lx}" y1="{ly - 22}" x2="{X0 + W * S}" y2="{ly - 22}" stroke="{INK}" stroke-width="0.8"/>')
    items = [
        ("mic", "Vocal mic, FOH input number"),
        ("sock", "230 V outlet · L1–L3 lighting (3 separate circuits) · S sound"),
        ("bulb", "Vintage bulb, one per musician (band's own)"),
        ("box", "Band gear · all lighting on the floor, nothing on the grid"),
        ("dash", "16-ch multicore, IEM split → FOH stage box"),
    ]
    for i, (kind, label) in enumerate(items):
        y = ly + i * 24
        sx, sy = lx + 12, y - 4
        if kind == "mic":
            add(f'<circle cx="{sx}" cy="{sy}" r="9" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>'
                f'<text x="{sx}" y="{sy + 3.5}" font-size="9" text-anchor="middle" font-weight="500">18</text>')
        elif kind == "sock":
            add(f'<circle cx="{sx}" cy="{sy}" r="9" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>'
                f'<circle cx="{sx - 3}" cy="{sy}" r="1.2"/><circle cx="{sx + 3}" cy="{sy}" r="1.2"/>')
        elif kind == "bulb":
            add(f'<circle cx="{sx}" cy="{sy}" r="6.5" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>'
                f'<path d="M{sx-4.5},{sy-4.5} L{sx+4.5},{sy+4.5} M{sx-4.5},{sy+4.5} L{sx+4.5},{sy-4.5}" stroke="{INK}" stroke-width="0.9"/>')
        elif kind == "box":
            add(f'<rect x="{sx - 10}" y="{sy - 7}" width="20" height="14" fill="{PAPER}" stroke="{INK}" stroke-width="1.3"/>')
        else:
            add(f'<line x1="{sx - 11}" y1="{sy}" x2="{sx + 11}" y2="{sy}" stroke="{INK}" stroke-width="1.1" stroke-dasharray="5 3"/>')
        text(lx + 34, y, label, size=11.5, anchor="start", px=True)

    tx, tw, th = X0 + W * S - 250, 250, 118
    add(f'<rect x="{tx}" y="{ly - 10}" width="{tw}" height="{th}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
    add(f'<line x1="{tx}" y1="{ly + 26}" x2="{tx + tw}" y2="{ly + 26}" stroke="{INK}" stroke-width="0.8"/>')
    add(f'<line x1="{tx}" y1="{ly + 62}" x2="{tx + tw}" y2="{ly + 62}" stroke="{INK}" stroke-width="0.8"/>')
    text(tx + 12, ly + 12, "THE CLIVE · STAGE PLAN 2027", size=11, anchor="start", weight=500, spacing=1, px=True)
    text(tx + 12, ly + 44, "Version 16.12.2026 · tech rider v1", size=10.5, anchor="start", px=True)
    text(tx + 12, ly + 82, "booking@zwickyrecords.com", size=10.5, anchor="start", px=True)
    # scale bar
    sx0 = tx + 12
    add(f'<line x1="{sx0}" y1="{ly + 98}" x2="{sx0 + S}" y2="{ly + 98}" stroke="{INK}" stroke-width="1.6"/>'
        f'<line x1="{sx0}" y1="{ly + 93}" x2="{sx0}" y2="{ly + 103}" stroke="{INK}" stroke-width="1.2"/>'
        f'<line x1="{sx0 + S}" y1="{ly + 93}" x2="{sx0 + S}" y2="{ly + 103}" stroke="{INK}" stroke-width="1.2"/>')
    text(sx0 + S + 10, ly + 102, "1 m", size=10.5, anchor="start", px=True)

    add('</svg>')
    return "\n".join(out)


if __name__ == "__main__":
    dest = Path(__file__).resolve().parents[2] / "site/booking/tc-4d81b7/media/TheClive_stage-plan-2027.svg"
    dest.write_text(build(), encoding="utf-8")
    print("wrote", dest)
