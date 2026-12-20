# Content of the unlisted booking page (FR, DE, EN). build.py renders it.
# Private page for programmers: never link it from the navigation, the sitemap or another public page.

SLUG = "tc-4d81b7"
Z19_VIDEO = "Ap48Vq1q2V8"      # final official video (YouTube, 20.12.2026)
A02_VIDEO = "tvCrLse6IT0"      # official video, public
A10_VIDEO = "8G1Rrra3Thw"      # provisional cut (unlisted YouTube), unreleased
ALBUM = "https://drive.google.com/drive/folders/1RSZwZAYJ9-A8_ayADpTOGmBLB5Iwx690"     # 11 tracks, codes only
# Album player: the MP3s stay on Google Drive (shared by link, ID3 tags = codes only), never in this repo.
# The page plays them through Drive's own embedded player (drive.google.com/file/d/<id>/preview).
# (code shown, Drive file id, length in seconds); only released singles get their title.
TRACKS = [
    ("Z19 // DON'T PANIC", "1racCgsQJK0_YThS-WMrUAtXVFHI-ctAp", 224),
    ("A09", "1Btvia9rRfF7T27SxS25iHGGTRmlFZOHq", 197),
    ("Z14B", "1SgsTLvR43_7p5bwoGuAhVF6SFhh5bMWy", 190),
    ("Z15", "1JuDhfeJHgEFopEyJib48-177WHQqAkES", 170),
    ("S01", "1GgSdVPZdo8lgbMaOtdH6-oN1WpKh5zNE", 209),
    ("A01", "1pF7OS6GM2_wSjHYv6bTJmY6DCNycS9KL", 189),
    ("A10 // TRACED &amp; REPLACED", "1CkQTJBpDhdcL7DGt6t0fBKLC1T2f29pT", 178),
    ("JAS01", "1t8hSsoUIeiDfsE7FQwUFgVCsGyRKayFb", 175),
    ("Z08B", "1n6L0lnun0kg7Jn1F23OXyvlX8rsZMzxP", 368),
    ("Z02", "1JaJZhq385bGKaiKNuKvGCbHrjM4v8G-o", 162),
    ("A02 // LOST IN TIME", "1AZ4lE3XtucMBqdTW3vx1pl7kNexYEl8H", 248),
]
EPK = "https://drive.google.com/drive/folders/19b0hrpm29Hma1S8oz8RO3ntGw73y_liC"
SPOTIFY = "https://open.spotify.com/artist/47yrP8BFVfdiWrKkcgoHmh"
INSTAGRAM = "https://www.instagram.com/theclivemusic/"
YOUTUBE = "https://www.youtube.com/@TheCliveMusic"
MAIL = "booking@zwickyrecords.com"
FESTIVALS = "Festi'neuch, Rock Altitude, Paillote Festival, Avalanche Festival, Festi'Cheyres, Morgins Festival, MTZ Festival, Sounds'Boz, Glucose Festival, Bout d'Brousse, Festipôle, sOnnenScène, Poprock Festival, Les Hivernales, Champex-Lac, Magic Masses, {brad}"
MEDIA = "/booking/media/"          # shared media (photos, logos, stage plot), used by both pages
MEDIA_PRIVATE = "../media/"        # unlisted page only (album artwork, never on the public page)
PRESS_PHOTOS = ["01", "02", "03"]   # Pierre Daendliker, A02 video shoot (media/TheClive_photo-NN_Pierre-Daendliker.jpg)
LINEUP = "Malik Nashash · Bastien Jeandrevin · Julien Dornbierer · Jason Zihlmann"
# Short bios, same on every language page (the booker copies the one they need)
BIOS = [
    ("Français", "The Clive est un quatuor rock de Bienne. Son « intergalactic rock » direct, nourri de science-fiction, se vit d'abord sur scène, avec son propre light show. Le troisième album sort en juin 2027 chez Zwicky Records, enregistré à Liverpool au Kempston Street Studios avec James Mottershead (The Kooks, Dinosaur Pile-Up, Marmozets). Groupe 100 % indépendant, The Clive a réalisé lui-même les clips de Z19 et d'A10. Derniers singles : A02 // LOST IN TIME et Z19 // DON'T PANIC."),
    ("Deutsch", "The Clive ist eine Rockband aus Biel. Ihr direkter «Intergalactic Rock» voller Science-Fiction lebt vor allem auf der Bühne, mit eigener Light Show. Das dritte Album erscheint im Juni 2027 bei Zwicky Records, aufgenommen in Liverpool in den Kempston Street Studios mit James Mottershead (The Kooks, Dinosaur Pile-Up, Marmozets). Die Band ist zu 100 % unabhängig und hat die Videoclips zu Z19 und A10 selbst gemacht. Aktuelle Singles: A02 // LOST IN TIME und Z19 // DON'T PANIC."),
    ("English", "The Clive are a rock four-piece from Biel/Bienne, Switzerland. Their straight-ahead “intergalactic rock”, steeped in science fiction, comes alive on stage with their own light show. The third album is out in June 2027 on Zwicky Records, recorded in Liverpool at Kempston Street Studios with James Mottershead (The Kooks, Dinosaur Pile-Up, Marmozets). 100% independent, the band made the Z19 and A10 videos themselves. Latest singles: A02 // LOST IN TIME and Z19 // DON'T PANIC."),
]

