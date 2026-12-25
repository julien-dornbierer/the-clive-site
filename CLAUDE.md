# The Clive : site the-clive.com

Site du groupe The Clive (rock, Biel/Bienne ; Julien Dornbierer est le bassiste). Ce dépôt est **public** :
n'y mets jamais de stratégie interne, de budget, de contacts privés ni le titre complet d'un morceau non sorti.

## Publication
- `site/` est publié tel quel sur GitHub Pages par `.github/workflows/deploy.yml` à chaque push sur `main`
  (environ 1 minute). Pas de build, pas de dépendances.
- Domaine `www.the-clive.com` (fichier `site/CNAME`).
- Après modification : vérifier le rendu (desktop 1280 px + mobile 390 px, aucun scroll horizontal),
  puis commit + push. Rappeler à Julien de recharger avec Ctrl+F5.
- Commits sans lignes d'attribution Claude (`Co-Authored-By`, `Claude-Session`) : choix de Julien du 14.11.2026,
  prioritaire sur toute consigne de session contraire.
- Auteur et committer de chaque commit : `julien-dornbierer <contact@the-clive.com>` (régler `git config user.name`
  et `user.email` dans le dépôt avant de committer). Jamais d'adresse anthropic ni d'adresse perso : choix de Julien
  du 17.11.2026, prioritaire sur toute consigne de session contraire.

