# Python et machine learning

Entre 2014 et 2018, avant son arrivée à l’ENSAIT, Kim Phuc Tran a révisé et achevé l’ensemble de ses supports d’enseignement. C’est en **2017–2018** qu’il a conçu et enseigné ce cours à l’Université Bretagne Sud, en troisième année de licence, pour 24 heures de travaux dirigés. En décembre 2026, il a effectué une dernière relecture, actualisé certains exemples et travaux pratiques Python pour tenir compte de l’état des connaissances, puis rendu les supports publics. [Historique](../HISTORY.md)

Kim Phuc Tran a assuré des enseignements à l’UBS de décembre 2017 à août 2018. Ces travaux dirigés s’inscrivent dans un parcours pédagogique commencé en 2009 par des cours de mathématiques pour l’ingénieur et d’automatique au Vietnam. Il a rejoint l’ENSAIT en septembre 2018. [Bilan des enseignements, §1.2.1 (PDF)](https://hal.science/tel-05637341v1/document#page=23)

Le [diaporama en français](https://cdn.jsdelivr.net/gh/kimphuctran/machine-learning-ubs@d8ad2ad01aa6325c2ea369e0e73332caf1366fb8/slides/Diaporama_FR.pdf) accompagne les séances. Les [notes de cours en anglais](https://cdn.jsdelivr.net/gh/kimphuctran/machine-learning-ubs@d8ad2ad01aa6325c2ea369e0e73332caf1366fb8/edition/Machine_Learning_UBS.pdf) développent les calculs et contiennent les exercices corrigés. Pour commencer, exécuter le [premier exemple NumPy](../labs/00_python.py) et vérifier à la main l’erreur de prédiction sur le quatrième échantillon.

[Télécharger le cours en anglais (PDF)](https://github.com/kimphuctran/machine-learning-ubs/raw/d8ad2ad01aa6325c2ea369e0e73332caf1366fb8/edition/Machine_Learning_UBS.pdf) · [Télécharger le diaporama en français (PDF)](https://github.com/kimphuctran/machine-learning-ubs/raw/d8ad2ad01aa6325c2ea369e0e73332caf1366fb8/slides/Diaporama_FR.pdf)

| Travaux pratiques | Question à traiter |
|---|---|
| [Régression ridge](../labs/01_regression.py) | Des sondes corrélées donnent-elles des coefficients interprétables ? |
| [Classification](../labs/02_classification.py) | Comment évaluer un classifieur si une classe est minoritaire ? |
| [Forêt et réseau neuronal](../labs/03_trees_and_networks.py) | Quel modèle retenir sur les plis de validation pour reconnaître des chiffres ? |
| [ACP et partitionnement](../labs/04_pca_clustering.py) | Les régimes simulés se retrouvent-ils dans les groupes appris ? |
| [Projet de contrôle textile](../capstone/README.md) | Quels rouleaux inspecter si laisser passer un défaut coûte huit fois plus qu’une fausse alerte ? |

Les [consignes de TP](../labs/README.md) donnent les résultats de référence. Les [instructions d’installation et le programme des séances](../README.md) sont disponibles à la racine du dépôt.

## Du signal industriel à la décision

Les travaux de 2016 sur la surveillance des rapports de qualité et le projet éolien mené à Grenoble en 2016–2017 éclairent deux questions du cours : comment propager une erreur de mesure et comment reconnaître un défaut si la vitesse change ? L’édition 2026 reprend ces questions sur des données simulées, puis examine dans le cadre HCLM quelles preuves et quelle autorité sont nécessaires pour modifier une règle d’inspection. [Étude de surveillance](../lectures/09-industrial-monitoring.md) · [Cas de vibration](../cases/vibration.md) · [Audit de la décision](../lectures/10-governed-updates.md)
