import sqlalchemy as sa
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.sankey import Sankey
from IPython.display import display
import os
import sys, getopt

psw = "ETD"
server = "info-mssql-etd"
user = "ETD"
database = "Eq7_BDSaeFinal_Test"
args = []
sql_sankey = []
colors = ['#2b5c8f', "#F79413", "#D10404", "#0CB837", "#8E44AD", "#F1C40F"]

if len(sys.argv) == 1:
    print("Oubliez pas les arguments...")

for i in range(1, len(sys.argv)):
    args.append(sys.argv[i])

for i in range(0, len(args)):
    zone = args[i].replace('_', ' ')
    sql_sankey.append(f"""
SELECT T_INDICATEUR_IND.IND_NOM AS Categorie, COUNT(T_EVENEMENT_EVT.EVT_ID) AS Nombre
FROM T_ZONE_GEOGRAPHIQUE_GEO
INNER JOIN T_EVENEMENT_EVT ON T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID = T_EVENEMENT_EVT.GEO_ID
INNER JOIN T_INDICATEUR_IND ON T_EVENEMENT_EVT.IND_ID = T_INDICATEUR_IND.IND_ID
WHERE T_ZONE_GEOGRAPHIQUE_GEO.GEO_NOM = '{zone}'
GROUP BY T_INDICATEUR_IND.IND_NOM
""")

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(1, 1, 1, xticks=[], yticks=[])

sankey = Sankey(ax=ax, scale=0.001, offset=0.3, head_angle=135, format='%.0f', unit='')

for i in range(0, len(sql_sankey)):
    engine = sa.create_engine(f'mssql+pymssql://{user}:{psw}@{server}/{database}')
    conn = engine.connect()

    df_sankey = pd.read_sql(sql_sankey[i], conn)
    conn.close()

    display(df_sankey)

    if not df_sankey.empty:
        categories = df_sankey['Categorie'].tolist()
        values = df_sankey['Nombre'].tolist()
        
        total = sum(values)
        flows = [total] + [-v for v in values]
        labels = [args[i].replace('_', ' ')] + categories
        
        orientations = [0]
        for j in range(len(values)):
            if j % 3 == 0:
                orientations.append(1)
            elif j % 3 == 1:
                orientations.append(-1)
            else:
                orientations.append(0)

        sankey.add(flows=flows, labels=labels, orientations=orientations, facecolor=colors[i % len(colors)], alpha=0.6)

sankey.finish()

plt.title("Répartition des risques climatiques par zone", fontsize=14, fontweight='bold', pad=20)

save_folder = r"C:\Temp"
if not os.path.exists(save_folder):
    os.makedirs(save_folder)
file_name = "Graph-Sankey.png"
chemin_complet = os.path.join(save_folder, file_name)
plt.savefig(chemin_complet, dpi=300, bbox_inches='tight')