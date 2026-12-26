# -*- coding: utf-8 -*-
"""Génère les pages métier du site à partir d'un même gabarit (en-tête, menu, pied de page identiques).
Usage : python3 tools/build-pages.py  →  écrit site/<page>.html pour chaque entrée de PAGES."""
import pathlib, html, re

SITE = pathlib.Path(__file__).resolve().parent.parent / 'site'

# True remet le bandeau « Maquette » et la balise noindex sur les pages générées (index.html est écrit à la main).
# Passé à False le 26/12/2026, jour de la bascule de qualibois33.com vers ce site.
MAQUETTE = False
NOINDEX = '<meta name="robots" content="noindex, nofollow">\n' if MAQUETTE else ''
RUBAN = '<div class="ruban"><strong>Maquette v1</strong> · textes, chiffres et photos provisoires, à valider avec Qualibois 33</div>\n' if MAQUETTE else ''
DOMAINE = 'https://qualibois33.com/'

NAV = [
    ('index.html', 'Accueil'),
    ('charpente.html', 'Charpente'), ('couverture.html', 'Couverture'), ('zinguerie.html', 'Zinguerie'),
    ('ossature-bois.html', 'Ossature bois'), ('amenagement-exterieur.html', 'Aménagement extérieur'),
    ('avant-toit.html', 'Avant-toit'), ('gouttiere-aluminium.html', 'Gouttière alu'),
    ('realisations.html', 'Réalisations'), ('index.html#equipe', "L'équipe"), ('index.html#contact', 'Contact'),
]

# Cartes « autres métiers » (image, titre, phrase)
CARTES = {
    'charpente': ('charpente-carport.jpg', 'Charpente', 'Charpentes traditionnelles et industrielles, en neuf comme en rénovation.'),
    'couverture': ('couverture-fenetre-toit.jpg', 'Couverture', 'Tuiles, toitures plates EPDM, isolation et fenêtres de toit.'),
    'zinguerie': ('zinguerie-cheneau-zinc.jpg', 'Zinguerie', 'Gouttières, abergements et soudure zinc.'),
    'ossature-bois': ('amenagement-pool-house.jpg', 'Ossature bois', 'Maisons à ossature bois, extensions, abris et pool houses.'),
    'amenagement-exterieur': ('amenagement-terrasse.jpg', 'Aménagement extérieur', 'Terrasses, pergolas, cabanons et locaux techniques en bois.'),
    'avant-toit': ('gouttiere-03.jpg', 'Avant-toit', 'Lambris PVC ou bois, bandeaux bois, PVC ou alu.'),
    'gouttiere-aluminium': ('gouttiere-camion-atelier-1030.jpg', 'Gouttière aluminium', 'Profilée sur place, plusieurs coloris.'),
}

SPRITE = '''<svg hidden aria-hidden="true" xmlns="http://www.w3.org/2000/svg">
  <symbol id="i-tel" viewBox="0 0 24 24"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.6a2 2 0 0 1-.5 2.1L8 9.7a16 16 0 0 0 6.3 6.3l1.3-1.3a2 2 0 0 1 2.1-.5c.8.3 1.7.6 2.6.7a2 2 0 0 1 1.7 2z"/></symbol>
  <symbol id="i-mail" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></symbol>
  <symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 22s7-7.1 7-12a7 7 0 1 0-14 0c0 4.9 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></symbol>
  <symbol id="i-horloge" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></symbol>
  <symbol id="i-instagram" viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></symbol>
  <symbol id="i-check" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/></symbol>
  <symbol id="i-fleche" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
  <symbol id="i-devis" viewBox="0 0 24 24"><path d="M6 2h8l6 6v14H6z"/><path d="M14 2v6h6M9 13h6M9 17h6"/></symbol>
</svg>'''

def e(s):
    return html.escape(s, quote=True)