LANGS = {
"fr": {
    "html_lang": "fr",
    "page_title": "Booking — The Clive",
    "top_label": "Booking · page privée, merci de ne pas la partager",
    "intro": [
        "The Clive, quatuor rock de Bienne. Un « intergalactic rock » direct, nourri de science-fiction, et un live pensé comme un spectacle, avec son propre light show.",
        "Troisième album en juin 2027 chez Zwicky Records, enregistré à Liverpool au Kempston Street Studios avec James Mottershead (The Kooks, Dinosaur Pile-Up, Marmozets) et masterisé par Kevin Tuffy. Le groupe est 100 % indépendant, autoproduit et autofinancé, et a réalisé lui-même les clips de Z19 et d'A10.",
    ],
    "keyfacts": [
        ("Formation", "4 musiciens (chant, guitare, basse, batterie) et 1 technicien son"),
        ("Set", "Flexible, de 30 à 75 minutes (60 en standard)"),
        ("Disponibles", "Dès mai 2027"),
        ("Booking", "Zwicky Records · " + MAIL),
    ],
    "h_videos": "Clips",
    "z19_title": "Z19 // DON'T PANIC",
    "z19_caption": "Deuxième single, sorti le 18.12.2026. Clip fait maison, tourné sur fond vert par le groupe et ses amis.",
    "a10_title": "A10 // TRACED &amp; REPLACED",
    "a10_caption": "Troisième single, février 2027. Version provisoire du clip, tournée par le groupe lors d'un concert de salon avec son propre light show. Ce n'est pas exactement le matériel du live, mais c'est la même idée : un premier aperçu. Le light show est encore en développement et sera adapté pour la scène. Inédit : merci de le garder pour vous.",
    "a02_title": "A02 // LOST IN TIME",
    "a02_caption": "Premier single, sorti le 13.11.2026. Clip réalisé par Pierre Daendliker au col du Sanetsch.",
    "h_album": "L'album",
    "album_text": "La pochette définitive et les 11 titres du troisième album, dans l'ordre. Seuls Z19 et A02 sont sortis : le reste est inédit, merci de ne pas le diffuser.",
    "cover_alt": "Pochette du troisième album de The Clive, sur la pochette du vinyle",
    "cover_credit": "Pochette : Demian Conrad, Automatico Studio, lui aussi biennois.",
    "player_hint": "Choisissez un titre, puis lancez la lecture dans le lecteur.",
    "side_a": "Face A",
    "side_b": "Face B",
    "cover_dl": "Pochette de l'album",
    "album_btn": "Écouter l'album",
    "spotify_btn": "Spotify",
    "h_live": "Live",
    "live": [
        ("Light show", "Light show propre au groupe, programmé morceau par morceau et calé sur la musique. Il s'adapte à la scène et rend encore mieux à la nuit tombée."),
        ("Créneau", "Le soir de préférence, pour le light show, mais ce n'est pas une condition"),
    ],
    "h_refs": "Déjà sur scène",
    "refs_intro": "Plus de 100 concerts en Suisse romande et alémanique, notamment :",
    "refs": [
        ("Festivals", FESTIVALS.format(brad="Braderie de Bienne")),
        ("Salles", "Bikini Test (La Chaux-de-Fonds), Case à Chocs (Neuchâtel), Ebullition (Bulle), Le Singe (Bienne, vernissage à guichets fermés), La Coupole (Bienne), Hacienda (Sierre), Port Franc (Sion), Grabenhalle (Saint-Gall), Queen Kong Club (Neuchâtel), Le Royal (Tavannes)"),
    ],
    "h_kit": "Pour votre communication",
    "kit_intro": "Tout ce qu'il faut pour l'affiche, le programme et les réseaux, en téléchargement direct.",
    "photos_soon": "Pour l'instant, ce sont des photos professionnelles de Pierre Daendliker, tirées du tournage du premier clip (A02, au col du Sanetsch). Les photos officielles de la sortie de l'album et de la tournée 2027 ne sont pas encore disponibles, mais elles arrivent bientôt.",
    "more": "et bien d'autres",
    "dl": "Télécharger",
    "photo_169": "Photo de groupe · 16:9",
    "photo_43": "Photo de groupe · 4:3",
    "photo_alt": "The Clive, les quatre musiciens",
    "press_photo": "Photo presse",
    "press_credit": "Pierre Daendliker, crédit obligatoire",
    "logo_w": "Logo blanc (fond sombre)",
    "logo_b": "Logo noir (fond clair)",
    "h_bio": "Bio courte",
    "lineup_label": "Line-up",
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
        "Das dritte Album erscheint im Juni 2027 bei Zwicky Records, aufgenommen in Liverpool in den Kempston Street Studios mit James Mottershead (The Kooks, Dinosaur Pile-Up, Marmozets), gemastert von Kevin Tuffy. Die Band ist zu 100 % unabhängig, selbst produziert und selbst finanziert und hat die Videoclips zu Z19 und A10 selbst gemacht.",
    ],
    "keyfacts": [
        ("Besetzung", "4 Musiker (Gesang, Gitarre, Bass, Schlagzeug) und 1 Tontechniker"),
        ("Set", "Flexibel, 30 bis 75 Minuten (Standard 60)"),
        ("Verfügbar", "Ab Mai 2027"),
        ("Booking", "Zwicky Records · " + MAIL),
    ],
    "h_videos": "Videoclips",
    "z19_title": "Z19 // DON'T PANIC",
    "z19_caption": "Zweite Single, erschienen am 18.12.2026. Selbstgemachter Clip, von der Band und ihren Freunden vor dem Greenscreen gedreht.",
    "a10_title": "A10 // TRACED &amp; REPLACED",
    "a10_caption": "Dritte Single, Februar 2027. Provisorische Version des Clips, von der Band bei einem Wohnzimmerkonzert mit ihrer eigenen Light Show gedreht. Es ist nicht genau das Material vom Live-Set, aber dieselbe Idee: ein erster Eindruck. Die Light Show wird noch weiterentwickelt und für die Bühne angepasst. Unveröffentlicht: bitte für sich behalten.",
    "a02_title": "A02 // LOST IN TIME",
    "a02_caption": "Erste Single, erschienen am 13.11.2026. Clip von Pierre Daendliker, gedreht auf dem Sanetschpass.",
    "h_album": "Das Album",
    "album_text": "Das definitive Cover und die 11 Songs des dritten Albums in der richtigen Reihenfolge. Nur Z19 und A02 sind erschienen: der Rest ist unveröffentlicht, bitte nicht weitergeben.",
    "cover_alt": "Cover des dritten Albums von The Clive, auf der Vinylhülle",
    "cover_credit": "Cover: Demian Conrad, Automatico Studio, ebenfalls aus Biel.",
    "player_hint": "Song auswählen, dann im Player auf Play drücken.",
    "side_a": "Seite A",
    "side_b": "Seite B",
    "cover_dl": "Albumcover",
    "album_btn": "Album anhören",
    "spotify_btn": "Spotify",
    "h_live": "Live",
    "live": [
        ("Light Show", "Eigene Light Show, Song für Song programmiert und synchron zur Musik. Sie passt sich der Bühne an und wirkt nach Einbruch der Dunkelheit am besten."),
        ("Slot", "Am liebsten abends, wegen der Light Show, aber keine Bedingung"),
    ],
    "h_refs": "Bereits auf der Bühne",
    "refs_intro": "Über 100 Konzerte in der West- und Deutschschweiz, unter anderem:",
    "refs": [
        ("Festivals", FESTIVALS.format(brad="Braderie Biel")),
        ("Clubs", "Bikini Test (La Chaux-de-Fonds), Case à Chocs (Neuchâtel), Ebullition (Bulle), Le Singe (Biel, ausverkaufte Plattentaufe), Coupole (Biel), Hacienda (Siders), Port Franc (Sitten), Grabenhalle (St. Gallen), Queen Kong Club (Neuchâtel), Le Royal (Tavannes)"),
    ],
    "h_kit": "Für Ihre Kommunikation",
    "kit_intro": "Alles für Plakat, Programm und Social Media, zum direkten Download.",
    "photos_soon": "Im Moment sind das professionelle Fotos von Pierre Daendliker vom Dreh des ersten Videoclips (A02, auf dem Sanetschpass). Die offiziellen Fotos zum Album-Release und zur Tour 2027 sind noch nicht verfügbar, folgen aber in Kürze.",
    "more": "und viele mehr",
    "dl": "Download",
    "photo_169": "Bandfoto · 16:9",
    "photo_43": "Bandfoto · 4:3",
    "photo_alt": "The Clive, die vier Musiker",
    "press_photo": "Pressefoto",
    "press_credit": "Pierre Daendliker, Copyright-Angabe obligatorisch",
    "logo_w": "Logo weiss (dunkler Hintergrund)",
    "logo_b": "Logo schwarz (heller Hintergrund)",
    "h_bio": "Kurzbio",
    "lineup_label": "Besetzung",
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
        "Third album out in June 2027 on Zwicky Records, recorded in Liverpool at Kempston Street Studios with James Mottershead (The Kooks, Dinosaur Pile-Up, Marmozets) and mastered by Kevin Tuffy. The band are 100% independent, self-released and self-funded, and made the Z19 and A10 videos themselves.",
    ],
    "keyfacts": [
        ("Line-up", "4 musicians (vocals, guitar, bass, drums) and 1 sound engineer"),
        ("Set", "Flexible, 30 to 75 minutes (60 as standard)"),
        ("Available", "From May 2027"),
        ("Booking", "Zwicky Records · " + MAIL),
    ],
    "h_videos": "Music videos",
    "z19_title": "Z19 // DON'T PANIC",
    "z19_caption": "Second single, out 18.12.2026. Homemade video, shot against a green screen by the band and their friends.",
    "a10_title": "A10 // TRACED &amp; REPLACED",
    "a10_caption": "Third single, February 2027. Provisional cut of the video, shot by the band at a living-room concert with their own light show. It is not exactly the gear of the live show, but it is the same idea: a first glimpse. The light show is still in development and will be adapted for the stage. Unreleased: please keep it to yourself.",
    "a02_title": "A02 // LOST IN TIME",
    "a02_caption": "First single, out 13.11.2026. Directed by Pierre Daendliker, filmed at the Sanetsch Pass.",
    "h_album": "The album",
    "album_text": "The final artwork and the 11 tracks of the third album, in order. Only Z19 and A02 are out: the rest is unreleased, please do not share it.",
    "cover_alt": "Artwork of The Clive's third album, on the vinyl sleeve",
    "cover_credit": "Artwork: Demian Conrad, Automatico Studio, also based in Biel/Bienne.",
    "player_hint": "Pick a track, then press play in the player.",
    "side_a": "Side A",
    "side_b": "Side B",
    "cover_dl": "Album artwork",
    "album_btn": "Listen to the album",
    "spotify_btn": "Spotify",
    "h_live": "Live",
    "live": [
        ("Light show", "The band's own light show, programmed song by song in sync with the music. It adapts to the stage and looks even better after dark."),
        ("Slot", "Evening preferred, for the light show, but not a requirement"),
    ],
    "h_refs": "Played at",
    "refs_intro": "Over 100 shows across French- and German-speaking Switzerland, including:",
    "refs": [
        ("Festivals", FESTIVALS.format(brad="Braderie Biel/Bienne")),
        ("Venues", "Bikini Test (La Chaux-de-Fonds), Case à Chocs (Neuchâtel), Ebullition (Bulle), Le Singe (Biel/Bienne, sold-out album release), La Coupole (Biel/Bienne), Hacienda (Sierre), Port Franc (Sion), Grabenhalle (St. Gallen), Queen Kong Club (Neuchâtel), Le Royal (Tavannes)"),
    ],
    "h_kit": "For your promotion",
    "kit_intro": "Everything you need for the poster, the programme and social media, as direct downloads.",
    "photos_soon": "For now, these are professional photos by Pierre Daendliker from the shoot of the first music video (A02, at the Sanetsch Pass). The official photos for the album release and the 2027 tour are not available yet, but they are coming soon.",
    "more": "and many more",
    "dl": "Download",
    "photo_169": "Band photo · 16:9",
    "photo_43": "Band photo · 4:3",
    "photo_alt": "The Clive, the four musicians",
    "press_photo": "Press photo",
    "press_credit": "Pierre Daendliker, credit required",
    "logo_w": "White logo (dark background)",
    "logo_b": "Black logo (light background)",
    "h_bio": "Short bio",
    "lineup_label": "Line-up",
    "h_contact": "Contact",
    "contact_label": "Booking · Zwicky Records",
    "copy": "Copy",
    "copied": "Copied",
    "lang_aria": "Langue / Sprache / Language",
    "video_word": "music video",
},
}


