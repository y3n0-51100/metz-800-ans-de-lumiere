# V0.3 • Portail occidental

**En attente de validation de Rémi.** Toute version suivante et toute fusion sur main nécessitent chacune un accord explicite.

## Voir les changements

Comparer [la façade V0.2](../outputs/v02/portail.jpg) et [la façade V0.3](../outputs/v03/portail.jpg) depuis la même caméra. Les deux autres vues isolent [le portail](../outputs/v03/detail.jpg) et [la pierre](../outputs/v03/pierre.jpg). Les figures sont des volumes provisoires. La trame des pierres et les motifs floraux sont des choix de modélisation.

Les blocs individualisés, les moulures, les vantaux, les ferrures et les six rangées de voussoirs se trouvent dans la collection 08. Les caméras 05 et 06 servent aux essais de lumière. Le décor urbain, les tours et le reste de la nef restent ceux de la V0.2.

## Références et limites

L’[étude des portails de Paul Tornow, p. 118](https://www.jeanfrancoiscabestan.com/archicab/wp-content/uploads/enseignements/m1s11011.pdf#page=118) documente les voussures appareillées et le Jugement dernier. Le relief est une composition simplifiée, sans reproduction exacte des personnages. Les dimensions du portail restent à vérifier sur un relevé coté. La [documentation LiDAR HD de l’IGN](https://geoservices.ign.fr/sites/default/files/2025-03/DC_LiDAR_HD_1-0.pdf) décrit une piste pour les volumes extérieurs. Aucune dalle messine n’a été importée. Les gargouilles, les autres portails et la vérification des proportions générales restent à traiter. Le photoréalisme reste un objectif.

## Reproduire et contrôler

Depuis la racine, avec Blender 4.3.2 et Cycles CPU, exécuter dans une session vierge.

```sh
blender -b -t 8 --python-exit-code 1 --python src/build_v03.py
blender -b -t 2 --python-exit-code 1 --python src/check_v03.py
```

Le premier script crée la scène autonome, les trois PNG et les mesures dans outputs/v03. Le second rouvre la scène et vérifie caméras, collections, moteur de rendu, géométrie et dépendances. Les contrôles techniques ne certifient pas la fidélité historique.
