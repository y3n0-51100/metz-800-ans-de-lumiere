# Metz • Les tours et la place d’Armes

La vue 10 est une étude à hauteur du regard, caméra à 1,70 m du sol. Le point de vue et la largeur de la place sont ajustés pour le cadrage. La position des bâtiments voisins et le sol restent schématiques. La vue 11 place les deux tours dans le même cadre. La vue 12 isole les arcs-boutants, la vue 13 montre le Chapitre depuis le nord. La caméra animée 09 de la V0.5 conserve son trajet.

## Comment lire les volumes

- La [DRAC Grand Est](https://www.culture.gouv.fr/regions/drac-grand-est/actu/mh-etat/metz-moselle-cathedrale-saint-etienne/cathedrale-de-metz-derniere-phase-de-restauration-de-la-tour-de-mutte) décrit le beffroi et les trois cloches de la Mutte. La grande cloche est placée dans la chambre, les deux petites dans la flèche. Les armatures et le profil de chaque cloche restent à documenter.
- La [fiche de la FASAC](https://fasac.fr/cathedrales/metz/) donne 88 m pour la Mutte. Le [dossier de la métropole, p. 16](https://www.eurometropolemetz.eu/fileadmin/user_upload/mediatheque_metropole/telechargement/DP_NOEL_2019_OK_print.pdf#page=16) indique 90 m. Le modèle conserve 88 m, croix comprise. La nouvelle flèche est ajourée, ses huit nervures et leurs entretoises sont dessinées librement.
- Le [repère de 69 m pour le Chapitre](https://tribunechretienne.com/la-symbolique-de-la-cathedrale-saint-etienne-de-metz-2/) est appliqué au sommet des pinacles. La [mention des terrasses](https://www.calameo.com/bibliotheque-diocesaine-metz/books/006552833216c8c51b5a4) a guidé le remplacement de la seconde flèche. Les abat-son, garde-corps et baies jumelées sont des interprétations.
- Les arcs de la nef sont divisés en 24 voussoirs par volée. Deux volées raccordent chaque culée à la nef. Les courbes et les sections sont indicatives. La façade du transept porte désormais des arcatures sur le pignon. Les vitraux restent géométriques.

## Repères d’archives

La recherche a identifié un [plan ancien des abords à la BnF](https://gallica.bnf.fr/ark:/12148/btv1b6902628m.item), une [photographie antérieure à la restauration](https://commons.wikimedia.org/wiki/File:Metz_vor_der_Restaurierung_,_v._1877.jpg) et une [vue vers 1900](https://commons.wikimedia.org/wiki/File:Cath%C3%A9rale_Metz_1900.jpg). Ce sont des pistes pour comparer les états successifs. Aucune cote n’a été déduite de ces documents.

## Emprise LiDAR

Le script autonome src/emprise_v06.py transforme les [coordonnées indicatives du monument](https://fr.wikipedia.org/wiki/Cath%C3%A9drale_Saint-%C3%89tienne_de_Metz) en Lambert-93. Il délimite une fenêtre de recherche de 300 m de côté autour de 931 761 m Est et 6 895 824 m Nord. Le [descriptif des nuages de points IGN](https://geoservices.ign.fr/sites/default/files/2023-09/DC_LiDAR_HD_1-0_PTS.pdf#page=5) précise le découpage kilométrique. Le coin nord-ouest calculé est à 931 km Est et 6 896 km Nord. La disponibilité du fichier local reste à confirmer. Aucun nuage LAZ n’a été chargé.

Pour contrôler les hauteurs, il faudra isoler le sol de la place et les toits dans le même référentiel altimétrique, puis comparer les sommets aux altitudes du sol local. Les points sur les croix et pinacles fins peuvent être rares. Les coordonnées de recherche ne doivent pas servir à caler les façades au centimètre.

## Reproduire les quatre vues

Depuis la racine avec Blender 4.3.2 et Python 3, exécuter les commandes suivantes.

```sh
blender -b -t 8 --python-exit-code 1 -P src/build_v06.py
blender -b -t 2 --python-exit-code 1 -P src/check_v06.py
blender -b -t 8 --python-exit-code 1 -P src/render_v06.py -- final
python3 src/emprise_v06.py >outputs/v06/emprise.json
```

Le rendu final vise 36 échantillons par pixel à 1 280 × 960. Les tests à trois échantillons sont accessibles avec l’option preview. Le contrôle vérifie la scène rouverte, les hauteurs modélisées, les caméras et le trajet de la caméra 09. Il ne valide pas les dimensions réelles du monument.
