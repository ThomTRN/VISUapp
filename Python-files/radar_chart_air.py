import sqlalchemy as sa
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display
import os
import sys, getopt

#Connect to the SQL Server
psw = "ETD"
server = "info-mssql-etd"
user = "ETD"
database = "Eq7_BDSaeFinal_Test" #TODO: change to the current DB
args = []
sql_radar = []
labelQual = ["Niveau de NO2", "Niveau de particules fines", "Niveau de pollution de l'air", "Niveau de SO2"]
colors = ['#2b5c8f', "#F79413", "#D10404", "#0CB837"]

if (len(sys.argv) == 1):
    print("Oubliez pas les arguments...")

#Put an args to an array so we can use it later
for i in range (1, len(sys.argv)):
    args.append(sys.argv[i])

min = args[0]
max = args[1]
zone = args[2]
geoZone = args[3]
depZone = args[4]

labelZone = [zone, "Nouvelle Aquitaine"]

#Loading of data
match geoZone:
    case "Communal":
        sql_radar.append(f"""
SELECT AVG(MSR_VALEUR) as MoyenneValeur, T_INDICATEUR_IND.IND_TYPE as Categorie
FROM dbo.T_MESURE_MSR
INNER JOIN .T_INDICATEUR_IND ON dbo.T_MESURE_MSR.IND_ID = .T_INDICATEUR_IND.IND_ID
INNER JOIN dbo.T_ZONE_GEOGRAPHIQUE_GEO ON T_MESURE_MSR.GEO_ID = T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID
WHERE year(MSR_DATE) <= {max} AND year(MSR_DATE) > {min} AND T_ZONE_GEOGRAPHIQUE_GEO.GEO_NOM = '{zone}'  
AND T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID_PARENT = {depZone}
AND T_INDICATEUR_IND.IND_TYPE != 'Pluviométrie' AND T_INDICATEUR_IND.IND_TYPE != 'Orage' AND T_INDICATEUR_IND.IND_TYPE != 'Température Moyenne'
AND T_INDICATEUR_IND.IND_TYPE != 'Hauteur de Neige' AND T_INDICATEUR_IND.IND_TYPE != 'Vitesse Moyenne du vent'
GROUP BY T_INDICATEUR_IND.IND_TYPE
ORDER BY T_INDICATEUR_IND.IND_TYPE
""")
    case "Departemental":
        sql_radar.append(f"""
SELECT AVG(MSR_VALEUR) as MoyenneValeur, T_INDICATEUR_IND.IND_TYPE as Categorie
FROM dbo.T_MESURE_MSR
INNER JOIN .T_INDICATEUR_IND ON dbo.T_MESURE_MSR.IND_ID = .T_INDICATEUR_IND.IND_ID
INNER JOIN dbo.T_ZONE_GEOGRAPHIQUE_GEO ON T_MESURE_MSR.GEO_ID = T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID
WHERE year(MSR_DATE) <= {max} AND year(MSR_DATE) > {min} AND T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID_PARENT = {depZone}
AND T_INDICATEUR_IND.IND_TYPE != 'Pluviométrie' 
AND T_INDICATEUR_IND.IND_TYPE != 'Orage' AND T_INDICATEUR_IND.IND_TYPE != 'Température Moyenne' AND T_INDICATEUR_IND.IND_TYPE != 'Hauteur de Neige' 
AND T_INDICATEUR_IND.IND_TYPE != 'Vitesse Moyenne du vent'
GROUP BY T_INDICATEUR_IND.IND_TYPE
ORDER BY T_INDICATEUR_IND.IND_TYPE
  """)
    
fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))

labelZone = [zone, "Nouvelle Aquitaine"]