def head(p):
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{NOINDEX}<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['description'])}">
<link rel="canonical" href="https://qualibois33.com/{p['slug']}.html">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" href="favicon.png" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:title" content="{e(p['title'])}">
<meta property="og:description" content="{e(p['sous'])}">
<meta property="og:image" content="https://qualibois33.com/img/{p['hero']}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Source+Sans+3:ital,wght@0,400;0,600;1,400&display=swap">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
'''

def header(p):
    items = ''
    for h, t in NAV:
        cur = ' aria-current="page"' if h == p['slug'] + '.html' else ''
        items += f'\n    <li><a href="{h}"{cur}>{e(t)}</a></li>'
    return f'''{SPRITE}

<a class="skip" href="#contenu">Aller au contenu</a>
{RUBAN}
<header class="entete">
  <div class="container">
    <a class="logo" href="index.html" aria-label="Qualibois 33, accueil"><img src="img/logo-qualibois33.png" alt="Qualibois 33, charpente et couverture" width="300" height="76"></a>
    <div class="actions">
      <a class="insta" href="https://www.instagram.com/qualibois_33/" target="_blank" rel="noopener" aria-label="Qualibois 33 sur Instagram"><svg class="ico"><use href="#i-instagram"/></svg></a>
      <a class="tel" href="tel:+33666713607"><svg class="ico"><use href="#i-tel"/></svg>06 66 71 36 07</a>
      <a class="btn btn-plein" href="index.html#contact"><svg class="ico"><use href="#i-devis"/></svg>Devis gratuit</a>
      <button class="burger" type="button" aria-expanded="false" aria-controls="menu"><span></span>Menu</button>
    </div>
  </div>
</header>

<nav class="nav" id="menu" aria-label="Nos métiers">
  <button class="fermer" type="button">Fermer</button>
  <ul>{items}
    <li class="nav-insta"><a href="https://www.instagram.com/qualibois_33/" target="_blank" rel="noopener"><svg class="ico"><use href="#i-instagram"/></svg>Instagram</a></li>
  </ul>
</nav>

<main id="contenu">
'''

def hero(p):
    if p.get('hero_portrait'):
        img = (f'<img class="fond flou" src="img/{p["hero"]}" alt="" fetchpriority="high">'
               f'<img class="portrait-net" src="img/{p["hero"]}" alt="">')
    elif p.get('hero_mobile'):
        img = f'<picture><source media="(max-width: 1023px)" srcset="img/{p["hero_mobile"]}"><img class="fond" src="img/{p["hero"]}" alt="" fetchpriority="high"></picture>'
    else:
        img = f'<img class="fond" src="img/{p["hero"]}" alt="" fetchpriority="high">'
    # Le téléphone et le devis sont déjà dans l'en-tête : la photo ne porte que le lien vers les chantiers
    # du métier, plus le devis sur téléphone, où le bouton de l'en-tête est masqué.
    metiers = {m[0] for m in METIERS}
    chantiers_lien = (f'\n      <a class="btn btn-plein" href="realisations.html#m-{p["slug"]}">Voir nos réalisations</a>'
                      if p['slug'] in metiers else '')
    return f'''
<section class="hero hero-page{' hero-portrait' if p.get('hero_portrait') else ''}" aria-labelledby="titre-page">
  {img}
  <div class="container">
    <nav class="fil" aria-label="Fil d'Ariane"><a href="index.html">Accueil</a><span aria-hidden="true">›</span><span>{e(p['h1'])}</span></nav>
    <p class="kicker">{e(p['kicker'])}</p>
    <h1 id="titre-page">{e(p['h1'])}</h1>
    <p class="sous">{e(p['sous'])}</p>
    <div class="actions">{chantiers_lien}
      <a class="btn btn-contour mobile-seul" href="index.html#contact">Demander un devis gratuit</a>
    </div>
  </div>
</section>
'''

def intro(p):
    paras = ''.join(f'\n      <p>{e(x)}</p>' for x in p['intro_p'])
    coches = ''.join(f'\n        <li><svg class="ico"><use href="#i-check"/></svg>{e(x)}</li>' for x in p['coches'])
    note = f'\n      <p class="note-provisoire">{e(p["note"])}</p>' if p.get('note') else ''
    return f'''
