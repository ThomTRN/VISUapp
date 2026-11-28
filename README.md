# VISU : visualisation des risques climatiques en Nouvelle-Aquitaine

Application de bureau qui permet d'explorer les **risques naturels**, les **catastrophes** et la **qualité de l'air** en Nouvelle-Aquitaine, à l'échelle de la **commune**, du **département** et de la **région**.

Projet réalisé dans le cadre du **projet de fin d'année** du BUT Informatique (1re année, IUT de Bordeaux, 2025-2026), en équipe de 5. La Région Nouvelle-Aquitaine y joue le rôle de **client fictif**.

---

## Fonctionnalités

L'application **VISUApp** propose trois thèmes. Pour chacun, l'utilisateur choisit une période et une zone géographique, puis le graphique est généré à la demande et peut être enregistré en PNG.

| Thème | Type de graphique | Script Python |
|---|---|---|
| Pollution de l'air (NO₂, SO₂, particules fines) | Radar : zone choisie vs moyenne régionale | `radar_chart_air.py` |
| Sinistres et catastrophes | Diagramme de Sankey | `sankey_chart.py` |
| Fréquence des catastrophes | Nuage de points | `scatterPlot.py` |

Des scripts d'analyse complètent l'application :
- `barChart.py` : diagrammes en barres (risques par département ou par commune, catastrophes, pluviométrie, température, vent, neige, qualité de l'air) ;
- `regression_lineaire.py` : statistiques descriptives et régressions linéaires.

## Données utilisées

Toutes les données proviennent de sources publiques et couvrent les 12 départements de la région (16, 17, 19, 23, 24, 33, 40, 47, 64, 79, 86, 87).

| Source | Contenu |
|---|---|
| **GASPAR** (Géorisques) | Risques recensés par commune, arrêtés de catastrophe naturelle |
| **Météo-France** | Données climatologiques quotidiennes de 1950 à 2026 : précipitations, température, vent, neige, orages |
| **Qualité de l'air** (indices régionaux) | Indices quotidiens NO₂, SO₂ et PM2.5 par commune |

---

## Fonctionnement

```
Fichiers CSV publics
        │
        ▼
cleaning.py ──────────▶ sélection des colonnes utiles + filtrage sur la Nouvelle-Aquitaine
        │
        ▼
DataFilling.py ───────▶ remplissage de la base de données SQL Server
        │
        ▼
Scripts graphiques ───▶ requêtes SQL + génération d'images PNG (Matplotlib, SankeyFlow)
        │
        ▼
VISUApp (C#) ─────────▶ lance le script Python adapté et affiche le graphique
```

## Technologies

| Rôle | Technologies |
|---|---|
| Base de données | SQL Server (modélisation MCD / MLR) |
| Traitement des données | Python, pandas, SQLAlchemy, pymssql |
| Graphiques | Matplotlib, SankeyFlow, SciPy |
| Application | C#, Windows Forms, .NET 9 |
| Gestion de projet | Git, MindView |

## Structure du dépôt

```
.
├── Gestion-de-projet/
│   ├── Plan-de-projet.pdf            # organisation, planning, répartition des rôles
│   ├── Specifications.pdf            # dossier de spécifications
│   ├── Comite-de-pilotage-2.pdf      # support du 2e comité de pilotage
│   ├── Dossier-statistiques.pdf      # analyse statistique et régressions linéaires
│   ├── Bilan-de-realisation.pdf      # bilan technique du projet
│   └── Capitalisation-experience.pdf # retour d'expérience de l'équipe
├── Python-files/
│   ├── cleaning.py              # nettoyage et filtrage des CSV
│   ├── DataFilling.Py           # remplissage de la base SQL
│   ├── barChart.py              # diagrammes en barres
│   ├── radar_chart_air.py       # radar qualité de l'air
│   ├── sankey_chart.py          # diagramme de Sankey
│   ├── scatterPlot.py           # nuage de points
│   ├── regression_lineaire.py   # régressions linéaires
│   ├── Tests.py                 # jeux de tests des diagrammes en barres
│   └── requirements.txt
└── VISUApp/                     # application Windows Forms (C#)
```

---

## Installation

> ⚠️ Le projet a été conçu pour l'environnement de l'IUT : il utilise un serveur **SQL Server interne**, inaccessible depuis l'extérieur, et l'application fonctionne **uniquement sous Windows**. Les identifiants d'accès au serveur inscrits sur certains fichiers Python sont temporaires et donc obsolètes.

### Prérequis

- Windows 10 ou 11
- Python 3
- SDK .NET 9 (pour compiler VISUApp)
- Une base SQL Server

### Dépendances Python

```bash
pip install -r Python-files/requirements.txt
```

### Données

Les fichiers CSV sources ne sont pas inclus dans le dépôt, car ils sont trop volumineux. Ils doivent être placés dans `Python-files/CSV-Files/` avant de lancer `cleaning.py` puis `DataFilling.Py`.

## Lancer les tests

Le fichier `Tests.py` vérifie les diagrammes en barres générés par `barChart.py`.

1. Dans `Tests.py`, passer à `True` la variable du test à exécuter, par exemple :

   ```python
   airQualityByDepartment = True
   ```

2. Lancer le script depuis le dossier `Python-files` :

   ```bash
   cd Python-files
   python Tests.py
   ```

3. Le script affiche dans le terminal :
   - le chemin de l'image générée (dans `C:\Temp`, par exemple `C:\Temp\BarChart_AIR_Departements_code_pm25.png`) ;
   - une description du résultat attendu.

4. Ouvrir l'image et vérifier qu'elle correspond à la description affichée.

---

## Équipe

| Membre | Contribution |
|---|---|
| Thomas Tran | Modélisation de la base (MCD / MLR), sélection des données utiles, scripts de génération des graphiques et tests |
| Ylan | Modélisation de la base, sélection des données, scripts de remplissage, régression linéaire |
| Thomas R. | Scripts de nettoyage et de remplissage de la base |
| Mouad | Scripts de génération des graphiques |
| Zakaria | Application C# (VISUApp), scripts de génération des graphiques |

La gestion de projet a été menée par toute l'équipe. Les documents produits sont disponibles dans le dossier [`Gestion-de-projet/`](Gestion-de-projet/) :

| Étape | Document |
|---|---|
| Lancement | [Plan de projet](Gestion-de-projet/Plan-de-projet.pdf) |
| Conception | [Dossier de spécifications](Gestion-de-projet/Specifications.pdf) |
| Suivi | [Support du 2e comité de pilotage](Gestion-de-projet/Comite-de-pilotage-2.pdf) |
| Analyse | [Dossier statistiques](Gestion-de-projet/Dossier-statistiques.pdf) |
| Clôture | [Bilan de réalisation](Gestion-de-projet/Bilan-de-realisation.pdf) |
| Clôture | [Fiche de capitalisation d'expérience](Gestion-de-projet/Capitalisation-experience.pdf) |

## Contexte

Projet réalisé à l'IUT de Bordeaux. Les données utilisées sont publiques ; Le client (Région Nouvelle-Aquitaine) est fictif.
