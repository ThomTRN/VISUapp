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
user = "ETD"
psw = "ETD"
database = "Eq7_BDSaeFinal"
engine = sa.create_engine(f'mssql+pymssql://{user}:{psw}@{server}/{database}')

# #We clean our database to repopulate it : 

tables_names = ["T_MESURE_MSR","T_EVENEMENT_EVT","T_INDICATEUR_IND","T_PERIODE_PRD"]


for table in tables_names:

    cleaning = text(f"DELETE FROM {table}")
    with engine.connect() as conn:
        conn.execute(cleaning)
        conn.commit()

sql_delete = text("""DELETE FROM T_ZONE_GEOGRAPHIQUE_GEO WHERE GEO_TYPE='commune'""")
sql = text("""DELETE FROM T_ZONE_GEOGRAPHIQUE_GEO""")
with engine.connect() as conn:
    conn.execute(sql)
    conn.execute(sql_delete)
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
communes_uniques = base_pollution[['code_zone', 'type_zone', 'lib_zone']].drop_duplicates().reset_index(drop=True)
    
for i in range(len(communes_uniques)):        
    geo_id = str(communes_uniques['code_zone'][i]).strip()
    geo_type = str(communes_uniques['type_zone'][i])
    geo_nom = str(communes_uniques['lib_zone'][i])
    geo_id_parent = geo_id[:2]
    with engine.connect() as conn:
        conn.execute(sql, {
            "id": int(geo_id), 
            "type": geo_type, 
            "nom": geo_nom, 
            "parent_id": str(geo_id_parent)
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

print("Insertion indcateur pollution")

sql = text("""INSERT INTO T_INDICATEUR_IND (IND_TYPE) VALUES ('Risque')""")
sql_select_single = text("""SELECT IND_ID FROM T_INDICATEUR_IND WHERE IND_TYPE = 'Risque'""")
with engine.connect() as conn:
    conn.execute(sql)
    conn.execute(sql_select_single)
    variable = conn.execute(sql_select_single).scalar()
    conn.commit()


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
        with engine.connect() as conn:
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

params = []
with engine.connect() as conn:
    for i in range(len(base_meteo['NUM_POSTE'])):
        geo_id = str(base_meteo['NUM_POSTE'][i])[:5]
        date_ech = str(base_meteo['AAAAMMJJ'][i])

        value_rain = base_meteo['RR'][i]
        val_sql_rr = float(value_rain) if pandas.notna(value_rain) else None
        if pandas.notna(val_sql_rr):
            params.append({
                "ind_id": int(list_index_meteo['Pluviométrie']), 
                "geo_id": geo_id, 
                "value": val_sql_rr, 
                "date": date_ech
            })
            
        # 2. Température Moyenne (TM)
        value_temp = base_meteo['TM'][i]
        val_sql_insert = float(value_temp) if pandas.notna(value_temp) else None
            
        if pandas.notna(value_temp):
            params.append({
                "ind_id": int(list_index_meteo['Température Moyenne']), 
                "geo_id": geo_id, 
                "value": val_sql_insert, 
                "date": date_ech
            })
            
        # 3. Vitesse Moyenne du vent (FF2M)
        value_wind = base_meteo['FF2M'][i]
        val_sql_insert = float(value_wind) if pandas.notna(value_wind) else None

        if pandas.notna(val_sql_insert):
            params.append({
                "ind_id": int(list_index_meteo['Vitesse Moyenne du vent']), 
                "geo_id": geo_id, 
                "value": val_sql_insert, 
                "date": date_ech
            })
        if len(params) >= 50000:
                conn.execute(sql_insert, params)
                conn.commit()
                params = []
    if params:
            conn.execute(sql_insert, params)
            conn.commit()
with engine.connect() as conn:
    conn.execute(sql_insert, params)
    conn.commit()

print("Ajout météo")

#Pour base météo other : 



snow = text("""INSERT INTO T_INDICATEUR_IND (IND_TYPE,IND_UNITE) VALUES ('Hauteur de neige','cm')""")
Storm = text("""INSERT INTO T_INDICATEUR_IND (IND_TYPE,IND_UNITE) VALUES ('Orage',NULL)""")
with engine.connect() as conn:
    conn.execute(snow)
    conn.execute(Storm)
    conn.commit()



list_index_meteo_other = {}
unit_list = ['Hauteur de neige', 'Orage']

for i in unit_list:
    sql_select_single = text("""SELECT IND_ID FROM T_INDICATEUR_IND WHERE IND_TYPE = :i""")  
    with engine.connect() as conn:
        variable = conn.execute(sql_select_single, {
            "i": i, 
        }).scalar()
        conn.commit() 
        list_index_meteo_other[i] = variable 


sql_insert = text("""
    INSERT INTO T_MESURE_MSR (IND_ID, GEO_ID, MSR_VALEUR, MSR_DATE) 
    VALUES (:ind_id, :geo_id, :value, :date) 
""")



 # 1. Hauteur de neige tombée.
params = []
with engine.connect() as conn:
    for i in range(len(base_meteo_other['NUM_POSTE'])):
        geo_id = str(base_meteo_other['NUM_POSTE'][i])[:5]
        date_ech = str(base_meteo_other['AAAAMMJJ'][i])

        # 1. Neige
        value_snow = base_meteo_other['HNEIGEF'][i]
        if pandas.notna(value_snow):
            params.append({
                "ind_id": int(list_index_meteo_other['Hauteur de neige']), 
                "geo_id": geo_id, 
                "value": float(value_snow), 
                "date": date_ech
            })

        # 2. Orage
        value_storm = base_meteo_other['ORAG'][i]
        if pandas.notna(value_storm):
            params.append({
                "ind_id": int(list_index_meteo_other['Orage']), 
                "geo_id": geo_id, 
                "value": float(value_storm), 
                "date": date_ech
            })

        # On regroupe le batching ici de façon uniforme
        if len(params) >= 50_000:
            conn.execute(sql_insert, params) # Sécurité : bien utiliser sql_insert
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

params = []
for i in range(0,len(base_pollution['date_ech']),3):
    geo_id = str(base_pollution['code_zone'][i])
    date_ech = base_pollution['date_ech'][i]
    params.extend([
        {"ind_id": int(list_index['code_no2']), "geo_id": geo_id, "value": int(base_pollution['code_no2'][i]), "date": date_ech},
        {"ind_id": int(list_index['code_so2']), "geo_id": geo_id, "value": int(base_pollution['code_so2'][i]), "date": date_ech},
        {"ind_id": int(list_index['code_pm25']), "geo_id": geo_id, "value": int(base_pollution['code_pm25'][i]), "date": date_ech},
        {"ind_id": int(list_index['code_qual']), "geo_id": geo_id, "value": int(base_pollution['code_qual'][i]), "date": date_ech}
    ])
    if len(params) >= 50_000:
        with engine.connect() as conn:
            conn.execute(sql, params)
            conn.commit()
        params = []
if params:
    with engine.connect() as conn:
        conn.execute(sql, params)
        conn.commit()
print("Après un temps qui se rapproche de l'infini nous y voilà")