<section class="section">
  <div class="container deux-colonnes">
    <div class="texte">
      <p class="kicker">Notre savoir-faire</p>
      <h2 class="titre">{e(p['intro_h2'])}</h2>{paras}
      <ul class="liste-coches">{coches}
      </ul>{note}
    </div>
    <div class="photo"><img src="img/{p['intro_img'][0]}" alt="{e(p['intro_img'][1])}" loading="lazy"></div>
  </div>
</section>
'''

def colonnes(p):
    cols = ''.join(f'''
      <div class="colonne">
        <h3>{e(t)}</h3>
        <p>{e(x)}</p>
      </div>''' for t, x in p['colonnes'])
    return f'''
<section class="section sable">
  <div class="container">
    <div class="entete-section">
      <p class="kicker">Nos prestations</p>
      <h2 class="titre">{e(p['colonnes_h2'])}</h2>
    </div>
    <div class="colonnes">{cols}
    </div>
  </div>
</section>
'''

def etapes(p):
    if not p.get('etapes'):
        return ''
    items = ''.join(f'\n      <div class="etape"><h3>{e(t)}</h3><p>{e(x)}</p></div>' for t, x in p['etapes'])
    return f'''
<section class="section">
  <div class="container">
    <div class="entete-section">
      <p class="kicker">Comment ça se passe</p>
      <h2 class="titre">{e(p['etapes_h2'])}</h2>
    </div>
    <div class="etapes">{items}
    </div>
  </div>
</section>
'''

def vignette(chantier_id, photo, legende, sous):
    """Vignette cliquable vers un chantier de la page Réalisations (accueil et pages métier)."""
    c = PAR_ID[chantier_id]
    return (f'<a class="lien-chantier" href="realisations.html#{chantier_id}"><figure>'
            f'<img src="{fichier(chantier_id, photo, petite=True)}" alt="{e(c["titre"])}" loading="lazy">'
            f'<figcaption><strong>{e(legende)}</strong>{e(sous)}<span class="voir">· Voir le chantier</span></figcaption></figure></a>')

def galerie(p):
    figs = ''.join('\n      ' + vignette(i, photo, legende, 'Gironde') for i, photo, legende in GALERIES[p['slug']])
    return f'''
<section class="section sable">
  <div class="container">
    <div class="entete-section">
      <p class="kicker">Réalisations</p>
      <h2 class="titre">{e(p['galerie_h2'])}</h2>
    </div>
    <div class="galerie quatre">{figs}
    </div>
    <div class="centre-bouton"><a class="btn btn-plein" href="realisations.html#m-{p['slug']}">Voir tous nos chantiers</a></div>
  </div>
</section>
'''

def autres(p):
    cards = ''
    for slug in p['autres']:
        img, titre, phrase = CARTES[slug]
        cards += f'''
      <article class="carte"><div class="visuel"><img src="img/{img}" alt="" loading="lazy"></div><div class="corps"><h3><a href="{slug}.html">{e(titre)}</a></h3><p>{e(phrase)}</p><a class="lien" href="{slug}.html">En savoir plus <svg class="ico"><use href="#i-fleche"/></svg></a></div></article>'''
    return f'''
<section class="section">
  <div class="container">
    <div class="entete-section">
      <p class="kicker">Nos autres métiers</p>
      <h2 class="titre">Toute la toiture par une seule équipe</h2>
    </div>
    <div class="cartes compactes">{cards}
    </div>
  </div>
</section>
'''

def cta(p):
    return f'''
<section class="cta">
  <div class="container">
    <div>
      <h2>{e(p['cta'])}</h2>
      <p>Visite sur place, conseils et devis détaillé, sans engagement.</p>
    </div>
    <a class="btn btn-blanc" href="index.html#contact">Demander un devis</a>
  </div>
</section>

