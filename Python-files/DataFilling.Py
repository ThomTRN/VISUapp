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
# base_risque = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'base_risque.csv'))
# base_catastrophe = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'base_risque.csv'))
base_departement = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'departement.csv'))




# To create our sql engine 


server = "info-mssql-etd"
user = "ETD"
psw = "ETD"
database = "Eq7_BDSaeFinal"
engine = sa.create_engine(f'mssql+pymssql://{user}:{psw}@{server}/{database}')

#We clean our database to repopulate it : 

tables_names = ["T_ZONE_GEOGRAPHIQUE_GEO","T_EVENEMENT_EVT","T_MESURE_MSR","T_PERIODE_PRD","T_INDICATEUR_IND"]

for table in tables_names:
    cleaning = text(f"DELETE FROM {table}")
    with engine.connect() as conn:
        conn.execute(cleaning)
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

#Remplissage de la base avec cette fois les villes à partir de la base_pollution_finale
#,date_ech,code_qual,type_zone,code_zone,lib_zone,code_no2,code_so2,code_o3,code_pm10,code_pm25

#Problème 1 : comment faire pour s'arrêter une fois qu'on a passé toute les communes a ajouter pour pas retomber sur des doublons, prendre une autre liste ? 
#Idée : faire un truc avec subset=['code_zone'], keep='first'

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


















