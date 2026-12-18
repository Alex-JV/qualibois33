# -*- coding: utf-8 -*-
"""Chantiers de la page Réalisations : photos envoyées par Yoan (WhatsApp, 08-13/11/2026),
titres et classement par métier validés par lui sur le PDF du 17/12/2026.

- 'dossier' : numéro du dossier source dans photos/chantiers-yoan/ (non versionné).
- 'photos'  : numéros des photos gardées. La première sert de couverture, les trois premières
  sont visibles sur la page, les suivantes s'ouvrent dans la visionneuse.
Après toute modification : relancer tools/photos-chantiers.py (images) puis tools/build-pages.py (pages)."""

# (identifiant, intitulé, page métier)
METIERS = [
    ('charpente', "Charpente", 'charpente.html'),
    ('couverture', "Couverture", 'couverture.html'),
    ('zinguerie', "Zinguerie", 'zinguerie.html'),
    ('ossature-bois', "Ossature bois", 'ossature-bois.html'),
    ('amenagement-exterieur', "Aménagement extérieur", 'amenagement-exterieur.html'),
    ('avant-toit', "Avant-toit", 'avant-toit.html'),
    ('gouttiere-aluminium', "Gouttière aluminium", 'gouttiere-aluminium.html'),
]

CHANTIERS = [
 # Charpente
 {'id': 'garage-charpente-traditionnelle', 'metier': 'charpente', 'dossier': '05',
  'titre': "Fabrication d'un garage en charpente traditionnelle",
  'photos': ['080', '074', '077', '073', '075', '081', '079', '082']},
 {'id': 'extension-ouverte-charpente-traditionnelle', 'metier': 'charpente', 'dossier': '06',
  'titre': "Création d'une extension ouverte en charpente traditionnelle",
  'photos': ['087', '084', '088', '083', '085', '086', '089']},
 {'id': 'charpente-pool-house', 'metier': 'charpente', 'dossier': '08',
  'titre': "Pose d'une charpente traditionnelle pour un pool house",
  'photos': ['108', '102', '104', '101', '103', '106', '107', '109']},
 {'id': 'charpente-maison-individuelle', 'metier': 'charpente', 'dossier': '15',
  'titre': "Réalisation d'une charpente traditionnelle et industrielle sur maison individuelle",
  'photos': ['177', '169', '170', '164', '167', '168', '173', '176']},
 {'id': 'prolongation-de-toiture', 'metier': 'charpente', 'dossier': '17',
  'titre': "Prolongation de toiture en charpente traditionnelle et rénovation complète de la couverture",
  'photos': ['195', '191', '205', '188', '190', '193', '194', '196']},
 {'id': 'charpente-apres-incendie', 'metier': 'charpente', 'dossier': '21',
  'titre': "Fabrication d'une charpente traditionnelle suite à un incendie",
  'photos': ['234', '225', '239', '226', '229', '233', '236', '238']},
 {'id': 'ferme-cintree', 'metier': 'charpente', 'dossier': '29',
  'titre': "Remplacement d'une ferme cintrée",
  'photos': ['320', '317', '319', '316', '318', '321']},
 {'id': 'charpente-landaise', 'metier': 'charpente', 'dossier': '31',
  'titre': "Rénovation d'une charpente landaise",
  'photos': ['341', '338', '343', '336', '337', '339', '340', '342']},
 {'id': 'charpente-toiture-maison-neuve', 'metier': 'charpente', 'dossier': '34',
  'titre': "Pose d'une charpente et toiture complète sur une maison neuve",
  'photos': ['365', '359', '367', '357', '358', '360', '364', '366']},

 # Couverture
 {'id': 'renovation-membrane-epdm', 'metier': 'couverture', 'dossier': '04',
  'titre': "Rénovation complète en membrane EPDM",
  'photos': ['072', '057', '064', '062', '067', '069', '070', '071']},
 {'id': 'renovation-couverture-1', 'metier': 'couverture', 'dossier': '10',
  'titre': "Rénovation complète de couverture",
  'photos': ['129', '120', '125', '121', '126', '128', '131', '132']},
 {'id': 'extension-toit-plat-epdm', 'metier': 'couverture', 'dossier': '12',
  'titre': "Charpente plate sur extension en membrane EPDM",
  'photos': ['144', '139', '157', '140', '141', '142', '145', '146']},
 {'id': 'renovation-couverture-2', 'metier': 'couverture', 'dossier': '14',
  'titre': "Rénovation complète d'une couverture",
  'photos': ['163', '158', '159', '160', '161', '162']},
 {'id': 'couverture-apres-grele', 'metier': 'couverture', 'dossier': '16',
  'titre': "Rénovation complète d'une couverture suite à la grêle",
  'photos': ['187', '182', '186', '180', '181', '183', '184', '185']},
 {'id': 'renovation-couverture-3', 'metier': 'couverture', 'dossier': '22',
  'titre': "Rénovation complète de couverture",
  'photos': ['250', '242', '248', '243', '247', '251', '252', '254']},
 {'id': 'couverture-et-reprise-charpente', 'metier': 'couverture', 'dossier': '25',
  'titre': "Rénovation complète de la couverture et reprise de la charpente",
  'photos': ['292', '280', '288', '284', '287', '289', '294', '295']},
 {'id': 'toiture-maison-neuve', 'metier': 'couverture', 'dossier': '26',
  'titre': "Toiture complète sur une maison individuelle neuve",
  'photos': ['302', '297', '304', '298', '299', '300', '301', '303']},
 {'id': 'velux-en-renovation', 'metier': 'couverture', 'dossier': '27',
  'titre': "Pose d'un Velux en rénovation",
  'photos': ['307', '305', '306']},
 {'id': 'toiture-avant-toit-gouttiere', 'metier': 'couverture', 'dossier': '28',
  'titre': "Rénovation complète de la toiture avec avant-toit PVC et gouttière aluminium",
  'photos': ['315', '308', '310', '309', '311', '313', '314']},
 {'id': 'couverture-isolant-mince', 'metier': 'couverture', 'dossier': '32',
  'titre': "Rénovation de couverture et mise en place d'un isolant mince",
  'photos': ['346', '344', '348', '345', '347']},
 {'id': 'couverture-joint-debout', 'metier': 'couverture', 'dossier': '35',
  'titre': "Pose d'une couverture en joint debout",
  'photos': ['371', '368', '370', '369']},

 # Zinguerie
 {'id': 'reprise-zinguerie', 'metier': 'zinguerie', 'dossier': '30',
  'titre': "Reprise de toute la zinguerie",
  'photos': ['327', '322', '330', '323', '326', '331', '334']},
 {'id': 'entourage-velux-zinc', 'metier': 'zinguerie', 'dossier': '33',
  'titre': "Façonnage d'un entourage de Velux en zinc",
  'photos': ['355', '349', '351', '350', '352', '353', '354']},

 # Ossature bois
 {'id': 'extension-ossature-bois', 'metier': 'ossature-bois', 'dossier': '03',
  'titre': "Extension de maison",
  'photos': ['055', '049', '052', '047', '048', '051', '053', '056']},
 {'id': 'ancienne-grange', 'metier': 'ossature-bois', 'dossier': '24',
  'titre': "Rénovation complète d'une ancienne grange",
  'photos': ['275', '261', '270', '262', '271', '273', '274', '276']},

 # Aménagement extérieur
 {'id': 'chantier-terrasse', 'metier': 'amenagement-exterieur', 'dossier': '01',
  'titre': "Chantier terrasse",
  'photos': ['041', '040', '042', '039']},
 {'id': 'abri-de-jardin', 'metier': 'amenagement-exterieur', 'dossier': '02',
  'titre': "Fabrication d'un abri de jardin",
  'photos': ['046', '043', '044', '045']},
 {'id': 'terrasse-ipe-piscine', 'metier': 'amenagement-exterieur', 'dossier': '07',
  'titre': "Pose d'une terrasse en ipé autour d'une piscine",
  'photos': ['098', '091', '100', '090', '093', '094', '095', '099']},
 {'id': 'isolation-bardage-mur', 'metier': 'amenagement-exterieur', 'dossier': '09',
  'titre': "Isolation et bardage d'un mur",
  'photos': ['116', '110', '115', '112', '113', '114', '117', '118']},
 {'id': 'terrasse-pin-piscine', 'metier': 'amenagement-exterieur', 'dossier': '13',
  'titre': "Pose d'une terrasse en pin US autour d'une piscine",
  'photos': ['154', '148', '150', '147', '151', '152', '155']},
 {'id': 'terrasse-pin-marron', 'metier': 'amenagement-exterieur', 'dossier': '18',
  'titre': "Terrasse en pin US marron",
  'photos': ['200', '197', '202', '198', '199', '201', '203']},
 {'id': 'bardage-maison', 'metier': 'amenagement-exterieur', 'dossier': '20',
  'titre': "Bardage complet d'une maison",
  'photos': ['222', '213', '215', '214', '216', '219', '221', '223']},
 {'id': 'cloture-couvre-joint', 'metier': 'amenagement-exterieur', 'dossier': '23',
  'titre': "Pose d'une clôture bois à couvre-joint",
  'photos': ['259', '257', '260', '256', '258']},

 # Avant-toit
 {'id': 'avant-toits-pvc', 'metier': 'avant-toit', 'dossier': '11',
  'titre': "Rénovation des avant-toits en PVC",
  'photos': ['134', '135', '138', '136', '137']},

 # Gouttière aluminium
 {'id': 'gouttiere-aluminium', 'metier': 'gouttiere-aluminium', 'dossier': '19',
  'titre': "Gouttière aluminium",
  'photos': ['208', '206', '209', '207', '210']},
]

