# -*- coding: utf-8 -*-
"""Prépare les photos de chantiers pour le site, à partir des originaux de photos/chantiers-yoan/
(dossier non versionné) et de la sélection de tools/realisations_data.py.

Écrit dans site/img/chantiers/ :
  <dossier>-<photo>.jpg     grande version (visionneuse), 1280 px de grand côté
  <dossier>-<photo>-p.jpg   petite version (vignettes), 640 px de large, seulement pour les photos affichées en vignette
Les fichiers qui ne correspondent plus à la sélection sont supprimés.

Usage (Pillow n'est pas installé sur la machine, uv le fournit le temps de la commande) :
  uv run -q --no-project --with pillow python tools/photos-chantiers.py"""
import pathlib, sys
from PIL import Image, ImageOps

RACINE = pathlib.Path(__file__).resolve().parent.parent
SOURCE = RACINE / 'photos' / 'chantiers-yoan'
SORTIE = RACINE / 'site' / 'img' / 'chantiers'
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from realisations_data import CHANTIERS, vignettes

GRAND, PETIT = 1280, 640


def source(c, photo):
    dossiers = [d for d in SOURCE.iterdir() if d.is_dir() and d.name.startswith(c['dossier'] + '-')]
    assert len(dossiers) == 1, (c['dossier'], dossiers)
    f = dossiers[0] / f'{photo}.jpg'
    assert f.exists(), f
    return f


def enregistrer(im, cible, qualite):
    im.save(cible, 'JPEG', quality=qualite, optimize=True, progressive=True)


def main():
    SORTIE.mkdir(parents=True, exist_ok=True)
    petites = vignettes()
    attendus = set()
    for c in CHANTIERS:
        assert len(set(c['photos'])) == len(c['photos']), c['id']
        for photo in c['photos']:
            im = ImageOps.exif_transpose(Image.open(source(c, photo))).convert('RGB')
            grande = im.copy()
            grande.thumbnail((GRAND, GRAND), Image.LANCZOS)
            cible = SORTIE / f"{c['dossier']}-{photo}.jpg"
            enregistrer(grande, cible, 70)
            attendus.add(cible.name)
            if (c['id'], photo) in petites:
                petite = im.copy()
                petite.thumbnail((PETIT, PETIT * 3), Image.LANCZOS)
                cible = SORTIE / f"{c['dossier']}-{photo}-p.jpg"
                enregistrer(petite, cible, 72)
                attendus.add(cible.name)
    for f in SORTIE.glob('*.jpg'):
        if f.name not in attendus:
            f.unlink()
            print('supprimé', f.name)
    poids = sum(f.stat().st_size for f in SORTIE.glob('*.jpg'))
    print(f"{len(CHANTIERS)} chantiers, {sum(len(c['photos']) for c in CHANTIERS)} photos, "
          f"{len(attendus)} fichiers, {poids / 1e6:.1f} Mo dans {SORTIE.relative_to(RACINE)}")


if __name__ == '__main__':
    main()
