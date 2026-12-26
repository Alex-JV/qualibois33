# Site Qualibois 33 — refonte

- `docs/releve-sites-2026-10-25.md` : relevé complet du site actuel (qualibois33.com) et du site modèle (charpente-mathieu.fr), avec la liste des informations à demander au cousin.
- `site/` : le site statique (HTML, CSS, JS, images). Pour le voir : ouvrir `site/index.html` dans un navigateur, ou lancer `python3 -m http.server 8765 --directory site` puis aller sur http://127.0.0.1:8765/.
- `site/img/` : photos reprises du site actuel (compressées) et logo. Les originaux en pleine résolution sont à demander.
- `tools/pages_data.py` : textes de chaque page métier ; `tools/build-pages.py` : génère les 7 pages métier et la page Réalisations dans `site/` à partir d'un gabarit commun (à relancer après toute modification des textes : `cd tools && python3 build-pages.py`).
- `tools/build-artifact.py` : génère `dist-artifact/index.html`, version de la page d'accueil pour l'aperçu partageable sur claude.ai (sans doctype ni balises head/body, car la plateforme ajoute les siennes).
- `dist-artifact/` : fichier généré, ne pas modifier à la main.

État : maquette v1.1 (accueil + 7 pages métier : Charpente, Couverture, Zinguerie, Ossature bois, Aménagement extérieur, Avant-toit, Gouttière aluminium). Textes, chiffres et photos provisoires, à valider avec Qualibois 33.

## Mise en ligne de la maquette (GitHub Pages)

Dépôt : https://github.com/Alex-JV/qualibois33 (compte Alex-JV, clé SSH `github.com-JV`).
Lien public : https://qualibois33.com/ (l'adresse https://alex-jv.github.io/qualibois33/ y renvoie).

Chaque `git push` sur `main` republie le dossier `site/` via `.github/workflows/pages.yml`
(une minute environ).

## Démo « charpente pièce par pièce » (retirée le 26/12/2026)

L'animation de charpente en vue éclatée qui s'assemble au défilement (`demo-charpente.html`,
`css/charpente-eclatee.css`, `js/charpente-eclatee.js`) a été retirée du site : pas souhaitée pour le moment.
Elle se retrouve dans l'historique git (dernier commit qui la contient : `8ef7f66`).

## Prévisualisation locale (06/11/2026)

`python3 tools/serveur-local.py` sert `site/` sur http://127.0.0.1:8765/ sans cache navigateur
(chaque rechargement montre la dernière version). On itère en local, on ne pousse sur GitHub
que pour montrer une version au cousin.

## Page Réalisations (refaite le 18/12/2026 avec les vrais chantiers)

Les photos viennent de Yoan (WhatsApp, novembre 2026) ; titres et classement par métier validés par lui
sur un PDF le 17/12/2026. Originaux rangés par chantier dans `photos/chantiers-yoan/` (non versionné).

- `tools/realisations_data.py` : les 35 chantiers (métier, titre, photos gardées, la première sert de
  couverture), les 6 vignettes de l'accueil (`ACCUEIL`) et les 4 photos de chaque page métier (`GALERIES`).
- `tools/photos-chantiers.py` : fabrique les versions web dans `site/img/chantiers/` (grande 1280 px pour
  la visionneuse, petite 640 px pour les vignettes) et supprime celles qui ne sont plus dans la sélection.
  `uv run -q --no-project --with pillow python tools/photos-chantiers.py`
- `tools/build-pages.py` : génère `site/realisations.html` (une section par métier, une carte par chantier
  avec 3 photos visibles et « +N »), les galeries des pages métier, et réécrit dans `site/index.html` le
  bloc compris entre les repères `vignettes-chantiers:debut` / `:fin` (le reste de l'accueil est écrit à la main).
- `site/js/realisations.js` : visionneuse plein écran (flèches, clavier, balayage au doigt).

Pour changer une photo ou un titre : modifier `realisations_data.py`, relancer `photos-chantiers.py`
puis `build-pages.py`. Liens directs : `realisations.html#<id du chantier>` et `realisations.html#m-<métier>`.

## Formulaire de devis, mentions légales, icône (26/12/2026)

- Formulaire de l'accueil (`site/js/main.js`) : envoi par email à qualibois33@gmail.com via Web3Forms
  (`https://api.web3forms.com/submit`, JSON, clé d'accès publique dans le script), sans serveur. Offre gratuite :
  250 demandes par mois. Le compte Web3Forms est celui de qualibois33@gmail.com (réglages ; durée de conservation réglée sur un an le 26/12/2026).
  FormSubmit, essayé d'abord, a été abandonné : réponses de 6 à 25 secondes. Champ piège `site_web` contre les robots.
- `site/mentions-legales.html` (mentions légales + politique de confidentialité, ancre `#confidentialite`) :
  texte dans `LEGAL_CORPS` de `tools/build-pages.py`. Pas de médiateur de la consommation indiqué (Yoan n'en a pas).
- Logo : fichiers d'origine du graphiste (reçus le 26/12/2026) dans `photos/logo-original/` (non versionné).
  `site/img/logo-qualibois33.png` (logo horizontal de l'en-tête, fond transparent) et les icônes
  `site/favicon.ico`, `favicon.png`, `apple-touch-icon.png` en sont tirés. `sitemap.xml` et `robots.txt`
  générés par `build-pages.py` pour le domaine définitif.
- `MAQUETTE = True` dans `build-pages.py` : bandeau « Maquette v1 » et balise `noindex` sur les pages générées.
  Le jour de la bascule de qualibois33.com : passer à `False`, régénérer, et retirer à la main les mêmes
  éléments de `site/index.html` (bandeau, `noindex`, « Maquette v1 » du pied de page).

## Bascule vers qualibois33.com (26/12/2026)

- `MAQUETTE = False` dans `tools/build-pages.py` ; bandeau « Maquette », `noindex` et mention du pied de page
  retirés aussi de `site/index.html` (écrit à la main).
- Anciennes adresses du site WordPress (`/charpente/`, `/contact-2/`, `/politique-de-confidentialite/`…) : une petite
  page de renvoi par adresse, générée depuis `REDIRECTIONS` (GitHub Pages ne sait pas rediriger). `site/404.html`
  est la page servie pour toute adresse inconnue (liens ancrés à la racine du domaine).
- Domaine : réglé dans GitHub (Settings → Pages → Custom domain) et dans la zone DNS chez LWS
  (4 enregistrements A de GitHub Pages sur la racine, pas de AAAA, `www` en CNAME vers `alex-jv.github.io`).
  Les enregistrements mail (MX, SPF, DMARC, `mail`) ne sont pas modifiés.
- Certificat https : GitHub l'a délivré à 19h42 seulement, à la troisième demande. Les deux premières (domaine
  retiré puis remis aussitôt) sont restées bloquées une heure chacune à l'état `authorization_created` ; la
  troisième, avec cinq minutes d'attente entre le retrait et la remise, a abouti en neuf minutes.
  « Enforce HTTPS » activé dans la foulée ; GitHub renouvelle le certificat tout seul.