</main>
'''

FOOTER = '''
<footer class="footer">
  <div class="container haut">
    <div>
      <div class="chip"><img src="img/logo-qualibois33.png" alt="Qualibois 33" width="300" height="76"></div>
      <p>Entreprise artisanale de charpente, couverture, zinguerie et construction bois à Cestas, en Gironde. Intervention chez les particuliers, en neuf et en rénovation.</p>
    </div>
    <div>
      <h3>Nos métiers</h3>
      <ul>
        <li><a href="charpente.html">Charpente</a></li><li><a href="couverture.html">Couverture</a></li><li><a href="zinguerie.html">Zinguerie</a></li><li><a href="ossature-bois.html">Ossature bois</a></li><li><a href="amenagement-exterieur.html">Aménagement extérieur</a></li><li><a href="avant-toit.html">Avant-toit</a></li><li><a href="gouttiere-aluminium.html">Gouttière aluminium</a></li>
      </ul>
    </div>
    <div>
      <h3>L'entreprise</h3>
      <ul>
        <li><a href="index.html#entreprise">Qui sommes-nous</a></li><li><a href="realisations.html">Réalisations</a></li><li><a href="index.html#equipe">L'équipe</a></li><li><a href="index.html#zone">Zone d'intervention</a></li><li><a href="index.html#contact">Contact et devis</a></li><li><a href="mentions-legales.html">Mentions légales</a></li><li><a href="mentions-legales.html#confidentialite">Politique de confidentialité</a></li>
      </ul>
    </div>
    <div>
      <h3>Contact</h3>
      <ul>
        <li class="bloc"><svg class="ico"><use href="#i-pin"/></svg><span>1 chemin des Tenques<br>33610 Cestas</span></li>
        <li class="bloc"><svg class="ico"><use href="#i-tel"/></svg><a href="tel:+33666713607">06 66 71 36 07</a></li>
        <li class="bloc"><svg class="ico"><use href="#i-mail"/></svg><a href="mailto:qualibois33@gmail.com">qualibois33@gmail.com</a></li>
        <li class="bloc"><svg class="ico"><use href="#i-horloge"/></svg><span>Lundi au samedi, 8h à 18h</span></li>
        <li class="bloc"><svg class="ico"><use href="#i-instagram"/></svg><a href="https://www.instagram.com/qualibois_33/" target="_blank" rel="noopener">@qualibois_33</a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bas">
    <div class="container">
      <span>© <span data-annee>2026</span> Qualibois 33 · SARL au capital de 2 000 € · SIREN 910 187 566</span>
      <span>MENTION_MAQUETTE<a href="mentions-legales.html">Mentions légales</a> · <a href="mentions-legales.html#confidentialite">Confidentialité</a></span>
    </div>
  </div>
</footer>

<script src="js/main.js?v=3"></script>
</body>
</html>
'''

FOOTER = FOOTER.replace('MENTION_MAQUETTE', 'Maquette v1 · ' if MAQUETTE else '')

def build(p):
    return head(p) + header(p) + hero(p) + intro(p) + colonnes(p) + etapes(p) + galerie(p) + cta(p) + FOOTER

from pages_data import PAGES
from realisations_data import CHANTIERS, METIERS, ACCUEIL, GALERIES, PAR_ID, fichier

REALISATIONS = {
    'slug': 'realisations',
    'title': "Réalisations : nos chantiers en Gironde · Qualibois 33",
    'description': "Charpentes, toitures, zinguerie, gouttières aluminium, ossature bois et terrasses : découvrez les chantiers réalisés par Qualibois 33 en Gironde.",
    'hero': 'hero-charpente-1500.jpg', 'hero_mobile': 'hero-charpente.jpg',
    'kicker': "Nos chantiers en Gironde", 'h1': "Réalisations",
    'sous': "Un aperçu de nos chantiers chez des particuliers de Gironde, en neuf comme en rénovation.",
    'cta': "Un projet similaire ?",
}

VISIBLES = 3  # photos affichées par chantier ; les autres s'ouvrent dans la visionneuse

def pluriel(n, mot):
    return f"{n} {mot}{'s' if n > 1 else ''}"

def carte_chantier(c):
    n = len(c['photos'])
    liens = ''
    for k, photo in enumerate(c['photos']):
        grande = fichier(c['id'], photo)
        if k < VISIBLES:
            reste = f'<span class="plus" aria-hidden="true">+{n - VISIBLES}</span>' if k == VISIBLES - 1 and n > VISIBLES else ''
            liens += (f'\n        <a class="agrandir" href="{grande}" aria-label="Agrandir la photo {k + 1} sur {n}">'
                      f'<img src="{fichier(c["id"], photo, petite=True)}" alt="{e(c["titre"])}, photo {k + 1}" loading="lazy">{reste}</a>')
        else:
            liens += f'\n        <a class="agrandir" href="{grande}" hidden></a>'
    return f'''
      <article class="chantier" id="{c['id']}">
        <div class="chantier-photos" data-titre="{e(c['titre'])}">{liens}
        </div>
        <h3>{e(c['titre'])}</h3>
        <p class="chantier-meta">{pluriel(n, 'photo')}</p>
      </article>'''

def sommaire():
    liens = ''.join(
        f'\n      <a href="#m-{slug}">{e(nom)} <span>{sum(c["metier"] == slug for c in CHANTIERS)}</span></a>'
        for slug, nom, _ in METIERS)
    return f'''
