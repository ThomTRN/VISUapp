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
database = "NewClassique" #TODO: change to the current DB
args = []
sql_radar = []
colors = ['#2b5c8f', "#F79413", "#D10404", "#0CB837"]

if (len(sys.argv) == 0):
    print("Oubliez pas les arguments...")

#Put an args to an array so we can use it later
for i in range (1, len(sys.argv)):
    args.append(sys.argv[i])

#Loading of data
for i in range (0, len(args)):
    prenom = args[i].split("*")[0] #NB: Change the variables names when the DB is finalized
    nom = args[i].split("*")[1] #NB: Change the variables names when the DB is finalized.
    sql_radar.append(f"""
SELECT TypeOeuvre.libelléType AS Categorie, COUNT(Composition.codeComposition) AS NombreCompositions
FROM Musicien
INNER JOIN Composer ON Musicien.codeMusicien = Composer.codeMusicien
INNER JOIN Oeuvre ON Composer.codeOeuvre = Oeuvre.codeOeuvre
INNER JOIN Composition ON Oeuvre.codeOeuvre = Composition.codeOeuvre
INNER JOIN TypeOeuvre ON Oeuvre.codeType = TypeOeuvre.codeType
WHERE nomMusicien LIKE '%{nom}' AND prénomMusicien LIKE '%{prenom}' AND TypeOeuvre.libelléType != 'Inconnu'
GROUP BY TypeOeuvre.codeType, TypeOeuvre.libelléType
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
    values = df_radar['NombreCompositions'].tolist()
    N = len(categories)

    #Close the circle
    values += values[:1]

    #Angles calculation
    angles = [n / float(N) * 2 * np.pi for n in range(N)]
    angles += angles[:1]

    plt.xticks(angles[:-1], categories, color='grey', size=11)

    #Draw the line + fill it
    ax.plot(angles, values, linewidth=2, linestyle='solid', color=colors[i], label=args[i].replace('*', ' '))
    ax.fill(angles, values, color=colors[i], alpha=0.25)

    
plt.title("Profil des compositions de l'artiste par type d'œuvre", fontsize=14, fontweight='bold', pad=30)
ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))

save_folder = r"C:\Temp"
file_name = f"Graph-Radar.png"
chemin_complet = os.path.join(save_folder, file_name)
plt.savefig(chemin_complet, dpi=300, bbox_inches='tight')

#plt.show()