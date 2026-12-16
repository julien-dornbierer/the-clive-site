"""Technical section of the booking page (FR / DE / EN).

Source: "THE CLIVE - FICHE TECHNIQUE SON & LUMIÈRE 2027 (v1)" (Google Doc, 27.11.2026).
Public repo: no private phone numbers or names of technicians here.
"""

MAIL = "booking@zwickyrecords.com"
DIRECT = {2, 4, 5, 7}   # straight to the venue stage box, not through the band's 16-ch split (Julien, 16.12.2026)

# (n, source, mic/output, 48V, stand, provided by venue?) ; source and stand in FR / DE / EN
PATCH = [
    (1, ("Kick in", "Kick in", "Kick in"), "Beta 91", False, ("aucun (dans la grosse caisse)", "keiner (in der Bassdrum)", "none (inside the kick)"), True),
    (2, ("Kick out", "Kick out", "Kick out"), "D6 / Beta 52", False, ("petit pied perche", "kleines Galgenstativ", "short boom"), True),
    (3, ("Caisse claire dessus", "Snare oben", "Snare top"), "SM57", False, ("petit pied perche ou pince", "kleines Galgenstativ oder Klemme", "short boom or clamp"), True),
    (4, ("Caisse claire dessous", "Snare unten", "Snare bottom"), "Beta 57", False, ("pince", "Klemme", "clamp"), True),
    (5, ("Charleston", "Hi-Hat", "Hi-hat"), ("statique", "Kondensator", "condenser"), True, ("petit pied perche", "kleines Galgenstativ", "short boom"), True),
    (6, ("Tom 1", "Tom 1", "Tom 1"), "e604", False, ("aucun (pince intégrée)", "keiner (Klemme)", "none (clip)"), True),
    (7, ("Tom 2", "Tom 2", "Tom 2"), "e604", False, ("aucun (pince intégrée)", "keiner (Klemme)", "none (clip)"), True),
    (8, ("Tom basse", "Floor Tom", "Floor tom"), "e604", False, ("aucun (pince intégrée)", "keiner (Klemme)", "none (clip)"), True),
    (9, ("OH jardin", "OH links", "OH stage right"), ("statique", "Kondensator", "condenser"), True, ("grand pied perche", "grosses Galgenstativ", "tall boom"), True),
    (10, ("OH cour", "OH rechts", "OH stage left"), ("statique", "Kondensator", "condenser"), True, ("grand pied perche", "grosses Galgenstativ", "tall boom"), True),
    (11, ("Basse clean", "Bass clean", "Bass clean"), ("Darkglass Anagram, sortie XLR", "Darkglass Anagram, XLR-Out", "Darkglass Anagram, XLR out"), False, ("aucun", "keiner", "none"), False),
    (12, ("Basse dirty", "Bass dirty", "Bass dirty"), ("Darkglass Anagram, sortie XLR", "Darkglass Anagram, XLR-Out", "Darkglass Anagram, XLR out"), False, ("aucun", "keiner", "none"), False),
    (13, ("Basse, ampli Orange", "Bass, Orange-Amp", "Bass, Orange amp"), "M88", False, ("petit pied perche", "kleines Galgenstativ", "short boom"), True),
    (14, ("Guitare", "Gitarre", "Guitar"), ("Quad Cortex, sortie XLR", "Quad Cortex, XLR-Out", "Quad Cortex, XLR out"), False, ("aucun", "keiner", "none"), False),
    (15, ("Guitare, ampli Orange", "Gitarre, Orange-Amp", "Guitar, Orange amp"), "SM57", False, ("petit pied perche", "kleines Galgenstativ", "short boom"), True),
    (16, ("Samples L", "Samples L", "Samples L"), ("rack X32 du groupe, XLR", "X32-Rack der Band, XLR", "band's X32 rack, XLR"), False, ("aucun", "keiner", "none"), False),
    (17, ("Samples R", "Samples R", "Samples R"), ("rack X32 du groupe, XLR", "X32-Rack der Band, XLR", "band's X32 rack, XLR"), False, ("aucun", "keiner", "none"), False),
    (18, ("Chant basse", "Gesang Bass", "Vocals, bass"), "SM58", False, ("grand pied perche", "grosses Galgenstativ", "tall boom"), True),
    (19, ("Chant lead", "Lead-Gesang", "Lead vocals"), "SM58", False, ("grand pied perche", "grosses Galgenstativ", "tall boom"), True),
    (20, ("Chant guitare", "Gesang Gitarre", "Vocals, guitar"), "SM58", False, ("grand pied perche", "grosses Galgenstativ", "tall boom"), True),
]

