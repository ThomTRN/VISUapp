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
base_meteo = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'Base_meteo.csv'))
base_meteo_other = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'Base_meteo_other.csv'))
base_risque = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'base_risque.csv'))
base_catastrophe = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'base_catastrophe.csv'))
base_departement = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'departement.csv'))




# To create our sql engine 


server = "info-mssql-etd"
user = "etd07"
psw = "97exdwea"
database = "Eq7_BDSaeFinal_Test"
engine = sa.create_engine(f'mssql+pymssql://{user}:{psw}@{server}/{database}')

# We empty our database to repopulate it : 

tables_names = ["T_MESURE_MSR","T_EVENEMENT_EVT","T_INDICATEUR_IND","T_PERIODE_PRD"]


for table in tables_names:

    emptying = text(f"DELETE FROM {table}")
    with engine.connect() as conn:
        conn.execute(emptying)
        conn.commit()

sql_delete = text("""DELETE FROM T_ZONE_GEOGRAPHIQUE_GEO WHERE GEO_TYPE='commune'""")
sql = text("""DELETE FROM T_ZONE_GEOGRAPHIQUE_GEO""")
with engine.connect() as conn:
    conn.execute(sql)
    conn.execute(sql_delete)
    conn.commit()

# The query with named parameters (:id, :type, etc.)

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
            "id": str(geo_id), 
            "type": geo_type, 
            "nom": geo_nom, 
            "parent_id": geo_id_parent
        })
        conn.commit()

# Populating the database with cities starting from base_pollution_finale

sql = text("""INSERT INTO T_ZONE_GEOGRAPHIQUE_GEO (GEO_ID, GEO_TYPE, GEO_NOM, GEO_ID_PARENT) 
    VALUES (:id, :type, :nom, :parent_id)""")
communes_uniques = base_pollution[['code_zone', 'type_zone', 'lib_zone']].drop_duplicates().reset_index(drop=True)
    
for i in range(len(communes_uniques)):        
    geo_id = str(communes_uniques['code_zone'][i]).strip()
    geo_type = str(communes_uniques['type_zone'][i])
    geo_nom = str(communes_uniques['lib_zone'][i])
    geo_id_parent = geo_id[:2]
    with engine.connect() as conn:
        conn.execute(sql, {
            "id": str(geo_id), 
            "type": geo_type, 
            "nom": geo_nom, 
            "parent_id": str(geo_id_parent)
        })
        conn.commit()

# Insertion of the various pollutant indicators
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

print("Insertion indicateur pollution")

# Insertion of the 'risk' type

sql = text("""INSERT INTO T_INDICATEUR_IND (IND_TYPE) VALUES ('Risque')""")
sql_select_single = text("""SELECT IND_ID FROM T_INDICATEUR_IND WHERE IND_TYPE = 'Risque'""")
with engine.connect() as conn:
    conn.execute(sql)
    conn.execute(sql_select_single)
    variable = conn.execute(sql_select_single).scalar()
    conn.commit()

# Risk insertion

for i in range(len(base_risque['cod_commune'])):
    sql = text("""INSERT INTO T_EVENEMENT_EVT (EVT_VALEUR, EVT_TITRE,IND_ID,GEO_ID , PRD_ID) VALUES (:valeur, null, :ind, :geo, null) """)
    with engine.connect() as conn:
        try:
            conn.execute(sql, {
                "valeur": str(base_risque['lib_risque'][i]), 
                "ind": int(variable), 
                "geo": str(base_risque['cod_commune'][i]) 
            })
            conn.commit()
        except sa.exc.IntegrityError:
            conn.rollback()
print("Insertion des risques")

sql = text("""INSERT INTO T_INDICATEUR_IND (IND_TYPE) VALUES ('Catastrophe')""")
with engine.connect() as conn:
    conn.execute(sql)
    conn.commit()

# Inserting periods   
 
