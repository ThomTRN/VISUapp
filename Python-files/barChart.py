import sqlalchemy as sa
import pandas as pd
import matplotlib.pyplot as plt
import os
import sys

# Configuration connexion SQL Server
<<<<<<< HEAD
<<<<<<< HEAD
PASSWORD = "97exdweq"
SERVER = "info-mssql-etd"
USER = "etd07"
DATABASE = "Eq7_BDSaeFinal"

# Dossier de sortie
OUTPUT_DIRECTORY = r"C:\Temp"
if not os.path.exists(OUTPUT_DIRECTORY):
    os.makedirs(OUTPUT_DIRECTORY)


def DBConnection():
    """Establishes the connection to the database"""
    try:
        engine = sa.create_engine(f'mssql+pymssql://{USER}:{PASSWORD}@{SERVER}/{DATABASE}')
=======
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
MOT_DE_PASSE = "97exdweq"
SERVEUR = "info-mssql-etd"
UTILISATEUR = "etd07"
BASE_DE_DONNEES = "Eq7_BDSaeFinal"

# Dossier de sortie
DOSSIER_SORTIE = r"C:\Temp"
if not os.path.exists(DOSSIER_SORTIE):
    os.makedirs(DOSSIER_SORTIE)


def connexionBD():
    """Établit la connexion à la base de données"""
    try:
        engine = sa.create_engine(f'mssql+pymssql://{UTILISATEUR}:{MOT_DE_PASSE}@{SERVEUR}/{BASE_DE_DONNEES}')
<<<<<<< HEAD
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
        conn = engine.connect()
        return conn, engine
    except Exception as e:
        print(f"Erreur de connexion : {e}")
        sys.exit(1)

#------------------------------------
#1.1 GASPAR
#------------------------------------

#1.1.1
<<<<<<< HEAD
<<<<<<< HEAD
def barChart_gasparByDepartment(connection):
    """Number of events (RISK ONLY) by department"""
    query = """
=======
def graphiqueBarre_gasparParDepartement(connexion):
    """Nombre d'événements (RISQUE SEULEMENT) par département"""
    requete = """
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
def graphiqueBarre_gasparParDepartement(connexion):
    """Nombre d'événements (RISQUE SEULEMENT) par département"""
    requete = """
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    SELECT dept.GEO_NOM AS DEPARTEMENT_NOM, COUNT(evt.EVT_ID) AS nbEvenementsTotal
    FROM T_EVENEMENT_EVT AS evt
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS com ON evt.GEO_ID = com.GEO_ID
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS dept ON com.GEO_ID_PARENT = dept.GEO_ID
    WHERE com.GEO_ID_PARENT IS NOT NULL AND evt.PRD_ID IS NULL
    GROUP BY dept.GEO_NOM
    ORDER BY nbEvenementsTotal DESC;
    """
    
