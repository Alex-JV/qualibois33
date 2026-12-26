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
Lien public : https://alex-jv.github.io/qualibois33/

Chaque `git push` sur `main` republie le dossier `site/` via `.github/workflows/pages.yml`
(une minute environ). Les pages portent une balise `noindex` tant que c'est une maquette.

## Démo : charpente qui s'assemble au défilement (29/10/2026)

`site/demo-charpente.html` est une copie de l'accueil avec une section « Une charpente traditionnelle,
pièce par pièce » insérée après la présentation : une vue éclatée isométrique (2 fermes, 5 pannes,
24 chevrons) dessinée en SVG par `site/js/charpente-eclatee.js`, qui s'assemble au fil du défilement
(section collante de 340vh, cinq étapes commentées). Styles dans `site/css/charpente-eclatee.css`.
Aucune dépendance, ~8 Ko. Respecte `prefers-reduced-motion` (vue assemblée fixe). La page n'est pas
reliée au menu. Pour l'intégrer à l'accueil : copier la section et les deux balises link/script
dans `index.html`, puis supprimer la démo.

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

- Formulaire de l'accueil (`site/js/main.js`) : envoi par email à qualibois33@gmail.com via FormSubmit
  (`https://formsubmit.co/ajax/<adresse>`), sans serveur. Le tout premier envoi déclenche un mail d'activation
  à valider une fois par Yoan ; tant que ce n'est pas fait, le visiteur voit le message d'échec avec le
  téléphone et l'email. Champ piège `site_web` contre les robots.
- `site/mentions-legales.html` (mentions légales + politique de confidentialité, ancre `#confidentialite`) :
  texte dans `LEGAL_CORPS` de `tools/build-pages.py`. Pas de médiateur de la consommation indiqué (Yoan n'en a pas).
- `site/favicon.ico`, `favicon.png`, `apple-touch-icon.png` : tirés du logo. `sitemap.xml` et `robots.txt`
  générés par `build-pages.py` pour le domaine définitif.
- `MAQUETTE = True` dans `build-pages.py` : bandeau « Maquette v1 » et balise `noindex` sur les pages générées.
  Le jour de la bascule de qualibois33.com : passer à `False`, régénérer, et retirer à la main les mêmes
  éléments de `site/index.html` (bandeau, `noindex`, « Maquette v1 » du pied de page).
- `site/demo-charpente.html` est une ancienne copie de l'accueil (vignettes et liens périmés) : à intégrer
  à l'accueil ou à supprimer avant la bascule.
