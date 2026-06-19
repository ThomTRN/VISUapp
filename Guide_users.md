
<h1>Guide d’utilisation à l'encontre du correcteur</h1>

<h2>I. Fichier de test</h2>

 Pour quiconque voudrait utiliser nos jeux de test sur nos scripts python de modélisation de graphe, il faudrait aller chercher le fichier `Test.py` se trouvant dans le dossier `/Python_Files` et l'executer. Si besoin plus d'information concernant ces jeux de test se trouveront dans le fichier README.txt.

<h2>II. Scripts de création et de remplissage</h2>

Les fichier en charge de nettoyer et générer des fichiers CSV propres se trouvent dans le dossier `Python_Files` dans lequel on peut trouver  `cleaning.py` et`DataFilling.py` qui vont respectivement, nettoyer et trier nos données de bases et enfin remplir notre base de donnée SQL avec ces mêmes données.

<h2>III. Modélisation des graphiques </h2>

Tout ces fichiers se trouvent directement dans le dossier `Python_Files` de l'application rendue.

<strong>Barchart.p.y</strong> : Génération de diagrammes en bâtons classiques pour comparer différentes métriques.

<strong>radar_chart_air.py</strong> : Création d'un graphique en radar, spécifiquement pensé pour la visualisation des données de la qualité de l'air.

<strong>regression_lineaire.py</strong> : Script d'analyse statistique permettant de tracer des modèles de régression linéaire.

<strong>sankey_chart.py</strong> : Génération de diagrammes de Sankey, qui sont excellents pour modéliser des répartitions ou des flux.

<strong>requirements.txt</strong> : Le fichier d'environnement listant toutes les dépendances et bibliothèques Python nécessaires au projet (comme pandas, sqlalchemy etc...) afin qu'il soit facilement installable par les utilisateurs dans le contexte des tests.