<<<<<<< HEAD
<<<<<<< HEAD
    data = pd.read_sql(query, connection)
    if data.empty:
        print(f"Aucune donnée")
        return
    
    pivotData = data.pivot_table(
=======
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    donnees = pd.read_sql(requete, connexion)
    if donnees.empty:
        print(f"Aucune donnée")
        return
    
    donneesPivot = donnees.pivot_table(
<<<<<<< HEAD
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
        index='DEPARTEMENT_NOM', 
        values='nbEvenementsTotal', 
        fill_value=0
    )
    
    #PARTIE GENERATION GRAPHIQUE
<<<<<<< HEAD
<<<<<<< HEAD
    pivotData = pivotData.sort_values(by='nbEvenementsTotal', ascending=False)
    figure, axis = plt.subplots(figsize=(12, 6))
    pivotData.plot(kind='bar', ax=axis)
=======
    donneesPivot = donneesPivot.sort_values(by='nbEvenementsTotal', ascending=False)
    figure, axe = plt.subplots(figsize=(12, 6))
    donneesPivot.plot(kind='bar', ax=axe)
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
    donneesPivot = donneesPivot.sort_values(by='nbEvenementsTotal', ascending=False)
    figure, axe = plt.subplots(figsize=(12, 6))
    donneesPivot.plot(kind='bar', ax=axe)
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    plt.title("Nombre d'événements (risques) par département :")
    plt.tight_layout()
    
    #PARTIE ENREGISTREMNT
<<<<<<< HEAD
<<<<<<< HEAD
    path = os.path.join(OUTPUT_DIRECTORY, 'BarChart_GASPAR_NbEvenementsParDepartement.png')
    plt.savefig(path)
    plt.close()
    print(f"{path}")

#1.1.2
def barChart_gasparByMunicipalityDepartment(connection, departmentCode):
    """Number of events (RISK ONLY) by municipality of a department"""
    query = f"""
=======
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    chemin = os.path.join(DOSSIER_SORTIE, 'BarChart_GASPAR_NbEvenementsParDepartement.png')
    plt.savefig(chemin)
    plt.close()
    print(f"{chemin}")

#1.1.2
def graphiqueBarre_gasparParCommuneDepartement(connexion, codeDepartement):
    """Nombre d'événements (RISQUE SEULEMENT) par commune d'un département"""
    requete = f"""
<<<<<<< HEAD
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    SELECT TOP 30 T_ZONE_GEOGRAPHIQUE_GEO.GEO_NOM, COUNT(T_EVENEMENT_EVT.EVT_ID) as NombreEvenements
    FROM T_EVENEMENT_EVT
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO ON T_EVENEMENT_EVT.GEO_ID = T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO PARENT ON T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID_PARENT = PARENT.GEO_ID
    WHERE T_ZONE_GEOGRAPHIQUE_GEO.GEO_TYPE = 'Commune' 
<<<<<<< HEAD
<<<<<<< HEAD
        AND PARENT.GEO_ID = {departmentCode}
=======
        AND PARENT.GEO_ID = {codeDepartement}
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
        AND PARENT.GEO_ID = {codeDepartement}
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    GROUP BY T_ZONE_GEOGRAPHIQUE_GEO.GEO_NOM
    ORDER BY NombreEvenements DESC
    """
    
<<<<<<< HEAD
<<<<<<< HEAD
    data = pd.read_sql(query, connection)
    if data.empty:
        print(f"Aucune donnée")
        return
    
    pivotData = data.pivot_table(
=======
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    donnees = pd.read_sql(requete, connexion)
    if donnees.empty:
        print(f"Aucune donnée")
        return
    
    donneesPivot = donnees.pivot_table(
<<<<<<< HEAD
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
        index='GEO_NOM', 
        values='NombreEvenements', 
        fill_value=0
    )
    
<<<<<<< HEAD
<<<<<<< HEAD
    pivotData = pivotData.sort_values(by='NombreEvenements', ascending=False)
    figure, axis = plt.subplots(figsize=(12, 6))
    pivotData.plot(kind='bar', ax=axis)
    plt.title(f"Nombre d'événements (risques) des 30 premières communes du département {departmentCode} :")
    plt.tight_layout()
    
    departmentName = f"Departement_{departmentCode}"
    path = os.path.join(OUTPUT_DIRECTORY, f'BarChart_GASPAR_NbEvenementsParCommunes_{departmentName}.png')
    plt.savefig(path)
    plt.close()
    print(f"{path}")

#1.1.3
def barChart_disastersByDepartment(connection, startDate, endDate):
    """Number of events (RISK ONLY) by department"""
    query = f"""
=======
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    donneesPivot = donneesPivot.sort_values(by='NombreEvenements', ascending=False)
    figure, axe = plt.subplots(figsize=(12, 6))
    donneesPivot.plot(kind='bar', ax=axe)
    plt.title(f"Nombre d'événements (risques) des 30 premières communes du département {codeDepartement} :")
    plt.tight_layout()
    
    nomDepartement = f"Departement_{codeDepartement}"
    chemin = os.path.join(DOSSIER_SORTIE, f'BarChart_GASPAR_NbEvenementsParCommunes_{nomDepartement}.png')
    plt.savefig(chemin)
    plt.close()
    print(f"{chemin}")

#1.1.3
def graphiqueBarre_catastrophesParDepartement(connexion, dateDéb, dateFin):
    """Nombre d'événements (RISQUE SEULEMENT) par département"""
    requete = f"""
<<<<<<< HEAD
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    SELECT dept.GEO_NOM AS DEPARTEMENT_NOM, evt.EVT_VALEUR AS TypeCatastrophe, COUNT(evt.EVT_ID) AS Quantite 
    FROM T_EVENEMENT_EVT AS evt
    INNER JOIN T_INDICATEUR_IND AS ind ON evt.IND_ID = ind.IND_ID AND ind.IND_TYPE = 'Catastrophe' 
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS com ON evt.GEO_ID = com.GEO_ID 
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS dept ON com.GEO_ID_PARENT = dept.GEO_ID
    INNER JOIN T_PERIODE_PRD AS prd ON evt.PRD_ID = prd.PRD_ID 
<<<<<<< HEAD
<<<<<<< HEAD
        AND prd.PRD_DATE_DEBUT >= '{startDate}' 
        AND prd.PRD_DATE_DEBUT <= '{endDate}'
=======
        AND prd.PRD_DATE_DEBUT >= '{dateDéb}' 
        AND prd.PRD_DATE_DEBUT <= '{dateFin}'
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
        AND prd.PRD_DATE_DEBUT >= '{dateDéb}' 
        AND prd.PRD_DATE_DEBUT <= '{dateFin}'
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    GROUP BY dept.GEO_NOM, evt.EVT_VALEUR
    ORDER BY dept.GEO_NOM ASC;
    """
    
<<<<<<< HEAD
<<<<<<< HEAD
    data = pd.read_sql(query, connection)
    if data.empty:
        print("Aucune donnée disponible pour cette période.")
        return
    
    pivotData = data.pivot_table(
=======
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    donnees = pd.read_sql(requete, connexion)
    if donnees.empty:
        print("Aucune donnée disponible pour cette période.")
        return
    
    donneesPivot = donnees.pivot_table(
<<<<<<< HEAD
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
        index='DEPARTEMENT_NOM', 
        columns='TypeCatastrophe', 
        values='Quantite', 
        fill_value=0
    )
    
    # PARTIE GENERATION GRAPHIQUE
<<<<<<< HEAD
<<<<<<< HEAD
    figure, axis = plt.subplots(figsize=(14, 7))
    pivotData.plot(kind='bar', ax=axis, width=0.8)
    
    plt.title(f"Le type d'évènement par département entre {startDate} et {endDate}")
    plt.xticks(rotation=45)
    plt.yticks(fontsize=11)
    axis.yaxis.grid(True)
    axis.legend(loc='upper center', ncol=4)
    plt.tight_layout()
    
    # PARTIE ENREGISTREMENT
    path = os.path.join(OUTPUT_DIRECTORY, 'BarChart_GASPAR_CatastrophesParDepartement.png')
    plt.savefig(path)
    plt.close()
    print(f"{path}")
=======
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    figure, axe = plt.subplots(figsize=(14, 7))
    donneesPivot.plot(kind='bar', ax=axe, width=0.8)
    
    plt.title(f"Le type d'évènement par département entre {dateDéb} et {dateFin}")
    plt.xticks(rotation=45)
    plt.yticks(fontsize=11)
    axe.yaxis.grid(True)
    axe.legend(loc='upper center', ncol=4)
    plt.tight_layout()
    
    # PARTIE ENREGISTREMENT
    chemin = os.path.join(DOSSIER_SORTIE, 'BarChart_GASPAR_CatastrophesParDepartement.png')
    plt.savefig(chemin)
    plt.close()
    print(f"{chemin}")
<<<<<<< HEAD
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883

#------------------------------------
# 1.2. METEO
#------------------------------------
#1.2.1
<<<<<<< HEAD
<<<<<<< HEAD
def barChart_weatherByDepartment(connection, indicatorName, startDate, endDate):
    """Average value of a weather indicator by department"""
    query = f"""
=======
def graphiqueBarre_meteoParDepartement(connexion, nomIndicateur, dateDéb, dateFin):
    """Valeur moyenne d'un indicateur météo par département"""
    requete = f"""
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
def graphiqueBarre_meteoParDepartement(connexion, nomIndicateur, dateDéb, dateFin):
    """Valeur moyenne d'un indicateur météo par département"""
    requete = f"""
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    SELECT dept.GEO_NOM AS DEPARTEMENT_NOM, AVG(msr.MSR_VALEUR) AS ValeurMoyenne
    FROM T_MESURE_MSR AS msr
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS com ON msr.GEO_ID = com.GEO_ID
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS dept ON com.GEO_ID_PARENT = dept.GEO_ID
    INNER JOIN T_INDICATEUR_IND AS ind ON msr.IND_ID = ind.IND_ID
<<<<<<< HEAD
<<<<<<< HEAD
    WHERE dept.GEO_TYPE = 'Departement' AND ind.IND_TYPE = '{indicatorName}' AND msr.MSR_DATE >= '{startDate}-01-01' AND msr.MSR_DATE <= '{endDate}-01-01'
    GROUP BY dept.GEO_NOM 
    ORDER BY ValeurMoyenne DESC;
    """
    data = pd.read_sql(query, connection)

    unitQuery = f"""
    SELECT IND_UNITE FROM T_INDICATEUR_IND
    WHERE IND_TYPE = '{indicatorName}'    
    """
    unitData = pd.read_sql(unitQuery, connection)["IND_UNITE"][0]
    
    if data.empty:
        print(f"Aucune donnée")
        return
    
    figure, axis = plt.subplots(figsize=(12, 6))
    axis.legend(["DEPARTEMENT_NOM"], title=f"{indicatorName} en {unitData}")
    axis.bar(data['DEPARTEMENT_NOM'], data['ValeurMoyenne'])
    plt.xticks(rotation=90, ha='center')
    plt.title(f"Valeurs moyennes des départements en terme de {indicatorName} entre {startDate} et {endDate} :")
    plt.tight_layout()
    
    path = os.path.join(OUTPUT_DIRECTORY, f'BarChart_METEO_Departements_{indicatorName}.png')
    plt.savefig(path)
    plt.close()
    print(f"{path}")

#1.2.2
def barChart_weatherByMunicipalityDepartment(connection, departmentCode, indicatorName, startDate, endDate):
    """Average value of a weather indicator by municipality of a department"""
    query = f"""
=======
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    WHERE dept.GEO_TYPE = 'Departement' AND ind.IND_TYPE = '{nomIndicateur}' AND msr.MSR_DATE >= '{dateDéb}-01-01' AND msr.MSR_DATE <= '{dateFin}-01-01'
    GROUP BY dept.GEO_NOM 
    ORDER BY ValeurMoyenne DESC;
    """
    donnees = pd.read_sql(requete, connexion)

    requeteUnite = f"""
    SELECT IND_UNITE FROM T_INDICATEUR_IND
    WHERE IND_TYPE = '{nomIndicateur}'    
    """
    donneesUnite = pd.read_sql(requeteUnite, connexion)["IND_UNITE"][0]
    
    if donnees.empty:
        print(f"Aucune donnée")
        return
    
    figure, axe = plt.subplots(figsize=(12, 6))
    axe.legend(["DEPARTEMENT_NOM"], title=f"{nomIndicateur} en {donneesUnite}")
    axe.bar(donnees['DEPARTEMENT_NOM'], donnees['ValeurMoyenne'])
    plt.xticks(rotation=90, ha='center')
    plt.title(f"Valeurs moyennes des départements en terme de {nomIndicateur} entre {dateDéb} et {dateFin} :")
    plt.tight_layout()
    
    chemin = os.path.join(DOSSIER_SORTIE, f'BarChart_METEO_Departements_{nomIndicateur}.png')
    plt.savefig(chemin)
    plt.close()
    print(f"{chemin}")

#1.2.2
def graphiqueBarre_meteoParCommuneDepartement(connexion, codeDepartement, nomIndicateur, dateDéb, dateFin):
    """Valeur moyenne d'un indicateur météo par commune d'un département"""
    requete = f"""
<<<<<<< HEAD
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    SELECT TOP 30 com.GEO_NOM AS COMMUNE_NOM, AVG(msr.MSR_VALEUR) AS ValeurMoyenne
    FROM T_MESURE_MSR AS msr
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS com ON msr.GEO_ID = com.GEO_ID
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS dept ON com.GEO_ID_PARENT = dept.GEO_ID
    INNER JOIN T_INDICATEUR_IND AS ind ON msr.IND_ID = ind.IND_ID
<<<<<<< HEAD
<<<<<<< HEAD
    WHERE com.GEO_TYPE = 'Commune' AND dept.GEO_ID = '{departmentCode}' AND ind.IND_TYPE = '{indicatorName}' AND msr.MSR_DATE >= '{startDate}-01-01' AND msr.MSR_DATE <= '{endDate}-01-01'
    GROUP BY com.GEO_NOM 
    ORDER BY ValeurMoyenne DESC;
    """
    data = pd.read_sql(query, connection)

    unitQuery = f"""
    SELECT IND_UNITE FROM T_INDICATEUR_IND
    WHERE IND_TYPE = '{indicatorName}'    
    """
    unitData = pd.read_sql(unitQuery, connection)["IND_UNITE"][0]
    
    if data.empty:
        print(f"Aucune donnée")
        return
    
    figure, axis = plt.subplots(figsize=(12, 6))
    axis.legend(["COMMUNE_NOM"], title=f"{indicatorName} en {unitData}")
    axis.bar(data['COMMUNE_NOM'], data['ValeurMoyenne'])
    plt.xticks(rotation=90, ha='center')
    plt.title(f"Valeurs moyennes des 30 premières communes en terme de {indicatorName} entre {startDate} et {endDate} :")
    plt.tight_layout()
    
    path = os.path.join(OUTPUT_DIRECTORY, f'BarChart_METEO_Departement_{departmentCode}_{indicatorName}.png')
    plt.savefig(path)
    plt.close()
    print(f"{path}")
=======
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    WHERE com.GEO_TYPE = 'Commune' AND dept.GEO_ID = '{codeDepartement}' AND ind.IND_TYPE = '{nomIndicateur}' AND msr.MSR_DATE >= '{dateDéb}-01-01' AND msr.MSR_DATE <= '{dateFin}-01-01'
    GROUP BY com.GEO_NOM 
    ORDER BY ValeurMoyenne DESC;
    """
    donnees = pd.read_sql(requete, connexion)

    requeteUnite = f"""
    SELECT IND_UNITE FROM T_INDICATEUR_IND
    WHERE IND_TYPE = '{nomIndicateur}'    
    """
    donneesUnite = pd.read_sql(requeteUnite, connexion)["IND_UNITE"][0]
    
    if donnees.empty:
        print(f"Aucune donnée")
        return
    
    figure, axe = plt.subplots(figsize=(12, 6))
    axe.legend(["COMMUNE_NOM"], title=f"{nomIndicateur} en {donneesUnite}")
    axe.bar(donnees['COMMUNE_NOM'], donnees['ValeurMoyenne'])
    plt.xticks(rotation=90, ha='center')
    plt.title(f"Valeurs moyennes des 30 premières communes en terme de {nomIndicateur} entre {dateDéb} et {dateFin} :")
    plt.tight_layout()
    
    chemin = os.path.join(DOSSIER_SORTIE, f'BarChart_METEO_Departement_{codeDepartement}_{nomIndicateur}.png')
    plt.savefig(chemin)
    plt.close()
    print(f"{chemin}")
<<<<<<< HEAD
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883

#------------------------------------
# 1.3 QUALITE AIR
#------------------------------------

#1.3.1
<<<<<<< HEAD
<<<<<<< HEAD
def barChart_airQualityByMunicipalityDepartment(connection, pollutantName, departmentCode, threshold, startDate, endDate):
    """Average index of a pollutant by department"""
    query = f"""
=======
def graphiqueBarre_qualiteAirParDepartement(connexion, nomPolluant, codeDepartement, seuil, dateDéb, dateFin):
    """Indice moyen d'un polluant par département"""
    requete = f"""
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
def graphiqueBarre_qualiteAirParDepartement(connexion, nomPolluant, codeDepartement, seuil, dateDéb, dateFin):
    """Indice moyen d'un polluant par département"""
    requete = f"""
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    SELECT TOP 30 com.GEO_NOM AS COMMUNE_NOM, COUNT(msr.MSR_ID) AS NbJoursDepassement
    FROM T_MESURE_MSR AS msr
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS com ON msr.GEO_ID = com.GEO_ID
    INNER JOIN T_INDICATEUR_IND AS ind ON msr.IND_ID = ind.IND_ID
    WHERE com.GEO_TYPE = 'commune'
<<<<<<< HEAD
<<<<<<< HEAD
    AND com.GEO_ID_PARENT = '{departmentCode}'
    AND ind.IND_TYPE = '{pollutantName}'
    AND msr.MSR_VALEUR >= {threshold}
    AND msr.MSR_DATE >= '{startDate}-01-01'
    AND msr.MSR_DATE <= '{endDate}-01-01'
=======
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    AND com.GEO_ID_PARENT = '{codeDepartement}'
    AND ind.IND_TYPE = '{nomPolluant}'
    AND msr.MSR_VALEUR >= {seuil}
    AND msr.MSR_DATE >= '{dateDéb}-01-01'
    AND msr.MSR_DATE <= '{dateFin}-01-01'
<<<<<<< HEAD
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    GROUP BY com.GEO_NOM
    ORDER BY NbJoursDepassement DESC;
    """
    
<<<<<<< HEAD
<<<<<<< HEAD
    data = pd.read_sql(query, connection)
    if data.empty:
        print(f"Aucune donnée ou aucune valeur trouvée entre {startDate} et {endDate}")
        return
    
    
    figure, axis = plt.subplots(figsize=(12,6))
    axis.legend(["COMMUNE_NOM"])
    axis.bar(data['COMMUNE_NOM'], data['NbJoursDepassement'])
    plt.title(f"Nombre de jours où le {pollutantName} dépasse {threshold} entre {startDate} et {endDate}")
    plt.xticks(rotation=90)
    plt.tight_layout()
    
    path = os.path.join(OUTPUT_DIRECTORY, f'BarChart_AIR_Departements_{pollutantName}.png')
    plt.savefig(path)
    plt.close()
    print(f"{path}")


def main():
    """Main function"""
    print("\nGénération des graphiques...\n")
    connection, engine = DBConnection()
        
    barChart_gasparByDepartment(connection)
    barChart_gasparByMunicipalityDepartment(connection, 33)
    barChart_disastersByDepartment(connection, 1901, 2026)

    barChart_weatherByDepartment(connection, 'Pluviométrie', 2004, 2005)
    barChart_weatherByDepartment(connection, 'Température moyenne', 2004, 2005)
    barChart_weatherByDepartment(connection, 'Vitesse Moyenne du vent', 2004, 2005)
    barChart_weatherByDepartment(connection, 'Hauteur de neige', 2004, 2005)
    barChart_weatherByMunicipalityDepartment(connection, "33", 'Pluviométrie', 2004, 2010)
    barChart_weatherByMunicipalityDepartment(connection, "33", 'Température moyenne', 2004, 2010)
    barChart_weatherByMunicipalityDepartment(connection, "33", 'Vitesse Moyenne du vent', 2004, 2010)
    barChart_weatherByMunicipalityDepartment(connection, "33", 'Hauteur de neige', 2004, 2010)

    barChart_airQualityByMunicipalityDepartment(connection, 'code_no2', "33", 3, 1901, 2026)
    barChart_airQualityByMunicipalityDepartment(connection, 'code_pm25', "24", 2, 2000, 2026)
    
    connection.close()
=======
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    donnees = pd.read_sql(requete, connexion)
    if donnees.empty:
        print(f"Aucune donnée ou aucune valeur trouvée entre {dateDéb} et {dateFin}")
        return
    
    
    figure, axe = plt.subplots(figsize=(12,6))
    axe.legend(["COMMUNE_NOM"])
    axe.bar(donnees['COMMUNE_NOM'], donnees['NbJoursDepassement'])
    plt.title(f"Nombre de jours où le {nomPolluant} dépasse {seuil} entre {dateDéb} et {dateFin}")
    plt.xticks(rotation=90)
    plt.tight_layout()
    
    chemin = os.path.join(DOSSIER_SORTIE, f'BarChart_AIR_Departements_{nomPolluant}.png')
    plt.savefig(chemin)
    plt.close()
    print(f"{chemin}")


def main():
    """Fonction principale"""
    print("\nGénération des graphiques...\n")
    connexion, engine = connexionBD()
        
    graphiqueBarre_gasparParDepartement(connexion)
    graphiqueBarre_gasparParCommuneDepartement(connexion, 33)
    graphiqueBarre_catastrophesParDepartement(connexion, 1901, 2026)

    graphiqueBarre_meteoParDepartement(connexion, 'Pluviométrie',2004,2005)
    graphiqueBarre_meteoParDepartement(connexion, 'Température moyenne',2004,2005)
    graphiqueBarre_meteoParDepartement(connexion, 'Vitesse Moyenne du vent',2004,2005)
    graphiqueBarre_meteoParDepartement(connexion, 'Hauteur de neige',2004,2005)
    graphiqueBarre_meteoParCommuneDepartement(connexion, "33", 'Pluviométrie',2004,2010)
    graphiqueBarre_meteoParCommuneDepartement(connexion, "33", 'Température moyenne',2004,2010)
    graphiqueBarre_meteoParCommuneDepartement(connexion, "33", 'Vitesse Moyenne du vent',2004,2010)
    graphiqueBarre_meteoParCommuneDepartement(connexion, "33", 'Hauteur de neige',2004,2010)

    graphiqueBarre_qualiteAirParDepartement(connexion, 'code_no2', "33", 3, 1901, 2026)
    graphiqueBarre_qualiteAirParDepartement(connexion, 'code_pm25', "24", 2, 2000, 2026)
        
    connexion.close()
<<<<<<< HEAD
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
    engine.dispose()
        
    print("\nTerminé !\n")


if __name__ == "__main__":
<<<<<<< HEAD
<<<<<<< HEAD
    main()
=======
    main()
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
    main()
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