base_temporaire = base_catastrophe.drop_duplicates(subset=['date_debut', 'date_fin'], keep='first')
base_temporaire = base_temporaire.reset_index(drop=True)
for i in range(len(base_temporaire['code_commune'])):
    sql = text("""INSERT INTO T_PERIODE_PRD (PRD_DATE_DEBUT, PRD_DATE_FIN) VALUES (:debut, :fin)""")
    with engine.connect() as conn:
        conn.execute(sql, {
            "debut": base_temporaire["date_debut"][i],
            "fin": base_temporaire["date_fin"][i]
        })
        conn.commit()
with engine.connect() as conn:
    indicateur = conn.execute(text("""SELECT IND_ID FROM T_INDICATEUR_IND WHERE IND_TYPE='Catastrophe'""")).scalar()
    conn.commit()
    

with engine.connect() as conn:
    for i in range(len(base_catastrophe['code_commune'])):        
        sql = text("""INSERT INTO T_EVENEMENT_EVT (EVT_VALEUR, EVT_TITRE, IND_ID, GEO_ID, PRD_ID) VALUES (:valeur, :titre, :ind, :geo , :prd)""")
        
        periode = conn.execute(text("""SELECT PRD_ID FROM T_PERIODE_PRD WHERE PRD_DATE_DEBUT=:debut AND PRD_DATE_FIN=:fin"""),{
            "debut": base_catastrophe["date_debut"][i],
            "fin": base_catastrophe["date_fin"][i]
        }).scalar()
        try:
            conn.execute(sql, {
                "valeur": str(base_catastrophe["lib_risque_jo"][i]),
                "titre": None,
                "ind": int(indicateur),
                "geo": str(base_catastrophe["code_commune"][i]),
                "prd": int(periode)
            })
            conn.commit()
            
        except sa.exc.IntegrityError:
            conn.rollback()
            
        except TypeError:
            conn.rollback()
            
print("Ajout des évènements")

rain = text("""INSERT INTO T_INDICATEUR_IND (IND_TYPE,IND_UNITE) VALUES ('Pluviométrie','mm')""")
temperature = text("""INSERT INTO T_INDICATEUR_IND (IND_TYPE,IND_UNITE) VALUES ('Température Moyenne','°C')""")
wind = text("""INSERT INTO T_INDICATEUR_IND (IND_TYPE,IND_UNITE) VALUES ('Vitesse Moyenne du vent','m/s')""")
with engine.connect() as conn:
    conn.execute(rain)
    conn.execute(temperature)
    conn.execute(wind)
    conn.commit()

# Insertion of various indicators

list_index_meteo = {}
unit_list = ['Pluviométrie', 'Température Moyenne', 'Vitesse Moyenne du vent']
with engine.connect() as conn:
    for i in unit_list:
        sql_select_single = text("""SELECT IND_ID FROM T_INDICATEUR_IND WHERE IND_TYPE = :i""")  
        variable = conn.execute(sql_select_single, {
            "i": i, 
        }).scalar()
        conn.commit() 
        list_index_meteo[i] = variable 


sql_insert = text("""
    INSERT INTO T_MESURE_MSR (IND_ID, GEO_ID, MSR_VALEUR, MSR_DATE) 
    VALUES (:ind_id, :geo_id, :value, :date) 
""")
valid_geo_ids = set()
with engine.connect() as conn:
    result = conn.execute(text("SELECT GEO_ID FROM T_ZONE_GEOGRAPHIQUE_GEO"))
    for row in result:
        valid_geo_ids.add(str(row.GEO_ID))
        
        
# Insertion of rainfall, average temperature and average wind speed

params = []
with engine.connect() as conn:
    for row in base_meteo.itertuples(index=False):
        geo_id = str(row.NUM_POSTE)[:5]
        
        if geo_id not in valid_geo_ids:
            continue
            
        date_ech = str(row.AAAAMMJJ)
        if pandas.notna(row.RR):
            params.append({
                "ind_id": int(list_index_meteo['Pluviométrie']), 
                "geo_id": geo_id, 
                "value": float(row.RR), 
                "date": date_ech
            })
        if pandas.notna(row.TM):
            params.append({
                "ind_id": int(list_index_meteo['Température Moyenne']), 
                "geo_id": geo_id, 
                "value": float(row.TM), 
                "date": date_ech
            })
        if pandas.notna(row.FF2M):
            params.append({
                "ind_id": int(list_index_meteo['Vitesse Moyenne du vent']), 
                "geo_id": geo_id, 
                "value": float(row.FF2M), 
                "date": date_ech
            })
        if len(params) >= 50_000:
            conn.execute(sql_insert, params)
            conn.commit()
            params = []

    if params:
        conn.execute(sql_insert, params)
        conn.commit()

