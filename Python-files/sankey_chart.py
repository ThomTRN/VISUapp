import sqlalchemy as sa
import pandas as pd
import matplotlib.pyplot as plt
from IPython.display import display
import os
import sys
from sankeyflow import Sankey

# Connect to the SQL Server 
psw = "ETD"
server = "info-mssql-etd"
user = "ETD"
database = "Eq7_BDSaeFinal"
args = []
sql_sankey = []
colors = ['#2b5c8f', "#F79413", "#D10404", "#0CB837", "#8E44AD", "#F1C40F"]



if (len(sys.argv) == 1):
    print("Oubliez pas les arguments...")
    sys.exit(1)

event = " ".join(sys.argv[1:])

print(f"---> ARGUMENT RECU PAR PYTHON : {event} <---")

# Loading of data 
sql_sankey = f"""
SELECT 
    EVT_VALEUR, 
    T_ZONE_GEOGRAPHIQUE_GEO.GEO_NOM,
    COUNT(*) AS Nombre_Evenements,
    T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID_PARENT
FROM dbo.T_EVENEMENT_EVT
INNER JOIN dbo.T_ZONE_GEOGRAPHIQUE_GEO 
    ON dbo.T_EVENEMENT_EVT.GEO_ID = T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID
WHERE EVT_VALEUR = '{event}'
GROUP BY 
    EVT_VALEUR, 
    T_ZONE_GEOGRAPHIQUE_GEO.GEO_NOM,
    T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID_PARENT
ORDER BY T_ZONE_GEOGRAPHIQUE_GEO.GEO_ID_PARENT
"""

# Connect to the database
engine = sa.create_engine(f'mssql+pymssql://{user}:{psw}@{server}/{database}')
conn = engine.connect()

# Loading the result into a dataframe 
df_sankey = pd.read_sql(sql_sankey, conn)
conn.close()

display(df_sankey)


flows = []

#Dataframe for every departments (how many occurences of the same catastrophe)
df_dept = df_sankey.groupby(['EVT_VALEUR', 'GEO_ID_PARENT'])['Nombre_Evenements'].sum().reset_index()



for index, row in df_dept.iterrows():
    source = row['EVT_VALEUR']
    target = f"Dépt {row['GEO_ID_PARENT']}"
    value = row['Nombre_Evenements']
    flows.append((source, target, value))

df_sorted = df_sankey.sort_values(by=['GEO_ID_PARENT', 'Nombre_Evenements'], ascending=[True, False])
df_filtered_list = []

for dept, group in df_sorted.groupby('GEO_ID_PARENT'):
    if len(group) > 3:
        top_10 = group.head(3)

        others_sum = group.iloc[3:]['Nombre_Evenements'].sum()

        others_row = pd.DataFrame([{
            'EVT_VALEUR': group['EVT_VALEUR'].iloc[0],
            'GEO_NOM': f'Autres communes (Dépt {dept})',
            'Nombre_Evenements': others_sum,
            'GEO_ID_PARENT': dept
        }])
        df_filtered_list.append(top_10)
        df_filtered_list.append(others_row)
    else:
        df_filtered_list.append(group)

df_final_communes = pd.concat(df_filtered_list, ignore_index=True)

for index, row in df_final_communes.iterrows():
    source = f"Dépt {row['GEO_ID_PARENT']}"
    target = row['GEO_NOM']
    value = row['Nombre_Evenements']
    
    if source == target:
        target = f"{target} (Ville)"
        
    flows.append((source, target, value))


plt.figure(figsize=(24, 16))

if (len(flows) <= 30):
    s = Sankey(flows=flows, node_opts=dict(label_pos='right', label_opts=dict(fontsize=15)))
else:
    s = Sankey(flows=flows, node_opts=dict(label_pos='right', label_opts=dict(fontsize=6)))



plt.title(f"Répartition des {event} dans la Région Nouvelle Aquitaine", fontsize=14, fontweight='bold', pad=30)
s.draw()

save_folder = r"C:\Temp"

file_name = "Graph-Sankey.png"
chemin_complet = os.path.join(save_folder, file_name)

plt.savefig(chemin_complet, dpi=300, bbox_inches='tight')
#plt.show()