<nav class="sommaire-metiers" aria-label="Chantiers par métier">
  <div class="container">{liens}
  </div>
</nav>
'''

def chantiers():
    blocs = ''
    for i, (slug, nom, page) in enumerate(METIERS):
        liste = [c for c in CHANTIERS if c['metier'] == slug]
        cartes = ''.join(carte_chantier(c) for c in liste)
        fond = ' sable' if i % 2 else ''
        blocs += f'''
<section class="section metier-chantiers{fond}" id="m-{slug}">
  <div class="container">
    <div class="entete-section">
      <p class="kicker">{pluriel(len(liste), 'chantier')} · Gironde</p>
      <h2 class="titre">{e(nom)}</h2>
      <p><a class="lien-metier" href="{page}">Découvrir notre métier <svg class="ico"><use href="#i-fleche"/></svg></a></p>
    </div>
    <div class="chantiers">{cartes}
    </div>
  </div>
</section>
'''
    return blocs

VISIONNEUSE = '''
<div class="visionneuse" hidden role="dialog" aria-modal="true" aria-label="Photo agrandie">
  <button type="button" class="v-fermer" aria-label="Fermer">×</button>
  <button type="button" class="v-prec" aria-label="Photo précédente">‹</button>
  <figure><img alt=""><figcaption></figcaption></figure>
  <button type="button" class="v-suiv" aria-label="Photo suivante">›</button>