#Loading of data
match geoZone:
    case "Communal":
        sql_radar.append(f"""
SELECT AVG(MSR_VALEUR) as MoyenneValeur, T_INDICATEUR_IND.IND_TYPE as Categorie
FROM dbo.T_MESURE_MSR
INNER JOIN .T_INDICATEUR_IND ON dbo.T_MESURE_MSR.IND_ID = .T_INDICATEUR_IND.IND_ID
INNER JOIN dbo.T_ZONE_GEOGRAPHIQUE_GEO ON T_MESURE_MSR.GEO_ID = T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID
WHERE year(MSR_DATE) <= {max} AND year(MSR_DATE) > {min} AND T_ZONE_GEOGRAPHIQUE_GEO.GEO_NOM = '{zone}'  
AND T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID_PARENT = {depZone}
AND T_INDICATEUR_IND.IND_TYPE != 'Pluviométrie' AND T_INDICATEUR_IND.IND_TYPE != 'Orage' AND T_INDICATEUR_IND.IND_TYPE != 'Température Moyenne'
AND T_INDICATEUR_IND.IND_TYPE != 'Hauteur de Neige' AND T_INDICATEUR_IND.IND_TYPE != 'Vitesse Moyenne du vent'
GROUP BY T_INDICATEUR_IND.IND_TYPE
ORDER BY T_INDICATEUR_IND.IND_TYPE
""")
    case "Departemental":
        sql_radar.append(f"""
SELECT AVG(MSR_VALEUR) as MoyenneValeur, T_INDICATEUR_IND.IND_TYPE as Categorie
FROM dbo.T_MESURE_MSR
INNER JOIN .T_INDICATEUR_IND ON dbo.T_MESURE_MSR.IND_ID = .T_INDICATEUR_IND.IND_ID
INNER JOIN dbo.T_ZONE_GEOGRAPHIQUE_GEO ON T_MESURE_MSR.GEO_ID = T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID
WHERE year(MSR_DATE) <= {max} AND year(MSR_DATE) > {min} AND T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID_PARENT = {depZone}
AND T_INDICATEUR_IND.IND_TYPE != 'Pluviométrie' 
AND T_INDICATEUR_IND.IND_TYPE != 'Orage' AND T_INDICATEUR_IND.IND_TYPE != 'Température Moyenne' AND T_INDICATEUR_IND.IND_TYPE != 'Hauteur de Neige' 
AND T_INDICATEUR_IND.IND_TYPE != 'Vitesse Moyenne du vent'
GROUP BY T_INDICATEUR_IND.IND_TYPE
ORDER BY T_INDICATEUR_IND.IND_TYPE
  """)
    

sql_radar.append(f"""
SELECT AVG(MSR_VALEUR) as MoyenneValeur, T_INDICATEUR_IND.IND_TYPE as Categorie
FROM dbo.T_MESURE_MSR
INNER JOIN dbo.T_INDICATEUR_IND ON dbo.T_MESURE_MSR.IND_ID = .T_INDICATEUR_IND.IND_ID
INNER JOIN dbo.T_ZONE_GEOGRAPHIQUE_GEO ON T_MESURE_MSR.GEO_ID = T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID
WHERE year(MSR_DATE) <= {max} AND year(MSR_DATE) > {min} AND T_INDICATEUR_IND.IND_TYPE != 'Pluviométrie' 
AND T_INDICATEUR_IND.IND_TYPE != 'Orage' AND T_INDICATEUR_IND.IND_TYPE != 'Température Moyenne' 
AND T_INDICATEUR_IND.IND_TYPE != 'Hauteur de Neige' AND T_INDICATEUR_IND.IND_TYPE != 'Vitesse Moyenne du vent'
GROUP BY T_INDICATEUR_IND.IND_TYPE
ORDER BY T_INDICATEUR_IND.IND_TYPE
""")

fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))

#For every SQL requests
for i in range (0, len(sql_radar)): 
    engine = sa.create_engine(f'mssql+pymssql://{user}:{psw}@{server}/{database}')
    conn = engine.connect()

    #Loading the result into a dataframe
    df_radar = pd.read_sql(sql_radar[i], conn)
    conn.close()

    display(df_radar)
    categories = df_radar['Categorie'].tolist()
    values = df_radar['MoyenneValeur'].tolist()
    N = len(categories)

    #Close the circle
    values += values[:1]

    #Angles calculation
    angles = [n / float(N) * 2 * np.pi for n in range(N)]
    angles += angles[:1]

    plt.xticks(angles[:-1], labelQual, color='grey', size=11)

    #Draw the line + fill it
    ax.plot(angles, values, linewidth=2, linestyle='solid', color=colors[i], label=labelZone[i])
    ax.fill(angles, values, color=colors[i], alpha=0.25)


    
plt.title([f"Type de pollution (moyenne) à/en {zone} de {min} à {max}"], fontsize=14, fontweight='bold', pad=30)
ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))

save_folder = r"C:\Temp"
file_name = f"Graph-Radar.png"
chemin_complet = os.path.join(save_folder, file_name)
plt.savefig(chemin_complet, dpi=300, bbox_inches='tight')