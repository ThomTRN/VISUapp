import sqlalchemy as sa
import pandas as pd
import matplotlib.pyplot as plt
from IPython.display import display
import os
import sys
from sankeyflow import Sankey

#Connect to the SQL Server 
psw = "ETD"
server = "info-mssql-etd"
user = "ETD"
database = "Eq7_BDSaeFinal"
args = []
sql_sankey = []
colors = ['#2b5c8f', "#F79413", "#D10404", "#0CB837", "#8E44AD", "#F1C40F"]

#Put an args to a string so we can use it later 
#city = sys.argv[1]

#Loading of data 
sql_sankey = f"""
SELECT 
    EVT_VALEUR, 
    T_ZONE_GEOGRAPHIQUE_GEO.GEO_NOM,
    COUNT(*) AS Nombre_Evenements,
	T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID_PARENT
FROM dbo.T_EVENEMENT_EVT
INNER JOIN dbo.T_ZONE_GEOGRAPHIQUE_GEO 
    ON dbo.T_EVENEMENT_EVT.GEO_ID = T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID
WHERE EVT_VALEUR = 'Tempête'
GROUP BY 
    EVT_VALEUR, 
    T_ZONE_GEOGRAPHIQUE_GEO.GEO_NOM,
	T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID_PARENT
ORDER BY T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID_PARENT
"""

#Connect to the database
engine = sa.create_engine(f'mssql+pymssql://{user}:{psw}@{server}/{database}')
conn = engine.connect()

#Loading the result into a dataframe 
df_sankey = pd.read_sql(sql_sankey, conn)
conn.close()

display(df_sankey)



values = df_sankey['Nombre_Evenements'].tolist()
events = df_sankey[''].tolist()
total = sum(values)

plt.figure(figsize=(20, 10), dpi=144)

nodes = [
    [("Nouvelle Aquitaine", total)],
]


events_layer = []
flows = [
    ((, "Nouvelle Aquitaine", total))
]

for i in range(len(values)):
    nameEvent = events[i]
    valeurEvent = values[i]
    
    events_layer.append((nameEvent, valeurEvent))
    
    flows.append((city, nameEvent, valeurEvent))

nodes.append(events_layer)

s = Sankey(
    flows=flows
)


plt.title(f"Répartition des événements naturels pour la ville de Nouvelle Aquitaine", fontsize=14, fontweight='bold', pad=30)
s.draw()


save_folder = r"C:\Temp"
file_name = f"Graph-Sankey.png"
chemin_complet = os.path.join(save_folder, file_name)


plt.savefig(chemin_complet, dpi=300, bbox_inches='tight')
plt.show()