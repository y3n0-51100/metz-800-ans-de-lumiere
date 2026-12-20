# Direction artistique et plan de production

## Intention
Raconter l'édification et les métamorphoses de Saint-Étienne à échelle humaine, dans un film original de deux minutes. Le fil narratif est la lumière : d'abord elle frappe une pierre brute, puis traverse le vitrail et finit par éclairer toute la ville. Palette Jaumont (ocre doré), ardoise, gris bleuté de Lorraine, couleurs des verrières. Pas de reproduction du montage ni des fichiers d'un autre projet.

## Base documentaire vérifiée (20 décembre 2026)
- Ville de Metz — https://metz.fr/lieux/lieu-42.php : début de l'entreprise en 1220 sous Conrad de Scharfenberg, pierre de Jaumont.
- Office de tourisme — https://www.tourisme-metz.com/fr/details/838150669-cathedrale-saint-etienne : nef d'environ 42 m et environ 6 500 m² de vitraux.
- Archiprêtré — https://www.cathometz.fr/pr%C3%A9sentation-de-la-cath%C3%A9drale : réunion de deux édifices, nef et voûte, reprise du chantier au XVe siècle.
- FASAC — https://fasac.fr/cathedrales/metz/ : nef achevée vers 1380, flèche de la Mutte au XVe siècle, chœur et transept fin XVe-début XVIe, remaniements du XIXe après l'incendie de 1877.
- Office de tourisme — https://www.tourisme-metz.com/fr/groupes-scolaires/incontournables : grandes phases de construction 1220–1520, vitraux du XIIIe au XXe siècle.
- Image'Est — https://www.image-est.fr/fiche-documentaire-portail-de-la-cathedrale-metz-1442-34595-2-0.html : photographie ancienne du portail, contexte de restauration après 1877.

Ces jalons sont un point de départ. Le futur modèle détaillé devra s'appuyer sur des plans cotés, des photos dont les droits sont vérifiés et des documents d'époque. Les dates précises varient parfois selon les sources et selon ce qui est considéré comme le début ou la fin d'un chantier.

## Proposition de scénario (120 s)
| Séquence | Durée | Intention | État |
| --- | ---: | --- | --- |
| 1220 : une première pierre | 10 s | Gros plan, poussière, outils, première lumière | À développer |
| XIIIe : les premières élévations | 14 s | Piliers, tailleurs et cintres en bois | À développer |
| XIVe : la nef ascendante | 16 s | Travelling depuis le sol jusqu'à la haute voûte | À développer |
| XVe : le beffroi | 12 s | Mise en valeur de la tour de la Mutte | À développer |
| Vers 1520 : transept et chœur | 15 s | La silhouette se complète | À développer |
| 1877 : la toiture perdue | 10 s | Évocation sobre de l'incendie et restauration | À développer |
| XXe : la lumière et le verre | 15 s | Vitraux, détails et intérieur | À développer |
| Aujourd'hui : Metz | 18 s | Survol de la cathédrale et de la ville | Prototype volumétrique uniquement |
| Épilogue | 10 s | La lumière du matin traverse la nef | À développer |

## Feuille de route
1. V0 — preuve technique, géométrie originale, matériaux, rendu CPU et animation test.
2. V1 — alignement sur plans et mesures : orientation, travées, hauteurs, tours, profil du chevet, vraie implantation dans Metz. Rechercher des références en accès ouvert ; tracer les droits.
3. V2 — détails architecturaux par ensembles : pierre, sculptures, verrières, couverture, fenêtres, voûtes, intérieur. Séparer chaque époque et les versions.
4. V3 — reconstruction progressive par maçonnerie, échafaudages, levage, costumes et outils documentés. Les plans dramatisés seront signalés.
5. V4 — storyboard, cadrages, montage, tests lumière et mouvements ; tests à basse définition avant de lancer de longs rendus.
6. V5 — rendu par lots avec reprise sur interruption, son original ou licencié, génériques, documentation et export 1080p/4K selon ressources.

## Critères
Chaque scène doit rouvrir dans Blender, avoir sources et incertitudes consignées, être cohérente avec l'époque et offrir une vraie caméra 3D. Ne jamais présenter comme historique ce qui est une hypothèse artistique. Mesurer le coût réel de rendu avant d'augmenter la définition ; ne pas engager de frais supplémentaires.

## Limites techniques
Le prototype a été généré avec Blender 4.3.2 et Cycles sur CPU. Cette distribution n'a pas le débruitage OpenImageDenoise ; il est désactivé. L'animation est un aperçu basse définition, déploiement par groupes de maillages, sans foule ni assemblage pierre par pierre. Rendu 4K complet et ressources cloud longues durées non garantis.
