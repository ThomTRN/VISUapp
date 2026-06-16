import sqlalchemy as sa
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display
import os
import sys, getopt
from sankeyflow import Sankey


#Connect to the SQL Server
psw = "ETD"
server = "info-mssql-etd"
user = "ETD"
database = "NewClassique" #TODO: change to the current DB
sql_sankey = """"""


#Put an args to a string so we can use it later
type = sys.argv[1]

#Loading of data
sql_sankey = f"""
SELECT TypeOeuvre.libelléType AS Categorie, COUNT(Composition.codeComposition) AS NombreCompositions, prénomMusicien, nomMusicien
FROM Musicien
INNER JOIN Composer ON Musicien.codeMusicien = Composer.codeMusicien
INNER JOIN Oeuvre ON Composer.codeOeuvre = Oeuvre.codeOeuvre
INNER JOIN Composition ON Oeuvre.codeOeuvre = Composition.codeOeuvre
INNER JOIN TypeOeuvre ON Oeuvre.codeType = TypeOeuvre.codeType
WHERE TypeOeuvre.libelléType = '{type}'
GROUP BY TypeOeuvre.codeType, TypeOeuvre.libelléType, nomMusicien, prénomMusicien
"""
    

engine = sa.create_engine(f'mssql+pymssql://{user}:{psw}@{server}/{database}')
conn = engine.connect()

#Loading the result into a dataframe
df_sankey = pd.read_sql(sql_sankey, conn)
conn.close()

display(df_sankey)

values = df_sankey['NombreCompositions'].tolist()
name = df_sankey['prénomMusicien'].tolist()
lastName = df_sankey['nomMusicien'].tolist()
total = sum(values)

plt.figure(figsize=(20, 10), dpi=144)
nodes = [
    [(type, sum(values))],
]

musicians_layer = []

for i in range(0, len(values)):
    nom_complet = f"{name[i]} {lastName[i]}"
    musicians_layer.append((nom_complet, values[i]))

nodes.append(musicians_layer)

flows = []

for i in range(0, len(values)):
    nom_complet = f"{name[i]} {lastName[i]}"
    flows.append((type, nom_complet, values[i]))

s = Sankey(
    flows=flows,
    nodes=nodes,
)
plt.title("Répartition des artistes qui ont composés sur un genre", fontsize=14, fontweight='bold', pad=30)
s.draw()

save_folder = r"C:\Temp"
file_name = f"Graph-Sankey.png"
chemin_complet = os.path.join(save_folder, file_name)
plt.savefig(chemin_complet, dpi=300, bbox_inches='tight')

#plt.show()