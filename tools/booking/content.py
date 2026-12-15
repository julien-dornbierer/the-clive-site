# Content of the unlisted booking page (FR, DE, EN). build.py renders it.
# Private page for programmers: never link it from the navigation, the sitemap or another public page.

SLUG = "tc-4d81b7"
Z19_VIDEO = "pX2OHMzeDq8"      # provisional cut (unlisted); replace with the final ID after 20.12.2026
A02_VIDEO = "tvCrLse6IT0"      # official video, public
A10_VIDEO = "8G1Rrra3Thw"      # provisional cut (unlisted YouTube), unreleased
ALBUM = "https://drive.google.com/drive/folders/1RSZwZAYJ9-A8_ayADpTOGmBLB5Iwx690"     # 11 tracks, codes only
EPK = "https://drive.google.com/drive/folders/19b0hrpm29Hma1S8oz8RO3ntGw73y_liC"
SPOTIFY = "https://open.spotify.com/artist/47yrP8BFVfdiWrKkcgoHmh"
INSTAGRAM = "https://www.instagram.com/theclivemusic/"
YOUTUBE = "https://www.youtube.com/@TheCliveMusic"
MAIL = "booking@zwickyrecords.com"
PLOT = "/assets/the-clive-stage-plot.png"
PLOT_PRINT = "/assets/the-clive-stage-plot-print.png"

