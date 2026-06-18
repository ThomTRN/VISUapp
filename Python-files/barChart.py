import sqlalchemy as sa
import pandas as pd
import matplotlib.pyplot as plt
import os
import sys

# Configuration connexion SQL Server
MOT_DE_PASSE = "97exdweq"
SERVEUR = "info-mssql-etd"
UTILISATEUR = "etd07"
BASE_DE_DONNEES = "Eq7_BDSaeFinal"

# Dossier de sortie
DOSSIER_SORTIE = r"Z:\Temp\Graphiques"
if not os.path.exists(DOSSIER_SORTIE):
    os.makedirs(DOSSIER_SORTIE)


def connexionBD():
    """Établit la connexion à la base de données"""
    try:
        engine = sa.create_engine(f'mssql+pymssql://{UTILISATEUR}:{MOT_DE_PASSE}@{SERVEUR}/{BASE_DE_DONNEES}')
        conn = engine.connect()
        return conn, engine
    except Exception as e:
        print(f"Erreur de connexion : {e}")
        sys.exit(1)

# 1. BAR CHARTS
#1.1 GASPAR

#1.1.1
def graphiqueBarre_gasparParDepartement(connexion):
    """Nombre d'événements (RISQUE SEULEMENT) par département"""
    requete = """
    SELECT dept.GEO_NOM AS DEPARTEMENT_NOM, COUNT(evt.EVT_ID) AS nbEvenementsTotal
    FROM T_EVENEMENT_EVT AS evt
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS com ON evt.GEO_ID = com.GEO_ID
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS dept ON com.GEO_ID_PARENT = dept.GEO_ID
    WHERE com.GEO_ID_PARENT IS NOT NULL AND evt.PRD_ID IS NULL
    GROUP BY dept.GEO_NOM
    ORDER BY nbEvenementsTotal DESC;
    """
    
    donnees = pd.read_sql(requete, connexion)
    
    donneesPivot = donnees.pivot_table(
        index='DEPARTEMENT_NOM', 
        values='nbEvenementsTotal', 
        fill_value=0
    )
    
    #PARTIE GENERATION GRAPHIQUE
    donneesPivot = donneesPivot.sort_values(by='nbEvenementsTotal', ascending=False)
    figure, axe = plt.subplots(figsize=(12, 6))
    donneesPivot.plot(kind='bar', ax=axe)
    plt.title("Nombre d'événements (risques) par département :")
    plt.tight_layout()
    
    #PARTIE ENREGISTREMNT
    chemin = os.path.join(DOSSIER_SORTIE, 'BarChart_GASPAR_Departements.png')
    plt.savefig(chemin)
    plt.close()
    print(f"{chemin}")

#1.1.2
def graphiqueBarre_gasparParCommuneDepartement(connexion, codeDepartement):
    """Nombre d'événements (RISQUE SEULEMENT) par commune d'un département"""
    requete = f"""
    SELECT TOP 30 T_ZONE_GEOGRAPHIQUE_GEO.GEO_NOM, COUNT(T_EVENEMENT_EVT.EVT_ID) as NombreEvenements
    FROM T_EVENEMENT_EVT
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO ON T_EVENEMENT_EVT.GEO_ID = T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO PARENT ON T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID_PARENT = PARENT.GEO_ID
    WHERE T_ZONE_GEOGRAPHIQUE_GEO.GEO_TYPE = 'Commune' 
        AND PARENT.GEO_ID = {codeDepartement}
    GROUP BY T_ZONE_GEOGRAPHIQUE_GEO.GEO_NOM
    ORDER BY NombreEvenements DESC
    """
    
    donnees = pd.read_sql(requete, connexion)
    if donnees.empty:
        print(f"Aucune donnée")
        return
    
    donneesPivot = donnees.pivot_table(
        index='GEO_NOM', 
        values='NombreEvenements', 
        fill_value=0
    )
    
    donneesPivot = donneesPivot.sort_values(by='NombreEvenements', ascending=False)
    figure, axe = plt.subplots(figsize=(12, 6))
    donneesPivot.plot(kind='bar', ax=axe)
    plt.title(f"Nombre d'événements (risques) par communes du département {codeDepartement} :")
    plt.tight_layout()
    
    nomDepartement = f"Departement_{codeDepartement}"
    chemin = os.path.join(DOSSIER_SORTIE, f'BarChart_GASPAR_Communes_{nomDepartement}.png')
    plt.savefig(chemin)
    plt.close()
    print(f"{chemin}")