print("Ajout météo")

# Insertion of various indicators



snow = text("""INSERT INTO T_INDICATEUR_IND (IND_TYPE,IND_UNITE) VALUES ('Hauteur de neige','cm')""")
Storm = text("""INSERT INTO T_INDICATEUR_IND (IND_TYPE,IND_UNITE) VALUES ('Orage',NULL)""")
with engine.connect() as conn:
    conn.execute(snow)
    conn.execute(Storm)
    conn.commit()



list_index_meteo_other = {}
unit_list = ['Hauteur de neige', 'Orage']
with engine.connect() as conn:
    for i in unit_list:
        sql_select_single = text("""SELECT IND_ID FROM T_INDICATEUR_IND WHERE IND_TYPE = :i""")  
        variable = conn.execute(sql_select_single, {
            "i": i, 
        }).scalar()
        conn.commit() 
        list_index_meteo_other[i] = variable 


sql_insert = text("""
    INSERT INTO T_MESURE_MSR (IND_ID, GEO_ID, MSR_VALEUR, MSR_DATE) 
    VALUES (:ind_id, :geo_id, :value, :date) 
""")



 # Insertion of height of snowfall and thunderstorm.


with engine.connect() as conn:
    for row in base_meteo_other.itertuples(index=False):
        
        geo_id = str(row.NUM_POSTE)[:5]
        date_ech = str(row.AAAAMMJJ)
        
        if geo_id not in valid_geo_ids:
            continue

        # 1. Snow
        value_snow = row.HNEIGEF
        if pandas.notna(value_snow):
            params.append({
                "ind_id": int(list_index_meteo_other['Hauteur de neige']), 
                "geo_id": geo_id, 
                "value": float(value_snow), 
                "date": date_ech
            })

        # 2. Thunderstorm
        value_storm = row.ORAG
        if pandas.notna(value_storm):
            params.append({
                "ind_id": int(list_index_meteo_other['Orage']), 
                "geo_id": geo_id, 
                "value": float(value_storm), 
                "date": date_ech
            })

        if len(params) >= 50_000:
            conn.execute(sql_insert, params) 
            conn.commit()
            params = []

    if params:
        conn.execute(sql_insert, params)
        conn.commit()
print("Ajout météo autre")
sql = text("""
    INSERT INTO T_MESURE_MSR (IND_ID, GEO_ID, MSR_VALEUR, MSR_DATE) 
    VALUES (:ind_id, :geo_id, :value, :date) 
""")

# Insertion of air quality measurements

params = []

with engine.connect() as conn:
    for row in base_pollution.itertuples(index=False):
        
        geo_id = str(row.code_zone).strip()
        date_ech = str(row.date_ech)[:10]

        if geo_id not in valid_geo_ids:
            continue
        params.extend([
            {"ind_id": int(list_index['code_no2']), "geo_id": geo_id, "value": int(row.code_no2), "date": date_ech},
            {"ind_id": int(list_index['code_so2']), "geo_id": geo_id, "value": int(row.code_so2), "date": date_ech},
            {"ind_id": int(list_index['code_pm25']), "geo_id": geo_id, "value": int(row.code_pm25), "date": date_ech},
            {"ind_id": int(list_index['code_qual']), "geo_id": geo_id, "value": int(row.code_qual), "date": date_ech}
        ])
        
        if len(params) >= 50_000:
            conn.execute(sql, params)
            conn.commit()
            params = []
if params:
    with engine.connect() as conn:
        conn.execute(sql, params)
        conn.commit()
print("\n Fin du script.")