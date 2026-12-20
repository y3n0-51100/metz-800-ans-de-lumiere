# Metz, 800 ans de lumière
### Une cathédrale, la pierre et le temps

Projet indépendant de court-métrage architectural, conçu entièrement dans un environnement cloud. Le sujet est la cathédrale Saint-Étienne de Metz, connue pour ses verrières et sa pierre de Jaumont.

## V0.6 • Les tours de Metz

![Étude de la cathédrale depuis la place d’Armes](outputs/v06/place.jpg)

[Les deux tours](outputs/v06/tours.jpg) · [Arcs-boutants](outputs/v06/arcs.jpg) · [Chapitre](outputs/v06/chapitre.jpg) · [Sources et reproduction](docs/tours_v06.md)

Quatre rendus fixes. La géométrie reste approximative. Version en attente de validation.

## V0.5 • Ascension

![La rose occidentale de Metz](outputs/v05/rose.jpg)

[Même cadrage en V0.4](outputs/v05/avant.jpg) · [Façade](outputs/v05/facade.jpg) · [Statuaire](outputs/v05/statues.jpg) · [Sources messines et calcul du travelling](docs/rose_v05.md)

La caméra 09 monte du portail à la grande rose en quatre secondes. Le dessin des verrières reste une interprétation. Version validée pour la suite du prototype.

## V0.4 • Pierre et lumière

![Portail sous le soleil rasant](outputs/v04/detail.jpg)

[Avant](outputs/v03/detail.jpg) · [Après](outputs/v04/detail.jpg) · [Gargouille](outputs/v04/sculpture.jpg) · [Verrière](outputs/v04/vitrail.jpg)

Étude validée pour la suite du prototype. Les sculptures et verrières sont des créations originales. [Notes et reproduction](docs/progression.md)

## V0.3 • Étude du portail occidental

![Portail occidental dans Blender](outputs/v03/detail.jpg)

[Façade V0.2](outputs/v02/portail.jpg) · [Même vue en V0.3](outputs/v03/portail.jpg) · [Gros plan](outputs/v03/pierre.jpg) · [Sources, limites et reproduction](docs/progression.md)

Étude validée pour la suite du prototype. Les sculptures et les dimensions restent approximatives.

## V0.2 — Architecture et lumière (en développement)

Un modèle 3D enrichi de l'état actuel, comprenant une nef intérieure visitable, des voûtes, des verrières géométriques originales et une toiture de cuivre patiné. Quatre études de caméra rendues avec Cycles CPU. Les détails et l'implantation restent interprétés : ce n'est pas une restitution patrimoniale mesurée.

| Vue extérieure | La nef |
|---|---|
| ![Vue de la cathédrale](outputs/v02/exterieur.jpg) | ![Étude de la nef](outputs/v02/nef.jpg) |

[Façade occidentale](outputs/v02/portail.jpg) · [Chevet](outputs/v02/chevet.jpg) · [Sources et limites](docs/architecture_v02.md) · [Métriques](outputs/v02/metrics.json)

### Générer Blender et les rendus V0.2

```sh
blender -b -t 8 --python src/build_v02.py
blender -b -t 2 --python src/check_v02.py
blender -b -t 8 --python src/render_view_v02.py -- nef # facultatif : recalculer une seule vue
```

Le fichier natif et les images PNG haute qualité sont conservés dans le livrable V0.2 de Rémi. Le dépôt contient le générateur intégral et les aperçus JPEG légers. La V0.1 reste intacte ci-dessous.

## V0.1 — preuve de faisabilité
- Géométrie procédurale originale (Blender 4.3.2, Python, Cycles CPU).
- Nef, bas-côtés, deux tours latérales, contreforts, arcs-boutants, transept, chevet, toiture, rosaces et contexte urbain stylisé.
- Collections éditables par phase et matériaux procéduraux, sans ressources externes.
- Étude de lumière et caméra aérienne animée.
- Animation de déploiement volumétrique de 10 secondes à 24 i/s (60 images calculées et rééchantillonnées). Ce n'est pas encore une reconstitution historique.
- Aucune dépense, aucun service de rendu payant, aucune machine personnelle.

## Télécharger la version 0.1

- [Archive complète : sources, scènes Blender, image et vidéo](Metz_800_ans_de_lumiere_v0.1.zip)
- [Teaser de 10 secondes](outputs/Metz_800_ans_teaser.mp4)

![Aperçu de la maquette de la cathédrale](outputs/Metz_800_ans_apercu.png)

## Fichiers
- `src/build.py` : géométrie, matériaux, éclairage, caméra et rendu fixe.
- `src/animate.py` : mise en scène des volumes et export des images de prévisualisation.
- `src/encode.sh` : montage et cartouche du teaser.
- `outputs/Metz_800_ans.blend` : état final du modèle.
- `outputs/Metz_800_ans_animation.blend` : animation 240 images, 24 i/s, entièrement éditable.
- `outputs/Metz_800_ans_apercu.png` : rendu fixe Cycles.
- `outputs/Metz_800_ans_teaser.mp4` : prévisualisation pour iPhone.
- `docs/production.md` : intention de réalisation, jalons, références et limites.

## Reproduire sur une machine cloud équipée de Blender et FFmpeg
Depuis la racine du dossier :
```sh
blender -b -t 8 --python src/build.py
blender -b -t 8 --python src/animate.py
bash src/encode.sh
```
Le dossier frames peut être supprimé après l'encodage. La preuve de concept ne requiert ni textures, ni plug-ins, ni téléchargement pendant les rendus.

## Prudence historique
Les dimensions et l'apparence détaillée du monument sont approximatives (certains ratios s'appuient sur les sources documentaires). Les tours, chapelles, textures, bâtiments de la ville et phases doivent être affinés après étude des plans et archives. Le mouvement vertical des volumes est une convention de prévisualisation, pas une représentation des procédés médiévaux. Le modèle n'est ni un relevé laser ni un plan d'architecte.

## Règles de travail Git
Créer systématiquement une branche de développement pour les modifications. Ne fusionner vers `main` qu'à la demande explicite de Rémi. Aucun service payant ni achat de crédits. Stocker les livrables volumineux dans les archives de version plutôt que multiplier les binaires intermédiaires dans Git.
