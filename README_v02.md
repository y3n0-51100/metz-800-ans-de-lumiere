# Metz, 800 ans de lumière — V0.2
## Étude architecturale originale

Bienvenue dans la seconde version de notre projet. Elle représente une évocation de l'état actuel de la cathédrale Saint-Étienne de Metz, et non une reconstruction patrimoniale exacte.

### Ouvrir les résultats
- `outputs/v02/exterieur.png` : vue d'ensemble.
- `outputs/v02/nef.png` : nouvelle caméra intérieure.
- `outputs/v02/portail.png` : façade occidentale.
- `outputs/v02/chevet.png` : vue du chœur et des chapelles.
- `outputs/v02/Metz_800_ans_v02.blend` : scène native Blender 4.3.2, quatre caméras et sept collections éditables. Le fichier contient tous les matériaux et objets nécessaires.

### Générer ou contrôler les fichiers
```bash
blender -b -t 8 --python src/build_v02.py
blender -b -t 2 --python src/check_v02.py
blender -b -t 8 --python src/render_view_v02.py -- nef
```

Le dernier script ne recalcule que la caméra choisie et active les lumières d'appoint de la nef lorsque nécessaire. Les options sont `exterieur`, `nef`, `portail`, `chevet`.

### Références, prudence et prochaines étapes
Consulter `docs/architecture_v02.md`. Cette scène est une étape préparatoire pour un court-métrage sur les huit siècles de ce monument. Aucun modèle, photo, texture ou vitrail d'un tiers n'est incorporé.

Dépôt public : https://github.com/y3n0-51100/metz-800-ans-de-lumiere/tree/develop-v0.2

Pas de service de calcul payant ni de PC personnel utilisé.
