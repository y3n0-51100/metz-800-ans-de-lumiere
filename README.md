# Metz, 800 ans de lumière
### Une cathédrale, la pierre et le temps

Projet indépendant de court-métrage architectural, conçu entièrement dans un environnement cloud. Le sujet est la cathédrale Saint-Étienne de Metz, connue pour ses verrières et sa pierre de Jaumont.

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