#1.2.1
def graphiqueBarre_meteoParDepartement(connexion, nomIndicateur, dateDéb, dateFin):
    """Valeur moyenne d'un indicateur météo par département"""
    requete = f"""
    SELECT dept.GEO_NOM AS DEPARTEMENT_NOM, AVG(msr.MSR_VALEUR) AS ValeurMoyenne
    FROM T_MESURE_MSR AS msr
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS com ON msr.GEO_ID = com.GEO_ID
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS dept ON com.GEO_ID_PARENT = dept.GEO_ID
    INNER JOIN T_INDICATEUR_IND AS ind ON msr.IND_ID = ind.IND_ID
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
    plt.title(f"Valeurs moyennes des 30 premières communes en terme de {nomIndicateur} entre {dateDéb} et {dateFin} :")
    plt.tight_layout()
    
    chemin = os.path.join(DOSSIER_SORTIE, f'BarChart_Meteo_Departements_{nomIndicateur}.png')
    plt.savefig(chemin)
    plt.close()
    print(f"{chemin}")

#1.2.2
def graphiqueBarre_catastrophesParDepartement(connexion, dateDéb, dateFin):
    """Nombre d'événements (RISQUE SEULEMENT) par département"""
    requete = """
    SELECT dept.GEO_NOM AS DEPARTEMENT_NOM, evt.EVT_VALEUR AS TypeCatastrophe, COUNT(evt.EVT_ID) AS Quantite 
    FROM T_EVENEMENT_EVT AS evt
    INNER JOIN T_INDICATEUR_IND AS ind ON evt.IND_ID = ind.IND_ID AND ind.IND_TYPE = 'Catastrophe' 
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS com ON evt.GEO_ID = com.GEO_ID 
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS dept ON com.GEO_ID_PARENT = dept.GEO_ID
    INNER JOIN T_PERIODE_PRD AS prd ON evt.PRD_ID = prd.PRD_ID 
	    AND prd.PRD_DATE_DEBUT >= '2000-01-01' 
        AND prd.PRD_DATE_DEBUT < '2026-01-01'
    GROUP BY dept.GEO_NOM, evt.EVT_VALEUR
    ORDER BY dept.GEO_NOM ASC;
    """
    
    donnees = pd.read_sql(requete, connexion)
    
    donneesPivot = donnees.pivot_table(
        index='DEPARTEMENT_NOM', 
        values='TypeCatastrophe', 
        fill_value=0
    )
    
    #PARTIE GENERATION GRAPHIQUE
    donneesPivot = donneesPivot.sort_values(by='nbEvenementsTotal', ascending=False)
    figure, axe = plt.subplots(figsize=(12, 6))
    donneesPivot.plot(kind='bar', ax=axe)
    plt.title("Nombre d'événements (risques) par département :")
    plt.tight_layout()
    
    #PARTIE ENREGISTREMNT
    chemin = os.path.join(DOSSIER_SORTIE, 'BarChart_GASPAR_Departements.png')
    plt.savefig(chemin)
    plt.close()
    print(f"{chemin}")

#1.3.1
def graphiqueBarre_qualiteAirParDepartement(connexion, nomPolluant='NO2'):
    """Indice moyen d'un polluant par département"""
    requete = f"""
    SELECT 
        TZ.GEO_NOM,
        AVG(CAST(MSR.MSR_VALEUR AS FLOAT)) as IndicesMoyen
    FROM T_MESURE_MSR MSR
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO TZ ON MSR.GEO_ID = TZ.GEO_ID
    INNER JOIN T_INDICATEUR_IND IND ON MSR.IND_ID = IND.IND_ID
    WHERE TZ.GEO_TYPE = 'Département'
        AND IND.IND_TYPE = '{nomPolluant}'
    GROUP BY TZ.GEO_NOM
    ORDER BY IndicesMoyen DESC
    """
    
    donnees = pd.read_sql(requete, connexion)
    if donnees.empty:
        print(f"Aucune donnée")
        return
    
    figure, axe = plt.subplots()
    axe.bar(donnees['GEO_NOM'], donnees['IndicesMoyen'])
    plt.tight_layout()
    
    chemin = os.path.join(DOSSIER_SORTIE, f'BarChart_AirQuality_Departements_{nomPolluant}.png')
    plt.savefig(chemin)
    plt.close()
    print(f"{chemin}")


def main():
    """Fonction principale"""
    print("\nGénération des graphiques...\n")
    
    try:
        connexion, engine = connexionBD()
        
        graphiqueBarre_gasparParDepartement(connexion)
        graphiqueBarre_gasparParCommuneDepartement(connexion, 33)
        graphiqueBarre_meteoParDepartement(connexion, 'Pluviométrie',2004,2005)
        graphiqueBarre_meteoParDepartement(connexion, 'Température moyenne',2004,2005)
        graphiqueBarre_meteoParDepartement(connexion, 'Vitesse Moyenne du vent',2004,2005)
        graphiqueBarre_meteoParDepartement(connexion, 'Hauteur de neige',2004,2005)
        graphiqueBarre_catastrophesParDepartement(connexion, 1901, 2026)
        graphiqueBarre_qualiteAirParDepartement(connexion, 'NO2')
        graphiqueBarre_qualiteAirParDepartement(connexion, 'O3')
        graphiqueBarre_qualiteAirParDepartement(connexion, 'PM10')
        
        connexion.close()
        engine.dispose()
        
        print("\nTerminé !\n")
        
    except Exception as e:
        print(f"Erreur : {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