TECH = {
    "fr": {
        "h_tech": "Technique",
        "intro": "Version de travail 2027, à valider en résidence avant la tournée. La fiche complète (patch DMX, feuille de route lumière pour la régie) est envoyée sur demande.",
        "facts": [
            ("Équipe", "4 musiciens et un technicien son"),
            ("Son", "In-ear avec le rack X32 et le split du groupe : aucun retour wedge, aucune console retours. 20 lignes à la face, 48 V depuis la face. Basse, guitare et samples sortent en XLR, sans DI."),
            ("Backline", "Entièrement amené par le groupe. Le batteur lance chaque morceau depuis un contrôleur MIDI sur le praticable : clic, samples et lumière suivent."),
            ("Lumière", "Kit du groupe au sol (Nuke et barres LED sur leurs flight cases), rien au grill : 2 barres de 6 lyres, 2 strobes-washes motorisés, uplights au sol devant la toile, 2 washes latéraux au sol, en coulisse, à la hauteur du groupe, strobe dans la grosse caisse. 1 univers DMX envoyé depuis le rack X32 du groupe, automatisé et calé sur la musique. La régie du lieu garde la face et la salle, avec notre feuille de route."),
            ("Brouillard", "Machine à brouillard (hazer), pas de fumée épaisse. Merci de nous dire avant la date si les détecteurs doivent être neutralisés ; le show tourne aussi sans."),
            ("Installation", "Déchargement 20 min, backline et lumière 45 min, réglage lumière 15 min, balances 60 min, calage avec la régie lumière 15 min. Environ 220 kg de lumière en flight cases : accès de plain-pied souhaité."),
        ],
        "h_venue": "À fournir par le lieu",
        "venue": [
            "Façade et console (20 entrées, 48 V)",
            "Boîte de scène à moins de 3 m du rack in-ear (fond de scène, côté cour) et une ligne talkback de la régie vers le rack",
            "Micros et pieds selon le patch : 5 grands pieds perche, 4 à 5 petits, 1 à 2 pinces",
            "Face blanche réglable en 4 zones : chant, basse, guitare, batterie",
            "Praticable batterie d'environ 3 × 2 m (2 × 2 m possible), hauteur 40 cm, jupé noir",
            "Un point d'accroche à environ 4 m derrière la batterie pour la toile 6 × 4 m (sans accroche, le groupe joue sans toile)",
            "3 prises 230 V pour la lumière sur des circuits séparés, et le son sur un circuit à part",
        ],
        "h_plan": "Stage plot &amp; input list",
        "plan_alt": "Stage plot et input list de The Clive sur une page : plan de scène vu de dessus à l'échelle et liste des 20 entrées",
        "plan_dl": "Télécharger le stage plot (PDF)",
        "plan_note": "Plan indicatif : on l'adapte à chaque scène. Cliquer sur l'image pour l'agrandir.",
        "h_patch": "Patch",
        "patch_head": ("N°", "Source", "Micro ou sortie", "48 V", "Pied", "Fourni par", "Passage"),
        "via": ("split X32", "direct"),
        "venue_word": "le lieu",
        "band_word": "le groupe",
        "talkback": ("Talkback", "ligne de la régie vers le rack in-ear"),
        "patch_note": "Quatre lignes de batterie vont en direct sur votre boîte de scène ; les 16 autres passent par notre split et arrivent par notre multipaire 16 XLR de 3 m.",
        "more": "Fiche technique complète et feuille de route lumière sur demande à ",
    },
    "de": {
        "h_tech": "Technik",
        "intro": "Arbeitsversion 2027, wird vor der Tour in der Residenz bestätigt. Das komplette Rider (DMX-Patch, Licht-Ablauf für die Hausregie) schicken wir auf Anfrage.",
        "facts": [
            ("Team", "4 Musiker und ein Tontechniker"),
            ("Ton", "In-Ear mit X32-Rack und Splitter der Band: keine Wedges, kein Monitorpult. 20 Kanäle zum FOH, Phantomspeisung vom FOH. Bass, Gitarre und Samples kommen per XLR, ohne DI."),
            ("Backline", "Komplett von der Band mitgebracht. Der Schlagzeuger startet jeden Song mit einem MIDI-Controller auf dem Riser: Klick, Samples und Licht folgen."),
            ("Licht", "Eigenes Licht der Band am Boden (Nukes und LED-Bars auf ihren Flightcases), nichts im Rigg: 2 Bars mit je 6 Moving Heads, 2 bewegliche Strobe-Washes, Uplights am Boden vor dem Backdrop, 2 seitliche Washes am Boden, in der Gasse auf Höhe der Band, Strobe in der Bassdrum. 1 DMX-Universum aus dem X32-Rack der Band, automatisiert und synchron zur Musik. Frontlicht und Saal bleiben bei der Hausregie, mit unserem Licht-Ablauf."),
            ("Nebel", "Hazer, kein dicker Nebel. Bitte vorher Bescheid geben, falls Rauchmelder deaktiviert werden müssen; die Show läuft auch ohne."),
            ("Aufbau", "Ausladen 20 Min., Backline und Licht 45 Min., Licht einrichten 15 Min., Soundcheck 60 Min., Absprache mit der Lichtregie 15 Min. Rund 220 kg Licht in Flightcases: ebenerdiger Zugang erwünscht."),
        ],
        "h_venue": "Vom Veranstalter",
        "venue": [
            "PA und FOH-Pult (20 Kanäle, Phantomspeisung)",
            "Stagebox höchstens 3 m vom In-Ear-Rack (hinten, Bühne links) und eine Talkback-Leitung vom FOH zum Rack",
            "Mikrofone und Stative laut Patch: 5 grosse Galgenstative, 4 bis 5 kleine, 1 bis 2 Klemmen",
            "Weisses, dimmbares Frontlicht in 4 Zonen: Gesang, Bass, Gitarre, Schlagzeug",
            "Drum-Riser von etwa 3 × 2 m (2 × 2 m geht auch), Höhe 40 cm, schwarz abgehängt",
            "Ein Aufhängepunkt auf etwa 4 m hinter dem Schlagzeug für den Backdrop 6 × 4 m (ohne Aufhängung spielt die Band ohne Backdrop)",
            "3 separate 230-V-Stromkreise fürs Licht, Ton auf einem eigenen Kreis",
        ],
        "h_plan": "Stage Plot &amp; Input List",
        "plan_alt": "Stage Plot und Input List von The Clive auf einer Seite: Bühnenplan von oben, massstabsgetreu, und Liste der 20 Kanäle",
        "plan_dl": "Stage Plot herunterladen (PDF)",
        "plan_note": "Richtplan: Wir passen ihn jeder Bühne an. Zum Vergrössern auf das Bild klicken.",
        "h_patch": "Patch",
        "patch_head": ("Nr.", "Quelle", "Mikro oder Ausgang", "48 V", "Stativ", "Von", "Weg"),
        "via": ("X32-Splitter", "direkt"),
        "venue_word": "Veranstalter",
        "band_word": "Band",
        "talkback": ("Talkback", "Leitung vom FOH zum In-Ear-Rack"),
        "patch_note": "Vier Schlagzeugkanäle gehen direkt in eure Stagebox; die übrigen 16 laufen über unseren Splitter und kommen über unser 16-Kanal-XLR-Multicore (3 m).",
        "more": "Komplettes Tech-Rider und Licht-Ablauf auf Anfrage an ",
    },
    "en": {
        "h_tech": "Technical",
        "intro": "Working version for 2027, to be confirmed in a residency before the tour. The full rider (DMX patch, lighting run sheet for the house LD) is sent on request.",
        "facts": [
            ("Crew", "4 musicians and a sound engineer"),
            ("Sound", "In-ears with the band's own X32 rack and split: no wedges, no monitor desk. 20 inputs to FOH, phantom power from FOH. Bass, guitar and samples come out on XLR, no DIs."),
            ("Backline", "All brought by the band. The drummer starts each song from a MIDI controller on the riser: click, samples and lights follow."),
            ("Lighting", "The band's own rig on the floor (Nukes and LED bars on their flight cases), nothing on the grid: 2 bars of 6 moving heads, 2 moving strobe-washes, floor uplights in front of the backdrop, 2 side washes on the floor in the wings, level with the band, a strobe inside the kick. 1 DMX universe sent from the band's X32 rack, automated and in sync with the music. Front light and house lights stay with the venue's LD, following our run sheet."),
            ("Haze", "Hazer, no thick smoke. Please tell us beforehand if detectors need to be isolated; the show also runs without it."),
            ("Setup", "Load-in 20 min, backline and lighting 45 min, light focus 15 min, soundcheck 60 min, briefing with the venue LD 15 min. About 220 kg of lighting in flight cases: step-free access appreciated."),
        ],
        "h_venue": "Provided by the venue",
        "venue": [
            "PA and FOH desk (20 inputs, phantom power)",
            "Stage box within 3 m of the IEM rack (upstage, stage left) and a talkback line from FOH to the rack",
            "Mics and stands as per the patch: 5 tall booms, 4 to 5 short booms, 1 to 2 clamps",
            "Dimmable white front light in 4 zones: vocals, bass, guitar, drums",
            "Drum riser of about 3 × 2 m (2 × 2 m works too), 40 cm high, black skirt",
            "A hanging point at about 4 m behind the drums for the 6 × 4 m backdrop (without one, the band plays without it)",
            "3 separate 230 V circuits for lighting, sound on its own circuit",
        ],
        "h_plan": "Stage plot &amp; input list",
        "plan_alt": "The Clive stage plot and input list on one page: top view to scale and the 20 inputs",
        "plan_dl": "Download the stage plot (PDF)",
        "plan_note": "Indicative layout: we adapt it to each stage. Click the image to enlarge it.",
        "h_patch": "Patch",
        "patch_head": ("#", "Source", "Mic or output", "48 V", "Stand", "From", "Via"),
        "via": ("X32 split", "direct"),
        "venue_word": "venue",
        "band_word": "band",
        "talkback": ("Talkback", "line from FOH to the IEM rack"),
        "patch_note": "Four drum lines go straight to your stage box; the other 16 run through our split and arrive on our 16-channel XLR multicore (3 m).",
        "more": "Full tech rider and lighting run sheet on request at ",
    },
}