# Public booking page (site/booking/{fr,de,en}): same validated texts, minus everything unreleased
# (no A10 video, no album section or artwork, no full title of an unreleased track).
PUBLIC = {
"fr": {
    "top_label": "Booking",
    "intro": [
        LANGS["fr"]["intro"][0],
        "Troisième album en juin 2027 chez Zwicky Records, enregistré à Liverpool au Kempston Street Studios avec James Mottershead (The Kooks, Dinosaur Pile-Up, Marmozets) et masterisé par Kevin Tuffy. Le groupe est 100 % indépendant, autoproduit et autofinancé, et a réalisé lui-même le clip de Z19.",
    ],
},
"de": {
    "top_label": "Booking",
    "intro": [
        LANGS["de"]["intro"][0],
        "Das dritte Album erscheint im Juni 2027 bei Zwicky Records, aufgenommen in Liverpool in den Kempston Street Studios mit James Mottershead (The Kooks, Dinosaur Pile-Up, Marmozets), gemastert von Kevin Tuffy. Die Band ist zu 100 % unabhängig, selbst produziert und selbst finanziert und hat das Video zu Z19 selbst gemacht.",
    ],
},
"en": {
    "top_label": "Booking",
    "intro": [
        LANGS["en"]["intro"][0],
        "Third album out in June 2027 on Zwicky Records, recorded in Liverpool at Kempston Street Studios with James Mottershead (The Kooks, Dinosaur Pile-Up, Marmozets) and mastered by Kevin Tuffy. The band are 100% independent, self-released and self-funded, and made the Z19 video themselves.",
    ],
},
}
BIOS_PUBLIC = [
    (BIOS[0][0], BIOS[0][1].replace("a réalisé lui-même les clips de Z19 et d'A10", "a réalisé lui-même le clip de Z19")),
    (BIOS[1][0], BIOS[1][1].replace("hat die Videoclips zu Z19 und A10 selbst gemacht", "hat das Video zu Z19 selbst gemacht")),
    (BIOS[2][0], BIOS[2][1].replace("made the Z19 and A10 videos themselves", "made the Z19 video themselves")),
]