</div>
'''

def build_realisations():
    p = REALISATIONS
    pied = FOOTER.replace('<script src="js/main.js?v=3"></script>', '<script src="js/main.js?v=3"></script>\n<script src="js/realisations.js"></script>')
    assert pied != FOOTER
    return head(p) + header(p) + hero(p) + sommaire() + chantiers() + cta(p) + VISIONNEUSE + pied

LEGAL = {
    'slug': 'mentions-legales',
    'title': "Mentions légales et confidentialité · Qualibois 33",
    'description': "Mentions légales et politique de confidentialité du site de Qualibois 33, charpente, couverture et construction bois à Cestas (Gironde).",
    'sous': "Mentions légales et politique de confidentialité du site de Qualibois 33.",
    'hero': 'hero-charpente.jpg',
}

LEGAL_CORPS = '''
<section class="section page-texte">
  <div class="container">
    <nav class="fil sombre" aria-label="Fil d'Ariane"><a href="index.html">Accueil</a><span aria-hidden="true">›</span><span>Mentions légales</span></nav>
    <h1 class="titre">Mentions légales</h1>

    <h2>Éditeur du site</h2>
    <p><strong>Qualibois 33</strong>, société à responsabilité limitée (SARL) au capital de 2 000 €<br>
    Siège social : 1 chemin des Tenques, 33610 Cestas<br>
    SIREN 910 187 566 · SIRET 910 187 566 00013<br>
    TVA intracommunautaire : FR03910187566<br>
    Téléphone : <a href="tel:+33666713607">06 66 71 36 07</a> · Email : <a href="mailto:qualibois33@gmail.com">qualibois33@gmail.com</a></p>
    <p>Directeur de la publication : Yoan Bonneteau, gérant.</p>

    <h2>Assurance</h2>
    <p>Les travaux réalisés par Qualibois 33 sont couverts par une assurance de responsabilité civile décennale souscrite auprès d'AXA. L'attestation d'assurance est remise sur simple demande.</p>

    <h2>Hébergement</h2>
    <p>Le site est hébergé par GitHub Pages, service de GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis (<a href="https://pages.github.com/" target="_blank" rel="noopener">pages.github.com</a>).</p>

    <h2>Propriété intellectuelle</h2>
    <p>Les textes, le logo et les photographies de ce site appartiennent à Qualibois 33. Les photographies montrent des chantiers réalisés par l'entreprise. Toute reproduction, même partielle, est soumise à l'accord préalable de Qualibois 33.</p>

    <h2 id="confidentialite">Politique de confidentialité</h2>
    <h3>Les informations que vous nous confiez</h3>
    <p>Le formulaire de demande de devis recueille votre nom, votre téléphone et, si vous les indiquez, votre email, la commune du chantier, le type de projet et votre message. Ces informations servent uniquement à vous rappeler, à préparer la visite et à établir votre devis.</p>
    <p>Elles sont reçues par Qualibois 33, qui en est responsable, et ne sont ni vendues ni cédées. Elles sont conservées deux ans au maximum après notre dernier échange.</p>
    <h3>Acheminement du formulaire</h3>
    <p>Votre demande nous parvient par email par l'intermédiaire du service d'envoi de formulaires Web3Forms (société Web3Creative, établie en Inde, serveurs aux États-Unis). Ce service en conserve une copie, avec l'adresse IP et le navigateur utilisés, pendant un an au maximum.</p>
    <h3>Vos droits</h3>
    <p>Vous pouvez à tout moment demander à consulter, corriger ou supprimer les informations qui vous concernent, ou vous opposer à leur utilisation, en écrivant à <a href="mailto:qualibois33@gmail.com">qualibois33@gmail.com</a> ou à l'adresse du siège. Si vous estimez que vos droits ne sont pas respectés, vous pouvez saisir la CNIL (<a href="https://www.cnil.fr/" target="_blank" rel="noopener">cnil.fr</a>).</p>
    <h3>Cookies et mesure d'audience</h3>
    <p>Ce site ne dépose aucun cookie publicitaire et n'utilise aucun outil de mesure d'audience. Les polices d'écriture sont chargées depuis Google Fonts : pour les afficher, votre navigateur transmet votre adresse IP à Google.</p>

    <p class="maj">Dernière mise à jour : 26 décembre 2026.</p>
  </div>
</section>

</main>
'''

def build_legal():
    p = LEGAL
    return head(p) + header(p) + LEGAL_CORPS + FOOTER

def plan_du_site():
    """sitemap.xml et robots.txt, pour le domaine définitif."""
    pages = ['', *[f"{p['slug']}.html" for p in PAGES], 'realisations.html', 'mentions-legales.html']
    urls = ''.join(f'  <url><loc>{DOMAINE}{u}</loc></url>\n' for u in pages)
    (SITE / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n', encoding='utf-8')
    (SITE / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {DOMAINE}sitemap.xml\n', encoding='utf-8')
    print('écrit sitemap.xml et robots.txt')

# Adresses de l'ancien site WordPress (et variantes avec barre finale) → pages du nouveau site.
# GitHub Pages ne sait pas rediriger : chaque ancienne adresse reçoit une petite page qui renvoie vers la bonne.
REDIRECTIONS = {
    'charpente': 'charpente.html', 'couverture': 'couverture.html', 'zinguerie': 'zinguerie.html',
    'amenagement-exterieur': 'amenagement-exterieur.html', 'gouttiere-aluminium': 'gouttiere-aluminium.html',
    'ossature-bois': 'ossature-bois.html', 'avant-toit': 'avant-toit.html', 'realisations': 'realisations.html',
    'mentions-legales': 'mentions-legales.html', 'contact': '#contact', 'contact-2': '#contact',
    'politique-de-confidentialite': 'mentions-legales.html#confidentialite',
}

def redirections():
    for ancien, cible in REDIRECTIONS.items():
        url = DOMAINE + cible
        d = SITE / ancien
        d.mkdir(exist_ok=True)
        (d / 'index.html').write_text(f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Qualibois 33</title>
<link rel="canonical" href="{url.split('#')[0]}">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={url}">
</head>
<body>
<p>Cette page a changé d'adresse : <a href="{url}">continuer vers le site de Qualibois 33</a>.</p>
</body>
</html>
''', encoding='utf-8')
    print('écrit', len(REDIRECTIONS), 'redirections')