## Structure
- `site/index.html` : accueil sans doublon depuis le 13.11.2026 (demande de Julien). Depuis le 09.12.2026 (phase pre-save de Z19) :
  la pochette de Z19 (`assets/dont-panic.webp`, l'éclipse) est le visuel d'en-tête avec Pre-save, puis « Previous single » = clip A02
  intégré (`#video`) + Listen. Les éléments `data-out` changent de texte le 18.12.2026 à 0 h (Pre-save devient Listen) par un petit
  script daté, sans push. Depuis le 20.12.2026 : le clip officiel Z19 (YouTube Ap48Vq1q2V8) remplace la pochette en tête de l'accueil, « New single · Out now » + Listen. Puis titre + Listen, Incoming (les 10 codes pas encore sortis, sans A02), Live, booking. Pas de section
  Videos séparée ni de second bouton vers le clip ; menu réduit depuis le 20.11.2026 (demande de Julien) à Home · Press // EPK · Booking ; Booking descend au bloc `#booking` de l'accueil (le bouton vers Zwicky est dans ce bloc).
- `site/press/index.html` : EPK public (bio, faits, téléchargements, discographie, contacts). Depuis le 20.12.2026 : chaque single montre son clip YouTube (Z19 Ap48Vq1q2V8, A02 tvCrLse6IT0), plus d'extraits de 60 s à côté des clips (demande de Julien) ; « Coverage » par single (Z19 : Groover radios/playlists et citations ; A02 : Journal du Jura, imprimé du 18.11.2026, sans lien en ligne) ; fact sheet Z19 (Google Doc public) dans les téléchargements.
- `site/press/z19-aec50db2/` : page presse **non répertoriée** de Z19 // DON'T PANIC (noindex, hors sitemap et navigation), même principe
  que celle d'A02, en FR, DE et EN (choix de langue à la racine). Générée par `tools/press-z19/build.py` à partir de
  `tools/press-z19/content.py` (textes FR/DE/EN, liens Drive ; les liens des Google Docs du communiqué vont dans `DOCS`) : texte du mail presse, bouton vers le MP3 sur Drive, Pre-save, annonce du clip
  (20.12.2026, 18 h), **communiqué complet dans la page**, fiche du single (ISRC CHA012600243, 3:44, plage 1 de l'album),
  téléchargements (dossier EPK, WAV, MP3, communiqué, pochette, photos 01-03, bio). Depuis le 09.12.2026 : version provisoire du clip intégrée (YouTube non répertorié, ID `VIDEO_ID` = pX2OHMzeDq8 dans
  `content.py`), légende « fait maison » ; depuis le 20.12.2026 : clip final Ap48Vq1q2V8, « version provisoire » retirée. ATTENTION : `content.py` est en retard sur les pages en ligne (textes corrigés à la main après coup) : ne pas relancer `build.py` sans comparer, sinon on réintroduit d'anciens textes.
- `site/press/a02-0b6f62f4/` : choix de langue ; `fr/` et `de/` = page presse **non répertoriée** en français et en allemand (exception à la règle « site en anglais », demandée par Julien le 06.11.2026 ; pages générées par un script, garder les deux versions identiques en contenu) (noindex, hors sitemap et navigation) envoyée aux médias pour A02 : reprend tout le contenu du mail presse : texte, bouton vers le titre complet sur Google Drive (l aperçu Drive intégré restait vide), clip YouTube intégré (youtube-nocookie, ID final tvCrLse6IT0 depuis le 06.11.2026), liens Drive (dossier EPK, WAV, MP3), communiqué, bio, fact sheet, pochette. Choix de Julien (06.11.2026) : les liens Drive sont acceptés ici bien que le dépôt soit public ; le MP3/WAV ne va jamais dans le dépôt lui-même. L'EPK public `/press/` ne pointe plus vers ce dossier non plus.
- `site/booking/{index,fr,de,en}` : page booking **publique** (depuis le 20.12.2026, demande de Julien), dans le menu (« Booking » → /booking/) et le sitemap.
  Générée par `python tools/booking/build.py public` : mêmes textes validés que la page non répertoriée, SANS le clip A10, SANS la section album
  (pochette, lecteur des 11 titres) et SANS le téléchargement de la pochette ; « clips de Z19 et d'A10 » devient « le clip de Z19 » (PUBLIC et BIOS_PUBLIC
  dans `content.py`). Médias partagés (photos, logos, stage plot) dans `site/booking/media/` ; les médias de l'album restent dans
  `site/booking/tc-4d81b7/media/`. Après toute modification de `content.py`, `tech.py` ou du stage plot : relancer les DEUX commandes
  (`build.py` puis `build.py public`). Les boutons Booking de l'accueil et de l'EPK mènent à /booking/.
- `site/booking/tc-4d81b7/` : page booking **non répertoriée** pour les programmateurs (noindex, hors sitemap et navigation, ne jamais
  la lier depuis une page publique), FR, DE et EN (choix de langue à la racine), demandée par Julien le 16.12.2026. Générée par
  `tools/booking/build.py` à partir de `tools/booking/content.py` : présentation, clips Z19 (YouTube, à passer à l'ID final après le
  20.12) et A02 intégrés, version provisoire du clip A10 // TRACED & REPLACED (YouTube non répertorié 8G1Rrra3Thw, inédit, titre complet affiché depuis le 16.12.2026 ;
  « light show » dans toutes les langues, concert de salon, pas exactement le matériel du live). Section album (16.12.2026) :
  maquette pochette + vinyle (`media/album_mockup.jpg`, face avant seule, sans texte ni repères d'impression ; crédit : Demian Conrad, Automatico Studio, Bienne) et lecteur intégré :
  liste des 11 titres par codes (titre seulement pour Z19 et A02), chaque clic charge le lecteur Drive (`drive.google.com/file/d/<id>/preview`)
  du MP3 correspondant. Les MP3 restent sur Drive (dossier partagé par lien, fichiers nommés par codes, tags ID3 nettoyés) : jamais dans ce dépôt.
  Lecture directe par `<audio>` depuis Drive impossible (testé). Pour un vrai lecteur maison, il faudrait servir les MP3 depuis R2 via le Worker. Infos live (light show, créneau), puis section **Technique** (liste « À fournir par le lieu » retirée le 16.12.2026 : Julien ne veut rien d'évident ni de non validé sur la page) (16.12.2026, `tools/booking/tech.py`, source : Google Doc
  « THE CLIVE - FICHE TECHNIQUE SON & LUMIÈRE 2027 (v1) » du 27.11.2026) : faits son / backline / lumière / brouillard / installation,
  liste « à fournir par le lieu », plan de scène redessiné en style plan technique (papier clair, trait noir, grille 1 m, hachures,
  cartouche ; l'ancien design faisait trop « IA » selon Julien ; textes agrandis pour rester lisibles à 720 px ; plus de miroir ni de pinspot,
  retirés du concept lumière le 16.12.2026 ; uplights au sol devant la toile, tournés vers elle (Julien, 16.12 : la fiche v1 qui les met derrière est fausse) ; rack X32 du groupe dessiné (in-ear, samples 16-17, DMX) ; plus de tubes LED (retirés le 16.12) ; Nuke entre les musiciens pour tirer vers le public ; praticable légendé ; « in-ear only » et « Indicative layout, adapted to each stage » en en-tête (+ phrase sous le plan sur la page) ; STAGE RIGHT/LEFT sans cour/jardin (plan en anglais) ; « 12 moving heads » ; prise S aux pédaliers basse et guitare ; appareils et cases aux vraies dimensions (feuille Drive « Light Show – Matériel setup B3 », onglet Transport et scène) : Nuke 42 × 17 cm sur Thon case 62 × 62 cm (Thomann), les 2 barres de 52 cm aux deux bouts du Flyht Pro 124 × 45 cm posé au sol derrière le praticable, washes au sol sans case ; hazer au sol derrière la batterie, à côté du case des barres, optionnel (Julien, 16.12) ; plus d'ampoules vintage sur le plan (16.12) ; contrôleur MIDI du batteur au-dessus de la caisse claire (batteur droitier, confirmé le 16.12) (déclenche morceaux, samples, lumière) ; praticable d'environ 3 × 2 m, 2 × 2 m possible, le case des barres reste au sol dans tous les cas ; code couleur : son bleu, lumière ambre, 230 V rouge, backline gris ; washes en vraie latérale (side) depuis le 16.12 : au sol en coulisse, à la hauteur du groupe, tirant à 90°, la face étant fournie par le lieu ; praticable à 1 m de la toile) Depuis le 16.12.2026, remplacé par un **stage plot & input list sur une page** (A4 paysage, bandeau noir avec le logo, orange réservé à la lumière du groupe, pastilles d'entrée, colonne Via « X32 split » / « direct », toile, uplights et hazer optionnels en pointillés, kit vu de dessus pour batteur droitier, rack X32 (env. 62 × 62 cm) sur le praticable à gauche du batteur avec le contrôleur MIDI posé dessus, pour les changements de plateau, kit décalé côté stage right (Julien, 16.12.2026), note SHOW CONTROL), généré par `tools/booking/stageplot.py` (SVG → PNG et PDF via
  rsvg-convert avec la police Jost) dans `media/TheClive_stage-plot-2027.*` ; sur la page : aperçu cliquable + bouton « Télécharger le stage plot (PDF) ». Lignes en direct sur la boîte de scène du lieu (pas dans le split de 16) : `DIRECT` = 2 kick out, 4 snare bottom, 5 hi-hat, 7 tom 2 (Julien, 16.12.2026), dans `tech.py`. Patch HTML de 20 lignes + talkback avec colonne Passage. Pas de numéro de téléphone ni de nom de technicien (dépôt public).
  Références,
  Ordre des clips : A10, Z19, A02. « Déjà sur scène » : plus de 100 concerts, listes Festivals et Salles (source : BOOKING/CAMPAGNE 2027/
  04_reseau-et-historique.md + ajouts de Julien du 16.12.2026 : Hacienda, La Coupole, Morgins, Les Hivernales, Champex-Lac, Magic Masses). Section « Pour votre communication » :
  photos presse 01-03 de Pierre Daendliker (tournage A02) en premier, logos officiels PNG/SVG (catalogue LOGO), aucun visuel Z19 (décision du 16.12.2026),
  pochette de l'album en JPG, mention « pour l'instant photos du tournage du premier clip, photos officielles de l'album et de la tournée bientôt disponibles »,
  listes de références suivies de « et bien d'autres » / « und viele mehr » / « and many more », médias partagés dans `site/booking/media/` (album : `site/booking/tc-4d81b7/media/`) ; bios courtes FR/DE/EN avec bouton Copier ; plus de lien vers le dossier EPK. Faits clés (16.12.2026) : formation 4 musiciens avec instruments + 1 technicien son (sans nom, sans « uniquement des compositions »), set flexible 30 à 75 min (60 en standard), disponibles dès mai 2027 sans limite de région. Contact booking. Pas de durée d'existence
  du groupe ni de titre d'album.
- `site/assets/style.css` : styles partagés (lien versionné `?v=N` dans les pages : incrémenter N à chaque changement du CSS, sinon les navigateurs gardent l'ancien), couleurs en variables CSS (`--void`, `--surface`, `--line`, `--ink`, `--muted`, `--accent` = rouge du clip A02 #990001 depuis le 06.11.2026, `--accent-hi` = rouge clair pour texte et contours sur fond noir).
- `site/assets/fonts/` : Jost 400/500/600 auto-hébergée (aucun appel à Google Fonts).
- `site/assets/lost-in-time-preview.mp3` : extrait de 60 s (3:00 à 4:00 du master, fondus). Le titre complet ne va jamais ici.
- `site/assets/dont-panic-preview.mp3` : extrait de 60 s de Z19 // DON'T PANIC (2:03.96 à 3:03.96 du master 44,1 kHz, début sur le refrain 2, fondu de sortie de 3,5 s). Titre annoncé par Julien le 20.11.2026, sortie le 18.12.2026.
- `site/press/index.html` depuis le 09.12.2026 : Z19 en premier (« New single · 18.12.2026 », pochette, extrait, Pre-save), A02 ensuite ;
  téléchargements Z19 (pochette ; WAV et MP3 cachés jusqu'au 18.12.2026 par `data-from`). Avant :
- `site/press/index.html` depuis le 20.11.2026 : une section par single (« Single · Out now » pour A02 avec Listen + clip, « Next single · 18.12.2026 » pour Z19 avec extrait seul et « More information soon »). Le script du lecteur gère plusieurs `.player` (un seul joue à la fois). Downloads en accès direct (choix de Julien du 20.11.2026 : « si c est sorti, on le met à dispo ») : titre complet WAV/MP3, pochette, communiqués EN/FR/DE, fact sheet, photos presse 01-03 (la 04 du Drive est un doublon exact de la pochette), bio, dossier EPK Drive. Plus de « request files ».
- Langues (depuis le 20.12.2026, demande de Julien) : l'anglais reste la source éditée à la main (`site/index.html`, `press/`, `privacy/`,
  `unsubscribe/`) ; les versions françaises et allemandes `site/fr/...` et `site/de/...` sont GÉNÉRÉES par `python tools/i18n/build.py`
  à partir des traductions de `tools/i18n/strings.py` (FR au vouvoiement, DE suisse sans ß, au Sie ; noms, titres, codes et citations
  de curateurs restent tels quels). Relancer le build après TOUTE modification d'une page anglaise : il échoue en listant les phrases
  sans traduction. Ne jamais éditer `site/fr/` ou `site/de/` à la main. Le build ajoute aussi, entre marqueurs `<!--i18n:...-->`,
  les liens hreflang, le sélecteur de langue du pied de page (choix mémorisé dans localStorage `tc-lang`) et, dans les pages
  anglaises seulement, la redirection automatique vers /fr/ ou /de/ (choix mémorisé, sinon 1re langue du navigateur).
  `assets/newsletter.js` affiche ses messages dans la langue de la page. La page booking publique a sa propre version de la
  même logique dans `tools/booking/build.py` (la racine /booking/ redirige vers /booking/<langue>/). Les pages non répertoriées
  (`press/a02-*`, `press/z19-*`, `a02/`, `z19/`, `lightshow/`) restent hors de ce système.
- `site/privacy/index.html` : déclaration de confidentialité (lien dans le pied de page de chaque page).
- Newsletter : formulaire dans le pied de page (`site/assets/newsletter.js`, styles `.nl` dans `style.css`),
  page `site/unsubscribe/`. Les inscriptions vont à `/api/*`, servi par un Worker Cloudflare (`worker/newsletter.js`,
  base D1, mise en place décrite dans `worker/README.md`). Aucun secret dans ce dépôt : la clé d'export `ADMIN_KEY`
  est stockée dans Cloudflare uniquement.
- `site/z19/` : page de sortie Z19 à un seul bouton (noindex, hors sitemap et navigation, hors i18n). L'affichage envoie `view`, le bouton appelle
  `/api/go/z19/spotify` (compté par le Worker) puis ouvre l'app Spotify (`spotify:` sur iOS, `intent://` sur Android), sinon la page web du titre.
- `site/a02/` : smart link de la sortie A02 (noindex, hors sitemap et navigation), page d'arrivée des pubs Meta depuis le
  14.11.2026. Depuis le 17.11.2026 : clip YouTube intégré en haut (youtube-nocookie), plus de pochette (elle
  repoussait les boutons sous le bas de l'écran sur mobile) ; lancer le clip = action `play` (+ `Lead` Meta). Boutons vers `/api/go/a02/<plateforme>` (Worker : compte dans la table D1 `link_events`, envoie
  `ViewContent` et `Lead` à Meta par la Conversions API côté serveur, puis redirige). Aucun cookie ni pixel dans le
  navigateur : ne pas ajouter de pixel Meta. Liens par sortie dans `GO_LINKS` (`worker/newsletter.js`). Voir `worker/README.md`.
- `site/lightshow/` : page **non répertoriée** (noindex, absente du sitemap et de la navigation) pour relire et commenter
  les plans lumière du live, en français, réservée au groupe. Moteur repris du visualiseur du « Light Show State Packet ».
  Rendu = rig v0.3 (27.10.2026) : 2 monolithes noirs, 2 Astera Titan Tube de 16 pixels en // à 70° par monolithe
  (chaque côté du plan, 32 valeurs, s'affiche sur les 2 tubes de son monolithe), strobe dans la grosse caisse
  transparente (notes 50, 51, 87, inchangées). Pas de Spectra : retiré du plan, et des simulations le 06.11.2026
  (note 144 supprimée). Aucune atténuation : les flashs saturent l'image comme sur scène.
  Rig B3 (31.10.2026, tous les morceaux depuis le 06.11.2026) : un morceau de songs.json avec `"rig": "b3"` est dessiné par `drawB3()` (pas de monolithes :
  Cameo OTOS LC12 derrière la batterie, avec tilt et zoom par tête, bande FX de 24 pixels et strobe ; 2 BeamZ Pro Nuke4
  sur flight cases d'environ 1 m, face au public (tilt du ciel au public), avec 21 faisceaux en 7 colonnes, frost et
  plaque strobe à points, mode strobe seul (173) ; miroir sur pied ; pas de projecteurs de face depuis le 06.11.2026 : le lieu fournit la lumière de face. Depuis le
  07.11.2026 : toile de fond gris clair 4,5 × 3,5 m sur pipe & drape (3 montants), éclairée par 2 uplights au sol dans
  la couleur du look (colonne gauche = uplight gauche, couleur en bas, noir en haut) ; 2 washes latéraux au sol aux
  extrémités, vers le groupe : doux dans la couleur du look par défaut, réglés par les notes 141-143 (LATERAUX_OFF /
  DOUX / PLEINS, groupe `face`), envoyées par tous les plans depuis le 07.11.2026 (Z19 v6, A09 v5, Z14b v4, Z15 v6, S01 v5,
  A01 v5, A10 v3, JAS01 v4, Z08b v3, Z02 v3, A02 v4) ; éteints, ils laissent le groupe en silhouette devant la toile ;
  un look noir éteint aussi la toile et les washes ; les 2 tubes Ape Labs sont verticaux sur les montants
  extérieurs de la toile (pixel 0 en bas)). Les looks donnent seulement les couleurs, tout le reste vient des
  notes du canal 2 (128-177, groupes dans `LAYER`). Depuis le 06.11.2026 les 11 morceaux sont en B3 et monochromes
  (une teinte + blanc par morceau) ; l'entrée de test `a02-b3` est supprimée, Lost in Time = `a02` v3.
  Rig du clip (22.11.2026) : un morceau avec `"rig": "b3-clip"` est dessiné par `drawClip()` : la pièce de tournage
  vue par la caméra principale (mur blanc en crépi, plafond bas à poutres, parquet), mêmes notes et mêmes couches que
  B3, 2 barres de 6 têtes au lieu d'une de 12, pas de Nuke 2 (leurs notes ne dessinent rien), mur éclairé par les
  2 uplights, washes latéraux, miroir suspendu. Dans ce rig, les flashes 51, 87 et 162 sont mis en forme pour la
  caméra (pleins 100 ms, puis noir en 80 ms). Entrée `a10-clip`, à côté du plan de scène `a10`.
  Depuis le moteur v=42 : barres à ±0,5 m du centre ; dans ce rig les 6 têtes d'une barre partagent un seul tilt
  (`clipTilt` : houle et vague passent d'une barre à l'autre, ciseaux = barres opposées, tour = l'une puis l'autre),
  pour que les taches au plafond restent en rangée ; la légende de ce rig ne montre aucune note Nuke. Nouvel état
  178 (C2 50) `ORANGE_FIXE`, orange profond fixe sans pulsation, utilisable dans tous les rigs.
  Depuis v=43 : les deux barres sont posées côte à côte sur un flight case derrière la batterie (`RCASE`, centres à
  ±0,30 m, relevées de 35 cm). Nouvelle note tenue 179 (C2 51) `FLASH_TENU` : coup total puis lumière qui glisse
  vers le bas et refroidit (blanc, or, orange) pendant toute la durée de la note, noir net à la fin ; pour un accent
  suivi d'une note qui dure (descente de basse, note finale).
  Depuis v=44 : note tenue 180 (C2 52) `CHASE_DOUCE`, une tête en avant par double croche, en aller-retour sur
  les 12 têtes, dans la couleur du look et à faible niveau (les autres têtes gardent le leur) : pour un couplet bas.
  Depuis v=47 : dans le rig du clip, les washes latéraux (141-143) sont la lumière des visages, toujours en blanc
  chaud quelle que soit la couleur du look ; leur niveau suit toujours celui de leur colonne (look noir = noir).
  Le dépôt ne contient que le moteur (`lightshow.js`, `lightshow.css`) : titres, cues et MP3 sont dans le bucket R2
  `the-clive-lightshow` (fichier `songs.json` + MP3), servis par le Worker derrière le mot de passe `LIGHTSHOW_PASSWORD`.
  Les commentaires sont dans la table D1 `lightshow_comments`. Tout l'album est dans R2 ; les morceaux sans plan
  lumière servent à noter des idées. Donner un plan à un morceau = mettre à jour `songs.json` dans R2 (pas de push).
  Voir `worker/README.md`.
  Depuis le Mac de Julien, Claude publie seul : push GitHub (token dans le trousseau, git lancé hors sandbox) et envoi
  de `songs.json` sur R2 par l'API Cloudflare (token dans le trousseau, service `cloudflare-r2-lightshow`).
  Depuis le PC Windows (clone `C:\Users\julie\Desktop\VSCODE\the-clive-site`), pareil : git pousse directement, le token
  R2 est dans le Gestionnaire d'identification Windows (`keyring`). Détails : README des outils, section Environnement.
  Nouveau plan lumière : suivre `LIGHT SHOW/OUTILS/README.md` dans le Drive (boîte à outils Python, analyses des 11
  morceaux déjà faites dans `LIGHT SHOW/ANALYSE`). Notes MIDI et cues : « The Clive Light Show – State Packet »
  (doc Claude, copie .docx dans le dossier Drive LIGHT SHOW). Les morceaux peuvent changer de tempo : champ `tm` de
  songs.json. Toujours `git pull` avant de toucher au moteur, et pousser le moteur avant d'envoyer un songs.json
  qui utilise de nouvelles notes. Une nouvelle note d'état ne doit jamais trahir un titre non annoncé (69 = DALLE_NOIRE).

## Faits validés (octobre 2026)
- Single A02 // LOST IN TIME : vendredi 13.11.2026, 4:08, Zwicky Records, distribution Irascible.
- Pre-save : https://lnk.site/the-clive-a02-lost-in-time
- Single Z19 // DON'T PANIC : vendredi 18.12.2026, 3:44, ISRC CHA012600243, clip le dimanche 20.12.2026 à 18 h (fait maison,
  fond vert). Pre-save : https://lnk.site/the-clive-z19-dont-panic. Pochette : l'éclipse (`Z19_pochette.png` du Drive), pas la boule de Noël.
- Image de partage : `assets/og.jpg` = Z19 depuis le 09.12.2026 ; le smart link `/a02/` garde `assets/og-a02.jpg`.
- Clip : Pierre Daendliker, col du Sanetsch, prêt une semaine avant la sortie.
- Discographie (source Apple Music) : Stray Hares Run Out Of Mojo et Two Wrongs Don't Make A Clive 2016,
  Spinning Minds et Washed Out 2019, A Blessing In This Clive 10.01.2020, Turn It Up et Renegades 2023.
- Contacts : presse contact@the-clive.com ; booking Zwicky Records, booking@zwickyrecords.com (ne plus citer de nom de personne : décision de Julien, 20.11.2026)
  (depuis le 20.12.2026, le menu et les boutons Booking mènent à la page publique /booking/ ; avant : https://www.zwickyrecords.com/booking).
- EPK public (Drive) : https://drive.google.com/drive/folders/19b0hrpm29Hma1S8oz8RO3ntGw73y_liC
- Titre de l'album : ne pas le publier tant que le groupe ne l'a pas annoncé.

## À faire après le 13.11.2026
- Remplacer le lecteur d'extrait de `press/` par le lecteur Spotify du single.
- Fait le 13.11.2026 : boutons Pre-save devenus Listen (même lien lnk.site), clip officiel lié sur l'accueil et l'EPK
  (chaîne The Clive, https://www.youtube.com/watch?v=tvCrLse6IT0, en ligne à 18 h). Depuis le 13.11.2026, à la demande de Julien, le clip est aussi
  intégré sur l'accueil (iframe youtube-nocookie, section Videos, styles `.video` dans le `<style>` de la page) ;
  la page Privacy le mentionne.
- Ajouter la photo presse de face et le logo quand ils existent.

- Sélecteur de langue (20.12.2026, demande de Julien) : un seul, identique sur toutes les pages, dans l'en-tête après le menu (EN · FR · DE), code unique dans `tools/i18n/switch.py` (appelé par tools/i18n/build.py, tools/booking/build.py et tools/press-z19/build.py ; inséré à la main une fois dans les pages presse a02). Plus de sélecteur dans le pied de page ni dans le contenu. CSS `.lsw` dans style.css (v=8).
