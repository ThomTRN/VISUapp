import os
import matplotlib.pyplot as plt
import pandas
from pandas import *
import sqlalchemy as sa
from sqlalchemy import *
from IPython.display import display
from sqlalchemy import create_engine
import urllib.parse
import csv
from sqlalchemy import text

#Importation of all of ours data bases.
base_pollution = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'base_pollution_final.csv'))
# base_meteo = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'Base_meteo.csv'))
# base_meteo_other = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'Base_meteo_other.csv'))
base_risque = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'base_risque.csv'))
base_catastrophe = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'base_risque.csv'))
base_departement = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'departement.csv'))




# To create our sql engine 


server = "info-mssql-etd"
user = "ETD"
psw = "ETD"
database = "Eq7_BDSaeFinal"
engine = sa.create_engine(f'mssql+pymssql://{user}:{psw}@{server}/{database}')

#We clean our database to repopulate it : 

tables_names = ["T_MESURE_MSR","T_EVENEMENT_EVT","T_INDICATEUR_IND","T_PERIODE_PRD"]


for table in tables_names:

    cleaning = text(f"DELETE FROM {table}")
    with engine.connect() as conn:
        conn.execute(cleaning)
        conn.commit()

sql = text("""DELETE FROM T_ZONE_GEOGRAPHIQUE_GEO WHERE GEO_TYPE='commune'""")
with engine.connect() as conn:
    conn.execute(sql)
    conn.commit()

sql = text("""DELETE FROM T_ZONE_GEOGRAPHIQUE_GEO""")
with engine.connect() as conn:
    conn.execute(sql)
    conn.commit()

# La requête avec des paramètres nommés (:id, :type, etc.)

sql = text("""
    INSERT INTO T_ZONE_GEOGRAPHIQUE_GEO (GEO_ID, GEO_TYPE, GEO_NOM, GEO_ID_PARENT) 
    VALUES (:id, :type, :nom, :parent_id)
""")
for i in range(len(base_departement['GEO_ID'])):        
    geo_id = int(base_departement['GEO_ID'][i])
    geo_type = base_departement['GEO_TYPE'][i]
    geo_nom = base_departement['GEO_NOM'][i]
    geo_id_parent = None 
    with engine.connect() as conn:
        conn.execute(sql, {
            "id": int(geo_id), 
            "type": geo_type, 
            "nom": geo_nom, 
            "parent_id": geo_id_parent
        })
        conn.commit()

# #Remplissage de la base avec cette fois les villes à partir de la base_pollution_finale
# #,date_ech,code_qual,type_zone,code_zone,lib_zone,code_no2,code_so2,code_o3,code_pm10,code_pm25

# #Problème 1 : comment faire pour s'arrêter une fois qu'on a passé toute les communes a ajouter pour pas retomber sur des doublons, prendre une autre liste ? 
# #Idée : faire un truc avec subset=['code_zone'], keep='first'
# #Problème 2 : récuper les clés étrangères : pour éviter de les rentrer en dur, faire des sous requêtes.

sql = text("""INSERT INTO T_ZONE_GEOGRAPHIQUE_GEO (GEO_ID, GEO_TYPE, GEO_NOM, GEO_ID_PARENT) 
    VALUES (:id, :type, :nom, :parent_id)""")

for i in range(4300):        
    geo_id = int(base_pollution['code_zone'][i])
    geo_type = base_pollution['type_zone'][i]
    geo_nom = base_pollution['lib_zone'][i]
    number = (str(base_pollution['code_zone'][i])[:2])
    geo_id_parent = number
    with engine.connect() as conn:
        conn.execute(sql, {
            "id": int(geo_id), 
            "type": geo_type, 
            "nom": geo_nom, 
            "parent_id": int(geo_id_parent)
        })
        conn.commit()
list_index = {}
sql = text("""INSERT INTO T_INDICATEUR_IND (IND_TYPE, IND_UNITE) VALUES (:type, :unit)""")
for i in base_pollution.columns:
    sql_select_single = text("""SELECT IND_ID FROM T_INDICATEUR_IND WHERE IND_TYPE = :i""")


        
    if "code" in i and "code_zone" not in i :
        with engine.connect() as conn:
            conn.execute(sql, { 
                "type": str(i), 
                "unit": None, 
            })
            variable = conn.execute(sql_select_single, {
                "i": i, 
            }).scalar()
            
            conn.commit() 
            list_index[i]=variable    
