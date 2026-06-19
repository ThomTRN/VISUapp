<<<<<<< HEAD
<<<<<<< HEAD
import sqlalchemy as sa
import pandas as pd
import matplotlib.pyplot as plt
import os
import sys

# Configuration connexion SQL Server
MDP = "97exdweq"
SERVER = "info-mssql-etd"
USER = "etd07"
DATA_BASE = "Eq7_BDSaeFinal"

# Dossier de sortie
DOSSIER_SORTIE = r"C:\Temp"
if not os.path.exists(DOSSIER_SORTIE):
    os.makedirs(DOSSIER_SORTIE)


def DBConnection():
    """Establishes the connection to the database"""
    try:
        engine = sa.create_engine(f'mssql+pymssql://{USER}:{MDP}@{SERVER}/{DATA_BASE}')
        conn = engine.connect()
        return conn, engine
    except Exception as e:
        print(f"Erreur de connexion : {e}")
        sys.exit(1)

# 2. SCATTER PLOT
#2.1 GASPAR

def scatterPlot_gasparByDepartment(connection, department, disaster, startDate, endDate):
    """Number of days of a risk for a department (in years)"""
    query = f"""
    SELECT COUNT(EVT_VALEUR) AS 'Nombre de risque', YEAR(PRD_DATE_DEBUT) as annee FROM T_EVENEMENT_EVT as evt
    INNER JOIN T_PERIODE_PRD ON evt.PRD_ID=T_PERIODE_PRD.PRD_ID AND EVT_VALEUR='{disaster}'
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS com ON evt.GEO_ID = com.GEO_ID
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS dept ON com.GEO_ID_PARENT = dept.GEO_ID
	WHERE dept.GEO_NOM = '{department}' AND T_PERIODE_PRD.PRD_DATE_DEBUT >= '{startDate}-01-01' AND T_PERIODE_PRD.PRD_DATE_FIN < '{endDate}-01-01'
    GROUP BY YEAR(PRD_DATE_DEBUT)
    ORDER BY YEAR(PRD_DATE_DEBUT) ASC
    """
    
    data = pd.read_sql(query, connection)
    
    if data.empty:
        print("Aucune donnée de risque trouvée pour la {département}.")
        return

    # PARTIE GÉNERATION DU SCATTER PLOT
    figure, axis = plt.subplots(figsize=(12, 6))
    axis.scatter(data['annee'], data['Nombre de risque'], color='orange')
    axis.plot(data['annee'], data['Nombre de risque'], color='orange')
    plt.title(f"Nombre de jours de {disaster} par année en {department} entre {startDate} et {endDate} selon données disponibles :")
    plt.xlabel("Année")
    plt.ylabel("Nombre de risque")

    axis.set_xticks(data['annee'])
    plt.xticks(rotation=90)
    axis.grid(True)
    
    plt.tight_layout()
    
    # PARTIE ENREGISTREMENT
    path = os.path.join(DOSSIER_SORTIE, f'scatterPlot_GASPAR_nb{disaster}Dépt{department}.png')
    plt.savefig(path)
    plt.close()
    print(f"Graphique enregistré : {path}")

def main():
    """Main function"""
    print("\nGénération des graphiques...\n")
    
    try:
        connection, engine = DBConnection()
        
        scatterPlot_gasparByDepartment(connection, "Gironde", "Sécheresse", 1980, 2000)
        
        connection.close()
        engine.dispose()
        
        print("\nTerminé !\n")
        
    except Exception as e:
        print(f"Erreur : {e}\n")
        sys.exit(1)

if __name__ == "__main__":
<<<<<<< HEAD
    main()
=======
    main()
=======
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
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
args = []



if (len(sys.argv) == 1):
    print("Oubliez pas les arguments...")

#Put an args to an array so we can use it later
for i in range (1, len(sys.argv)):
    args.append(sys.argv[i])


département = args[0]
catastrophe = args[1]
dateDéb = args[2]
dateFin = args[3]

# Dossier de sortie
DOSSIER_SORTIE = r"C:\Temp"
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

# 2. SCATTER PLOT
#2.1 GASPAR

def scatterPlot_gasparParDepartement(connexion, département,catastrophe, dateDéb, dateFin):
    """nombre de jours d'un risque pour un départemenrt (en années)"""
    requete = f"""
    SELECT COUNT(EVT_VALEUR) AS 'Nombre de risque', YEAR(PRD_DATE_DEBUT) as annee FROM T_EVENEMENT_EVT as evt
    INNER JOIN T_PERIODE_PRD ON evt.PRD_ID=T_PERIODE_PRD.PRD_ID AND EVT_VALEUR='{catastrophe}'
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS com ON evt.GEO_ID = com.GEO_ID
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS dept ON com.GEO_ID_PARENT = dept.GEO_ID
	WHERE dept.GEO_NOM = '{département}' AND T_PERIODE_PRD.PRD_DATE_DEBUT >= '{dateDéb}-01-01' AND T_PERIODE_PRD.PRD_DATE_FIN < '{dateFin}-01-01'
    GROUP BY YEAR(PRD_DATE_DEBUT)
    ORDER BY YEAR(PRD_DATE_DEBUT) ASC
    """
    
    donnees = pd.read_sql(requete, connexion)
    
    if donnees.empty:
        print(f"Aucune donnée de risque trouvée pour la {département} pour le risque {catastrophe}.")
        return

    # PARTIE GÉNERATION DU SCATTER PLOT
    figure, axe = plt.subplots(figsize=(12, 6))
    axe.scatter(donnees['annee'], donnees['Nombre de risque'], color='orange')
    axe.plot(donnees['annee'], donnees['Nombre de risque'], color='orange')
    plt.title(f"Nombre de jours de {catastrophe} par année en {département} entre {dateDéb} et {dateFin} selon données disponibles :")
    plt.xlabel("Année")
    plt.ylabel("Nombre de risque")

    axe.set_xticks(donnees['annee'])
    plt.xticks(rotation=90)
    axe.grid(True)
    
    plt.tight_layout()
    
    # PARTIE ENREGISTREMENT
    chemin = os.path.join(DOSSIER_SORTIE, f'scatterPlot.png')
    plt.savefig(chemin)
    plt.close()
    print(f"Graphique enregistré : {chemin}")

def main():
    """Fonction principale"""
    print("\nGénération des graphiques...\n")
    
    try:
        connexion, engine = connexionBD()
        
        scatterPlot_gasparParDepartement(connexion, département, catastrophe, dateDéb, dateFin)
        
        connexion.close()
        engine.dispose()
        
        print("\nTerminé !\n")
        
    except Exception as e:
        print(f"Erreur : {e}\n")
        sys.exit(1)

if __name__ == "__main__":
    main()
<<<<<<< HEAD
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
>>>>>>> 70bc9fbe0d312a0c81bdb8de1f34da2c49c29459