INTROUVABLE = {
    'slug': '404',
    'title': "Page introuvable · Qualibois 33",
    'description': "Cette page n'existe pas ou a changé d'adresse.",
    'sous': "Page introuvable.",
    'hero': 'hero-charpente.jpg',
}

def build_introuvable():
    """Page servie par GitHub Pages pour toute adresse inconnue, quelle que soit sa profondeur : liens ancrés à la racine."""
    p = INTROUVABLE
    tete = head(p).replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
    tete = tete.replace('<link rel="canonical" href="https://qualibois33.com/404.html">\n', '')
    corps = '''
<section class="section page-texte">
  <div class="container">
    <h1 class="titre">Page introuvable</h1>
    <p>Cette page n'existe pas ou a changé d'adresse depuis la refonte du site.</p>
    <p><a class="btn btn-plein" href="index.html">Retour à l'accueil</a></p>
    <p>Vous cherchez nos chantiers ? Ils sont sur la page <a href="realisations.html">Réalisations</a>. Pour un devis, appelez le <a href="tel:+33666713607">06 66 71 36 07</a> ou utilisez le <a href="index.html#contact">formulaire de contact</a>.</p>
  </div>
</section>
'''
    page = tete + header(p) + corps + FOOTER
    # liens et fichiers relatifs → ancrés à la racine du site (les ancres « #… » et les adresses complètes ne bougent pas)
    return re.sub(r'\b(href|src)="(?!#|/|https?:|mailto:|tel:)', r'\1="/', page)

DEBUT, FIN = '<!-- vignettes-chantiers:debut -->', '<!-- vignettes-chantiers:fin -->'

def maj_accueil():
    """Réécrit les vignettes « Réalisations » de l'accueil (index.html est écrit à la main, seul ce bloc est généré)."""
    f = SITE / 'index.html'
    page = f.read_text(encoding='utf-8')
    a, b = page.index(DEBUT) + len(DEBUT), page.index(FIN)
    nom = {slug: n for slug, n, _ in METIERS}
    figs = ''.join('\n      ' + vignette(i, photo, legende, nom[PAR_ID[i]['metier']] + ' · Gironde') for i, photo, legende in ACCUEIL)
    f.write_text(page[:a] + figs + '\n      ' + page[b:], encoding='utf-8')
    print('mis à jour', f.name, '(vignettes des réalisations)')

if __name__ == '__main__':
    for p in PAGES:
        out = SITE / f"{p['slug']}.html"
        out.write_text(build(p), encoding='utf-8')
        print('écrit', out.name, len(out.read_text(encoding='utf-8')), 'octets')
    out = SITE / 'realisations.html'
    out.write_text(build_realisations(), encoding='utf-8')
    print('écrit', out.name, len(out.read_text(encoding='utf-8')), 'octets')
    maj_accueil()
    out = SITE / 'mentions-legales.html'
    out.write_text(build_legal(), encoding='utf-8')
    print('écrit', out.name)
    plan_du_site()
    redirections()
    out = SITE / '404.html'
    out.write_text(build_introuvable(), encoding='utf-8')
    print('écrit', out.name)