IDX = {"fr": 0, "de": 1, "en": 2}


def cell(v, i):
    return v[i] if isinstance(v, tuple) else v


def section(lang, media, facts, mail_link):
    t = TECH[lang]
    i = IDX[lang]
    o = [f'  <section aria-labelledby="h-tech">\n    <h2 class="label" id="h-tech">{t["h_tech"]}</h2>\n']
    o.append(f'    <div class="prose"><p>{t["intro"]}</p></div>\n')
    o.append(facts(t["facts"]))
    o.append(f'    <h3 class="label sub">{t["h_venue"]}</h3>\n    <ul class="needs">\n')
    o += [f'      <li>{v}</li>\n' for v in t["venue"]]
    o.append('    </ul>\n')
    o.append(f'    <h3 class="label sub">{t["h_plan"]}</h3>\n')
    o.append(f'    <figure class="plan"><a href="{media}TheClive_stage-plot-2027.png" target="_blank" rel="noopener">'
             f'<img src="{media}TheClive_stage-plot-2027.png" alt="{t["plan_alt"]}" width="2400" height="1697" loading="lazy"></a></figure>\n')
    o.append(f'    <p class="needs">{t["plan_note"]}</p>\n')
    o.append(f'    <p><a class="btn solid" href="{media}TheClive_stage-plot-2027.pdf" download>{t["plan_dl"]}</a></p>\n')
    o.append(f'    <h3 class="label sub">{t["h_patch"]}</h3>\n    <div class="patch-wrap"><table class="patch">\n      <thead><tr>')
    o += [f'<th>{h}</th>' for h in t["patch_head"]]
    o.append('</tr></thead>\n      <tbody>\n')
    for n, src, mic, p48, stand, venue in PATCH:
        o.append(f'        <tr><td>{n}</td><td>{src[i]}</td><td>{cell(mic, i)}</td><td>{"✓" if p48 else ""}</td>'
                 f'<td>{stand[i]}</td><td>{t["venue_word"] if venue else t["band_word"]}</td><td>{t["via"][1] if n in DIRECT else t["via"][0]}</td></tr>\n')
    tb = t["talkback"]
    o.append(f'        <tr><td>TB</td><td>{tb[0]}</td><td>{tb[1]}</td><td></td><td></td><td>{t["venue_word"]}</td><td></td></tr>\n')
    o.append('      </tbody>\n    </table></div>\n')
    o.append(f'    <p class="caption muted">{t["patch_note"]}</p>\n')
    o.append(f'    <p class="caption muted">{t["more"]}{mail_link}.</p>\n  </section>\n\n')
    return "".join(o)