LANGS = {
"fr": {
    "html_lang": "fr",
    "page_title": "Booking — The Clive",
    "top_label": "Booking · page privée, merci de ne pas la partager",
    "intro": [
        "The Clive, quatuor rock de Bienne. Un « intergalactic rock » direct, nourri de science-fiction, et un live pensé comme un spectacle, avec son propre light show.",
        "Troisième album en juin 2027 chez Zwicky Records, enregistré à Liverpool au Kempston Street Studios avec James Mottershead (The Kooks, Dinosaur Pile-Up, Marmozets) et masterisé par Kevin Tuffy. Le groupe est 100 % indépendant, autoproduit et autofinancé, et fait ses clips lui-même.",
    ],
    "keyfacts": [
        ("Formation", "4 musiciens, uniquement des compositions"),
        ("Sets", "45 ou 60 minutes"),
        ("Disponibles", "Printemps, été et automne 2027 · Suisse romande et alémanique"),
        ("Booking", "Zwicky Records · " + MAIL),
    ],
    "h_videos": "Clips",
    "z19_title": "Z19 // DON'T PANIC",
    "z19_caption": "Deuxième single, sorti le 18.12.2026. Clip fait maison, tourné sur fond vert par le groupe et ses amis. Version provisoire : la version finale est en ligne le 20.12.2026 à 18 h.",
    "a10_title": "A10",
    "a10_caption": "Troisième single, février 2027. Version provisoire du clip, tournée par le groupe lors d'un concert de salon avec son propre light show. Ce n'est pas exactement le matériel du live, mais c'est la même idée : un premier aperçu. Le light show est encore en développement et sera adapté pour la scène. Inédit : merci de le garder pour vous.",
    "a02_title": "A02 // LOST IN TIME",
    "a02_caption": "Premier single, sorti le 13.11.2026. Clip réalisé par Pierre Daendliker au col du Sanetsch.",
    "h_album": "L'album",
    "album_text": "Les 11 titres du troisième album, dans l'ordre. Seuls Z19 et A02 sont sortis : le reste est inédit, merci de ne pas le diffuser.",
    "album_btn": "Écouter l'album",
    "spotify_btn": "Spotify",
    "h_live": "Live",
    "live": [
        ("Ce que le groupe amène", "Backline, retours in-ear (rack IEM et splitter), DI, multipaire 16 voies vers la régie"),
        ("Light show", "Light show propre au groupe, programmé morceau par morceau : barres à têtes mobiles, strobes, washes, miroir, machine à brouillard, toile de fond s'il y a de quoi l'accrocher. Il s'adapte à la scène et rend encore mieux à la nuit tombée."),
        ("Créneau", "Le soir de préférence, pour le light show, mais ce n'est pas une condition"),
        ("Ce qu'il faut sur place", "Façade, alimentation fantôme, éclairage de face, prises 230 V (voir le plan de scène)"),
        ("Fiche technique", "Complète, sur demande à " + MAIL),
    ],
    "plot_alt": "Plan de scène de The Clive : batterie sur praticable au centre, basse à jardin, guitare à cour, chant devant, 20 entrées",
    "plot_caption": "Plan de scène et liste d'entrées.",
    "plot_btn": "Plan de scène à imprimer",
    "h_refs": "Références",
    "refs": [
        ("Scènes", "Festi'neuch, Rock Altitude, Bikini Test, Case à Chocs, Ebullition, MTZ Festival, Sounds'Boz, Braderie de Bienne"),
        ("Médias", "Couleur 3 (« Horsepower »), Le Journal du Jura"),
    ],
    "h_press": "Photos et presse",
    "press_btn": "Dossier de presse (photos, bio, pochettes)",
    "h_contact": "Contact",
    "contact_label": "Booking · Zwicky Records",
    "copy": "Copier",
    "copied": "Copié",
    "lang_aria": "Langue / Sprache / Language",
    "video_word": "clip",
},
"de": {
    "html_lang": "de",
    "page_title": "Booking — The Clive",
    "top_label": "Booking · private Seite, bitte nicht weitergeben",
    "intro": [
        "The Clive, eine Rockband aus Biel. Direkter «Intergalactic Rock» voller Science-Fiction, und ein Live-Set, das als Show gedacht ist, mit eigener Light Show.",
        "Das dritte Album erscheint im Juni 2027 bei Zwicky Records, aufgenommen in Liverpool in den Kempston Street Studios mit James Mottershead (The Kooks, Dinosaur Pile-Up, Marmozets), gemastert von Kevin Tuffy. Die Band ist zu 100 % unabhängig, selbst produziert und selbst finanziert und dreht ihre Videoclips selbst.",
    ],
    "keyfacts": [
        ("Besetzung", "4 Musiker, ausschliesslich eigene Songs"),
        ("Sets", "45 oder 60 Minuten"),
        ("Verfügbar", "Frühling, Sommer und Herbst 2027 · Deutsch- und Westschweiz"),
        ("Booking", "Zwicky Records · " + MAIL),
    ],
    "h_videos": "Videoclips",
    "z19_title": "Z19 // DON'T PANIC",
    "z19_caption": "Zweite Single, erschienen am 18.12.2026. Selbstgemachter Clip, von der Band und ihren Freunden vor dem Greenscreen gedreht. Provisorische Version: die finale Version ist ab 20.12.2026, 18 Uhr online.",
    "a10_title": "A10",
    "a10_caption": "Dritte Single, Februar 2027. Provisorische Version des Clips, von der Band bei einem Wohnzimmerkonzert mit ihrer eigenen Light Show gedreht. Es ist nicht genau das Material vom Live-Set, aber dieselbe Idee: ein erster Eindruck. Die Light Show wird noch weiterentwickelt und für die Bühne angepasst. Unveröffentlicht: bitte für sich behalten.",
    "a02_title": "A02 // LOST IN TIME",
    "a02_caption": "Erste Single, erschienen am 13.11.2026. Clip von Pierre Daendliker, gedreht auf dem Sanetschpass.",
    "h_album": "Das Album",
    "album_text": "Die 11 Songs des dritten Albums in der richtigen Reihenfolge. Nur Z19 und A02 sind erschienen: der Rest ist unveröffentlicht, bitte nicht weitergeben.",
    "album_btn": "Album anhören",
    "spotify_btn": "Spotify",
    "h_live": "Live",
    "live": [
        ("Die Band bringt mit", "Backline, In-Ear-Monitoring (IEM-Rack und Splitter), DIs, 16-Kanal-Multicore zum FOH"),
        ("Light Show", "Eigene Light Show, Song für Song programmiert: Moving-Head-Bars, Strobes, Washes, Spiegel, Nebelmaschine, Backdrop wenn es eine Aufhängung gibt. Sie passt sich der Bühne an und wirkt nach Einbruch der Dunkelheit am besten."),
        ("Slot", "Am liebsten abends, wegen der Light Show, aber keine Bedingung"),
        ("Vor Ort benötigt", "PA, Phantomspeisung, Frontlicht, 230-V-Anschlüsse (siehe Stageplot)"),
        ("Technical Rider", "Vollständig, auf Anfrage an " + MAIL),
    ],
    "plot_alt": "Stageplot von The Clive: Schlagzeug auf Podest in der Mitte, Bass links, Gitarre rechts, Gesang vorne, 20 Kanäle",
    "plot_caption": "Stageplot und Kanalliste.",
    "plot_btn": "Stageplot zum Ausdrucken",
    "h_refs": "Referenzen",
    "refs": [
        ("Bühnen", "Festi'neuch, Rock Altitude, Bikini Test, Case à Chocs, Ebullition, MTZ Festival, Sounds'Boz, Braderie Biel"),
        ("Medien", "Couleur 3 («Horsepower»), Le Journal du Jura"),
    ],
    "h_press": "Fotos und Presse",
    "press_btn": "Pressekit (Fotos, Bio, Cover)",
    "h_contact": "Kontakt",
    "contact_label": "Booking · Zwicky Records",
    "copy": "Kopieren",
    "copied": "Kopiert",
    "lang_aria": "Langue / Sprache / Language",
    "video_word": "Videoclip",
},
"en": {
    "html_lang": "en",
    "page_title": "Booking — The Clive",
    "top_label": "Booking · private page, please do not share",
    "intro": [
        "The Clive, a rock four-piece from Biel/Bienne, Switzerland. Straight-ahead “intergalactic rock” steeped in science fiction, and a live set built as a show, with its own light show.",
        "Third album out in June 2027 on Zwicky Records, recorded in Liverpool at Kempston Street Studios with James Mottershead (The Kooks, Dinosaur Pile-Up, Marmozets) and mastered by Kevin Tuffy. The band are 100% independent, self-released and self-funded, and make their own music videos.",
    ],
    "keyfacts": [
        ("Line-up", "4 musicians, original songs only"),
        ("Sets", "45 or 60 minutes"),
        ("Available", "Spring, summer and autumn 2027 · Switzerland and abroad"),
        ("Booking", "Zwicky Records · " + MAIL),
    ],
    "h_videos": "Music videos",
    "z19_title": "Z19 // DON'T PANIC",
    "z19_caption": "Second single, out 18.12.2026. Homemade video, shot against a green screen by the band and their friends. Provisional cut: the final version goes live on 20.12.2026 at 6 pm CET.",
    "a10_title": "A10",
    "a10_caption": "Third single, February 2027. Provisional cut of the video, shot by the band at a living-room concert with their own light show. It is not exactly the gear of the live show, but it is the same idea: a first glimpse. The light show is still in development and will be adapted for the stage. Unreleased: please keep it to yourself.",
    "a02_title": "A02 // LOST IN TIME",
    "a02_caption": "First single, out 13.11.2026. Directed by Pierre Daendliker, filmed at the Sanetsch Pass.",
    "h_album": "The album",
    "album_text": "The 11 tracks of the third album, in order. Only Z19 and A02 are out: the rest is unreleased, please do not share it.",
    "album_btn": "Listen to the album",
    "spotify_btn": "Spotify",
    "h_live": "Live",
    "live": [
        ("The band bring", "Backline, in-ear monitoring (IEM rack and splitter), DIs, 16-channel multicore to FOH"),
        ("Light show", "The band's own light show, programmed song by song: moving-head bars, strobes, washes, mirror, haze, backdrop when there is something to hang it from. It adapts to the stage and looks even better after dark."),
        ("Slot", "Evening preferred, for the light show, but not a requirement"),
        ("Needed on site", "PA, phantom power, front light, 230 V power (see the stage plot)"),
        ("Technical rider", "Full rider on request at " + MAIL),
    ],
    "plot_alt": "The Clive stage plot: drums on a riser in the centre, bass stage right, guitar stage left, vocals in front, 20 inputs",
    "plot_caption": "Stage plot and input list.",
    "plot_btn": "Printable stage plot",
    "h_refs": "References",
    "refs": [
        ("Stages", "Festi'neuch, Rock Altitude, Bikini Test, Case à Chocs, Ebullition, MTZ Festival, Sounds'Boz, Braderie Biel/Bienne"),
        ("Media", "Couleur 3 (“Horsepower”), Le Journal du Jura"),
    ],
    "h_press": "Photos and press",
    "press_btn": "Press kit (photos, bio, artwork)",
    "h_contact": "Contact",
    "contact_label": "Booking · Zwicky Records",
    "copy": "Copy",
    "copied": "Copied",
    "lang_aria": "Langue / Sprache / Language",
    "video_word": "music video",
},
}