# sql = text("""INSERT INTO T_MESURE_MSR (IND_ID, GEO_ID, MSR_VALEUR, MSR_DATE) VALUES (:ind_id,:geo_id,:value,:date) """)
# for i in range(len(base_pollution['date_ech'])):        
#     with engine.connect() as conn:
#         conn.execute(sql, {
#             "ind_id": int(list_index['code_no2']),
#             "geo_id": int(base_pollution['code_zone'][i]), 
#             "value": int(base_pollution['code_no2'][i]), 
#             "date": base_pollution['date_ech'][i]
#         })
#         conn.execute(sql, {
#             "ind_id": int(list_index['code_so2']),
#             "geo_id": int(base_pollution['code_zone'][i]), 
#             "value": int(base_pollution['code_so2'][i]), 
#             "date": base_pollution['date_ech'][i]
#         })
#         conn.execute(sql, {
#             "ind_id": int(list_index['code_pm10']),
#             "geo_id": int(base_pollution['code_zone'][i]), 
#             "value": int(base_pollution['code_pm10'][i]), 
#             "date": base_pollution['date_ech'][i]
#         })
#         conn.execute(sql, {
#             "ind_id": int(list_index['code_o3']),
#             "geo_id": int(base_pollution['code_zone'][i]), 
#             "value": int(base_pollution['code_o3'][i]), 
#             "date": base_pollution['date_ech'][i]
#         })
#         conn.execute(sql, {

#         })
#         conn.commit()

sql = text("""
    INSERT INTO T_MESURE_MSR (IND_ID, GEO_ID, MSR_VALEUR, MSR_DATE) 
    VALUES (:ind_id, :geo_id, :value, :date) 
""")

params = []

for i in range(len(base_pollution['date_ech'])):
    geo_id = int(base_pollution['code_zone'][i])
    date_ech = base_pollution['date_ech'][i]
    
    # On ajoute les 6 mesures d'un coup dans la liste
    params.extend([
        {"ind_id": int(list_index['code_no2']), "geo_id": geo_id, "value": int(base_pollution['code_no2'][i]), "date": date_ech},
        {"ind_id": int(list_index['code_so2']), "geo_id": geo_id, "value": int(base_pollution['code_so2'][i]), "date": date_ech},
        {"ind_id": int(list_index['code_pm10']), "geo_id": geo_id, "value": int(base_pollution['code_pm10'][i]), "date": date_ech},
        {"ind_id": int(list_index['code_o3']), "geo_id": geo_id, "value": int(base_pollution['code_o3'][i]), "date": date_ech},
        {"ind_id": int(list_index['code_pm25']), "geo_id": geo_id, "value": int(base_pollution['code_pm25'][i]), "date": date_ech},
        {"ind_id": int(list_index['code_qual']), "geo_id": geo_id, "value": int(base_pollution['code_qual'][i]), "date": date_ech}
    ])
with engine.connect() as conn:

    conn.execute(sql, params)
    conn.commit()

sql = text("""INSERT INTO T_INDICATEUR_IND (IND_TYPE) VALUES ('Risque')""")
sql_select_single = text("""SELECT IND_ID FROM T_INDICATEUR_IND WHERE IND_TYPE = 'Risque'""")
with engine.connect() as conn:
    conn.execute(sql)
    conn.execute(sql_select_single)
    variable = conn.execute(sql_select_single).scalar()
    conn.commit()


for i in range(len(base_risque['code_commune'])):
    sql = text("""INSERT INTO T_EVENEMENT_EVT (EVT_VALEUR, EVT_TITRE,IND_ID,GEO_ID , PRD_ID) VALUES (:valeur, null, :ind, :geo, null) """)
    with engine.connect() as conn:
        conn.execute(sql, {
            "valeur": base_risque['lib_risque'][i], 
            "ind": variable, 
            "geo": base_risque['cod_commune'][i]
        })
        conn.commit()
    

sql = text("""INSERT INTO T_INDICATEUR_IND (IND_TYPE) VALUES ('Catastrophe')""")
with engine.connect() as conn:
    conn.execute(sql)
    conn.commit()
    
    
for i in range(len(base_catastrophe['code_commune'])):
    sql = text("""INSERT INTO T_PERIODE_PRD (PRD_DATE_DEBUT, PRD_DATE_FIN) VALUES (:debut, :fin)""")
    with engine.connect() as conn:
        conn.execute(sql, {
            "debut": base_catastrophe["date_debut"][i],
            "fin": base_catastrophe["date_fin"][i]
        })
        conn.commit()
    sql = text("""INSERT INTO T_EVENEMENT_EVT (EVT_VALEUR, EVT_TITRE, IND_ID, GEO_ID, PRD_ID) VALUES (:valeur, :titre, :ind, :geo , :prd)""")
    with engine.connect() as conn:
        indicateur = conn.execute(text("""SELECT IND_ID FROM T_INDICATEUR_IND WHERE IND_TYPE='Catastrophe'""")).scalar()
        
        periode = conn.execute(text("""SELECT PRD_ID FROM T_PERIODE_PRD WHERE PRD_DATE_DEBUT=:debut AND PRD_DATE_FIN=:fin"""),{
            "debut": base_catastrophe["date_debut"][i],
            "fin": base_catastrophe["date_fin"][i]
        }).scalar()
        
        conn.commit()
        
        conn.execute(sql, {
            "valeur": base_catastrophe["lib_risque_jo"][i],
            "titre": None,
            "ind": indicateur,
            "geo": base_catastrophe["code_commune"][i],
            "prd": periode
        })
        conn.commit()
