# Vignettes « Réalisations » de l'accueil : (id du chantier, photo, légende courte)
ACCUEIL = [
    ('garage-charpente-traditionnelle', '080', "Garage en charpente traditionnelle"),
    ('renovation-couverture-1', '129', "Rénovation complète de couverture"),
    ('ancienne-grange', '275', "Rénovation d'une ancienne grange"),
    ('terrasse-ipe-piscine', '098', "Terrasse en ipé autour d'une piscine"),
    ('entourage-velux-zinc', '355', "Entourage de Velux en zinc"),
    ('bardage-maison', '222', "Bardage complet d'une maison"),
]

# Galerie de chaque page métier : (id du chantier, photo, légende courte)
GALERIES = {
    'charpente': [
        ('garage-charpente-traditionnelle', '080', "Garage en charpente traditionnelle"),
        ('extension-ouverte-charpente-traditionnelle', '087', "Extension ouverte"),
        ('charpente-pool-house', '108', "Charpente de pool house"),
        ('charpente-maison-individuelle', '170', "Maison individuelle"),
    ],
    'couverture': [
        ('renovation-couverture-1', '129', "Rénovation complète"),
        ('renovation-membrane-epdm', '072', "Membrane EPDM"),
        ('couverture-apres-grele', '186', "Réfection après la grêle"),
        ('couverture-joint-debout', '371', "Joint debout"),
    ],
    'zinguerie': [
        ('entourage-velux-zinc', '355', "Entourage de Velux en zinc"),
        ('reprise-zinguerie', '327', "Reprise de la zinguerie"),
        ('entourage-velux-zinc', '351', "Entourage de Velux en zinc"),
        ('reprise-zinguerie', '330', "Reprise de la zinguerie"),
    ],
    'ossature-bois': [
        ('extension-ossature-bois', '055', "Extension de maison"),
        ('ancienne-grange', '275', "Ancienne grange rénovée"),
        ('extension-ossature-bois', '049', "Extension de maison"),
        ('ancienne-grange', '271', "Ancienne grange rénovée"),
    ],
    'amenagement-exterieur': [
        ('terrasse-ipe-piscine', '098', "Terrasse en ipé"),
        ('bardage-maison', '222', "Bardage complet d'une maison"),
        ('abri-de-jardin', '046', "Abri de jardin"),
        ('cloture-couvre-joint', '259', "Clôture bois à couvre-joint"),
    ],
    'avant-toit': [
        ('avant-toits-pvc', '134', "Avant-toits en PVC"),
        ('avant-toits-pvc', '135', "Avant-toits en PVC"),
        ('avant-toits-pvc', '138', "Avant-toits en PVC"),
        ('toiture-avant-toit-gouttiere', '314', "Avant-toit PVC et gouttière alu"),
    ],
    'gouttiere-aluminium': [
        ('gouttiere-aluminium', '208', "Gouttière aluminium"),
        ('gouttiere-aluminium', '209', "Gouttière aluminium"),
        ('gouttiere-aluminium', '207', "Gouttière aluminium"),
        ('toiture-avant-toit-gouttiere', '315', "Gouttière alu sur toiture rénovée"),
    ],
}

PAR_ID = {c['id']: c for c in CHANTIERS}


def fichier(chantier_id, photo, petite=False):
    """Chemin d'une photo de chantier, relatif à site/ : grande (visionneuse) ou petite (vignette)."""
    c = PAR_ID[chantier_id]
    assert photo in c['photos'], (chantier_id, photo)
    return f"img/chantiers/{c['dossier']}-{photo}{'-p' if petite else ''}.jpg"


def vignettes():
    """Photos dont il faut une version « petite » : les 3 visibles de chaque chantier, les galeries, l'accueil."""
    v = {(c['id'], p) for c in CHANTIERS for p in c['photos'][:3]}
    v |= {(i, p) for i, p, _ in ACCUEIL}
    v |= {(i, p) for g in GALERIES.values() for i, p, _ in g}
    return v
