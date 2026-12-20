# Ascension • La verrière occidentale de Metz

## Le plan

La caméra 09 s’élève de 15 à 33 m et avance de 8 m en traversant l’axe du portail. Au début, le sommet des voussures conduit le regard vers les deux rangées de lancettes. À la fin, le mouvement ralentit au niveau de la rose. Le trajet est virtuel. Chaque image provient du calcul de la scène en trois dimensions.

## Ce que les documents permettent de modéliser

Le [carnet pédagogique messin, p. 15](https://georgesdelatour57.fr/wp-content/uploads/2018/09/Carnet-final.pdf#page=15) décrit le centre quadrillé, les seize secteurs et l’alternance des motifs à trois et quatre lobes. Quatre quadrilobes relient la rose aux huit lancettes du haut. Huit autres lancettes occupent la partie basse.

La V0.4 comptait 24 secteurs et une rose de 14 m. La V0.5 adopte le diamètre nominal de 11 m donné par le carnet. La [brochure de l’APMEP Lorraine, p. 21](https://partage.apmeplorraine.fr/francoisDrouin/Brochures_a_telecharger/NOMBRE_D_OR_et_CATHEDRALE_DE_METZ_v2017_2014_11_14.pdf#page=21) donne 11,50 m. Faute de relevé précisant les limites de mesure, conserver une incertitude sur le diamètre. Les moulures dépassent le cercle de référence.

La [Ville de Metz, De la grisaille à la couleur, p. 9](https://metz.fr/fichiers/2022/05/25/JeuDePiste_2020_web.pdf#page=9) attribue la verrière à Hermann de Münster en 1384. Elle signale le déplacement de vitraux en 1766 et leur présence dans le transept sud. La scène étudie la façade actuelle avec un décor inventé. Elle ne reconstitue ni les personnages bibliques ni un état médiéval daté.

## Choix artistiques

Les tesselles bleues, rouges et or combinent verre coloré, émission et transparence partielle. Les joints et nervures sont modélisés. Les fissures des piédroits, les mèches de cheveux, les doigts et les plis des habits sont procéduraux. Leurs formes et leur emplacement sont indicatifs. Le reste de la cathédrale conserve les proportions de la V0.4. Les ombres, la patine et la transmission du verre restent des approximations.

## Reproduction dans le cloud

Depuis la racine du projet avec Blender 4.3.2 et FFmpeg équipé de libx264, exécuter dans cet ordre.

```sh
blender -b -t 8 --python-exit-code 1 -P src/build_v05.py
blender -b -t 2 --python-exit-code 1 -P src/check_v05.py
blender -b -t 8 --python-exit-code 1 -P src/render_v05.py -- stills
blender -b -t 8 --python-exit-code 1 -P src/render_v05.py -- movie
bash src/encode_v05.sh
```

Le contrôle rouvre la scène, vérifie les matériaux et suit la progression de la caméra. Le dossier outputs/v05 contient la scène, les trois rendus fixes et le film muet de quatre secondes. Le mode preview calcule uniquement les images 1, 48 et 96. Le film utilise 5 échantillons par pixel à 768 × 640 pour limiter le temps de rendu. FFmpeg atténue le bruit. Les trois vues fixes utilisent 16 échantillons à 960 × 800. Pour la vue des statues, le script recadre temporairement la caméra 07.

## Comparaison

Le script src/compare_v05.py charge la caméra au dernier instant du travelling puis l’applique à la scène V0.4. Pour reproduire cette vue facultative, générer au préalable la scène V0.4 avec src/build_v04.py ou utiliser son archive. Le fichier avant.png est déjà fourni dans l’archive V0.5.
