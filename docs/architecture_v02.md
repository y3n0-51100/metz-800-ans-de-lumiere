# V0.2 — Architecture et lumière

Version de développement, non fusionnée sur main. La V0.1 est conservée.

## Relevé documentaire (repères, pas scan)

| Paramètre | Valeur de référence / état | Traitement numérique |
|---|---|---|
| Début de l'édification gothique | 1220 (Ville de Metz) | Repère du film, pas d'animation datée dans cette version |
| Hauteur intérieure de la nef | 41–42 m selon arrondi des sources | Sommet de voûte 41,5 m |
| Largeur intérieure de la nef | 15,4–15,5 m | 17 m entre axes des supports, environ 15,5 m utiles |
| Longueur extérieure | 136 m selon le relevé grand public ORAEDES, d'autres sources mesurent différemment | Enveloppe indicative, de y=-65 à y=+69 |
| Collatéraux | Environ 14 m de haut | Voûtes 14,1 m |
| Tours latérales | Mutte 88 m et Chapitre 69 m dans ORAEDES / FASAC | Flèches 88/69 m, milieux de nef, détails interprétés |
| Toiture actuelle | Cuivre vert, charpente reconstruite après le feu de 1877 | Cuivre patiné et joints debout procéduraux |
| Vitraux | Environ 6 500 m² de verrières dans l'édifice réel | Motifs géométriques originaux, non copiés, surface du modèle non mesurée |

**Sources à consulter avant tout travail historique :**
- Dossier de presse Ville de Metz / 800 ans, p. 4 : https://metz.fr/fichiers/2019/06/07/Dossier_de_presse___Celebrations_des_800_ans_de_la_cathedrale_Saint_Etienne__2_.pdf
- ORAEDES, tableau de dimensions : https://oraedes.fr/Lieux/Cathedrale-Saint-Etienne-Metz
- FASAC, notice de Metz : https://fasac.fr/cathedrales/metz/
- Alain Villes, *Remarques sur les campagnes de construction de la cathédrale de Metz au XIIIe siècle*, Bulletin Monumental 162/4 (2004), DOI 10.3406/bulmo.2004.1551 : https://www.persee.fr/doc/bulmo_0007-473x_2004_num_162_4_1551
- APMEP Lorraine, planche I p. 41 et planche 4 p. 53 (plans à consulter comme références, sans intégrer d'image ou tracé copié) : https://apmeplorraine.fr/IMG/pdf/nombre_d_or_et_cathedrale_de_metz_v2017.pdf
- Photo de contexte urbain (Philippe Gisselbrecht / Ville de Metz) : https://commons.wikimedia.org/wiki/File:Metz_centre_ville_crop.jpg ; utilisée comme référence documentaire, pas incorporée au projet.
- Office de tourisme : https://www.tourisme-metz.com/fr/details/838150669-cathedrale-saint-etienne

## Innovations de la V0.2

- Modèle intérieur et extérieur lié : les ouvertures en arc brisé sont des vides géométriques dans les maçonneries, avec remplages et éléments colorés.
- Huit travées de nef, supports fasciculés et nervures de voûte, arcs-boutants, triforium, chevet polygonal.
- Flèches ajourées, galeries, pinacles et moulures, façade occidentale à rosace et portail néogothique stylisé.
- Cuivre vert et Jaumont texturés au moyen de matériaux procéduraux.
- Quatre caméras : Place d'Armes, nef, façade occidentale, chevet.
- Rendu Blender Cycles CPU, sans plug-in ni fichier externe.

## Ce qui reste faux ou incomplet

Cette étude n'est pas un relevé patrimonial à l'échelle exacte. Certaines sources divergent selon la convention de mesure ; les valeurs indiquées sont des repères. La géométrie des arcs, les fenêtres, le plan des chapelles, la base des tours et leurs décors, les façades, les sculptures, la charpente et l'implantation urbaine sont encore interprétés. Il n'y a pas de reproduction des vitraux historiques. La lumière colorée résulte aussi d'éclairages d'appoint artistiques, pas de calcul optique exact au travers du verre. Le nombre de travées et les phases devront être rapprochés d'un plan coté et des campagnes étudiées. L'état représenté correspond à une évocation de l'édifice actuel ; le cuivre vert ne doit pas être visible dans les plans médiévaux.

## Reproduction cloud

```sh
blender -b -t 8 --python src/build_v02.py
```

Le script fabrique `outputs/v02/Metz_800_ans_v02.blend`, quatre images PNG, et un fichier de métriques JSON. Les répertoires de rendu peuvent être sauvegardés séparément. La génération n'exécute aucun appel réseau ni service payant.
Pour recalculer une seule caméra sans reconstruire la géométrie : `blender -b -t 8 --python src/render_view_v02.py -- nef`. Le script active le réglage de lumière correspondant à cette caméra.

## Prochaine phase

Aligner le plan et la coupe sur des archives exploitables et précisément identifiées. Définir les éléments réellement présents dans chaque période. Commencer le premier plan narratif de 1220 avec fondations et tailleur de pierre, éclairage, références de costumes et de matériaux.
