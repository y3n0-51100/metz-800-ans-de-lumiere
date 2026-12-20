# V0.6 • Les tours de Metz

[Étude des deux tours et emprise LiDAR indicative](tours_v06.md). En attente de validation.

# V0.5 • Ascension

[Notes de réalisation et sources](rose_v05.md). Validée par Rémi.

# V0.4 • Pierre et lumière

Validée par Rémi. La caméra 05 garde le cadrage de la V0.3. La lumière rasante et les ombres bleutées mettent en relief les six voussures. Une texture procédurale simule les coulures. La collection 09 réunit 27 figures drapées et deux gargouilles. Les caméras 07 et 08 isolent la sculpture et les losanges sertis de plomb.

Les personnages, les gargouilles, leur implantation et les motifs des verrières sont interprétés librement. Le verre utilise une émission colorée simplifiée. La façade reste une maquette, sans relevé de terrain. Le comparatif vidéo est un montage de rendus fixes.

## Reproduire avec Blender 4.3.2

```sh
blender -b -t 8 --python-exit-code 1 -P src/build_v04.py
blender -b -t 2 --python-exit-code 1 -P src/check_v04.py
```

Le contrôle rouvre la scène et vérifie notamment les huit caméras, les neuf collections et les matériaux des verrières. Les 774 766 faces sont comptées avant application des modificateurs.

# V0.3 • Portail occidental

**Validée par Rémi.** Toute version suivante et toute fusion sur main nécessitent chacune un accord explicite.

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
