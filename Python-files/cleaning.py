# ==============================================================================
# PARTIE 1 : IMPORTATIONS DES BIBLIOTHÈQUES
# ==============================================================================
import os
from sqlalchemy import text
import matplotlib.pyplot as plt
import pandas
import sqlalchemy as sa
from IPython.display import display
from sqlalchemy import create_engine


# ==============================================================================
# PARTIE 2 : TRAITEMENT DES DONNÉES DE QUALITÉ DE L'AIR (POLLUTION)
# ==============================================================================
##Pour le fichier de qualité de l'air, on ne garde que les colonnes qui nous intéressent



Polution_Data = "date_ech","code_qual","type_zone","code_zone","lib_zone","code_no2","code_so2","code_pm25"
base_poluttion_temp = pandas.read_csv(os.path.join('Python-files', 'CSV-Files', 'ind_nouvelle_aquitaine.csv'), usecols=Polution_Data)
base_poluttion_temp = base_poluttion_temp.drop_duplicates()
departements_codes = [
    '16', '17', '19', '23', '24', '33', 
    '40', '47', '64', '79', '86', '87'
]
base_pollution = base_poluttion_temp[base_poluttion_temp['code_zone'].astype(str).str[:2].isin(departements_codes)].copy()

base_pollution['date_ech'] = pandas.to_datetime(base_pollution['date_ech'])
base_pollution = base_pollution[base_pollution['date_ech'].dt.month % 2 == 0]
base_pollution.to_csv(os.path.join('Python-files', 'CSV-Files', 'bases_finales', 'base_pollution_final.csv'), index=False)

# ==============================================================================
# PARTIE 3 : TRAITEMENT DES DONNÉES MÉTÉOROLOGIQUES
# ==============================================================================
##Pour les fichiers de météo, on mixe toute les fichiers présent dans le dossier "Weather" en un seul.
Weather_Data = "NUM_POSTE","NOM_USUEL","AAAAMMJJ","RR","TM","FF2M"
Weather_Data_Other = "NUM_POSTE","NOM_USUEL","ORAG","AAAAMMJJ","HNEIGEF"
Weather_files = os.listdir(os.path.join('Python-files', 'CSV-Files','Weather'))
base_meteo = []
base_meteo_other = []
for name in Weather_files:
    if "autre" in name:
        currentData = Weather_Data_Other
        current_file = pandas.read_csv(os.path.join('Python-files','CSV-Files','Weather',name),usecols=currentData, sep=';')
        base_meteo_other.append(current_file)
    else:
        currentData = Weather_Data
        current_file = pandas.read_csv(os.path.join('Python-files','CSV-Files','Weather',name),usecols=currentData, sep=';')
        base_meteo.append(current_file)

base_meteo = pandas.concat(base_meteo, ignore_index=True) 
base_meteo_other = pandas.concat(base_meteo_other, ignore_index=True)

base_meteo = base_meteo.drop_duplicates()
base_meteo_other = base_meteo_other.drop_duplicates()
#On fait le tri des lignes vides sur toute les colonnes donc inutiles :
base_meteo.dropna(subset=["RR", "TM", "FF2M"], how="all", inplace=True)
base_meteo_other.dropna(subset=["HNEIGEF", "ORAG"], how="all", inplace=True)

base_meteo = base_meteo[base_meteo['NUM_POSTE'].astype(str).str[:2].isin(departements_codes)]
base_meteo_other = base_meteo_other[base_meteo_other['NUM_POSTE'].astype(str).str[:2].isin(departements_codes)]

base_meteo_other['AAAAMMJJ'] = base_meteo_other['AAAAMMJJ'].astype(str)

base_meteo_other['date_temp'] = pandas.to_datetime(base_meteo_other['AAAAMMJJ'], format='%Y%m%d', errors='coerce')


#On divise la table car trop de données donc on ne garde que 4 jours de chaque mois de chaque saison
base_meteo_other = base_meteo_other[[base_meteo_other['date_temp'].dt.month %4 ==0] and (base_meteo_other['date_temp'].dt.day % 7 == 0)]

base_meteo_other = base_meteo_other.drop(columns=['date_temp'])

base_meteo_other = base_meteo_other.reset_index(drop=True)

base_meteo['AAAAMMJJ'] = base_meteo['AAAAMMJJ'].astype(str)

base_meteo['date_temp'] = pandas.to_datetime(base_meteo['AAAAMMJJ'], format='%Y%m%d', errors='coerce')

base_meteo = base_meteo[[base_meteo['date_temp'].dt.month % 4 == 0] and (base_meteo['date_temp'].dt.day % 7 == 0)]

base_meteo = base_meteo.drop(columns=['date_temp'])

base_meteo = base_meteo.reset_index(drop=True)



#On transformer en CSV


base_meteo.to_csv(os.path.join('Python-files', 'CSV-Files', 'bases_finales', 'Base_meteo.csv'), index=False)
base_meteo_other.to_csv(os.path.join('Python-files', 'CSV-Files', 'bases_finales', 'Base_meteo_other.csv'), index=False)

# =============================================================================
# PARTIE 4 : TRAITEMENT DES DONNÉES DE RISQUES (GASPAR)
# =============================================================================
#Pour la base de donnée risque     

risque_col = "cod_commune", "lib_commune", "lib_risque", 
base_risque = pandas.read_csv(os.path.join('Python-files', 'CSV-Files', 'gaspar', 'risq_gaspar.csv'), usecols=risque_col, sep=';')
catastrophe_col = "code_commune", "libelle_commune", "lib_risque_jo", "date_debut", "date_fin"
base_catastrophe = pandas.read_csv(os.path.join('Python-files', 'CSV-Files', 'gaspar','catnat_gaspar.csv'), usecols=catastrophe_col, sep=';')

base_risque = base_risque.drop_duplicates()
base_catastrophe = base_catastrophe.drop_duplicates()

base_risque = base_risque[base_risque['cod_commune'].astype(str).str[:2].isin(departements_codes)]
base_catastrophe = base_catastrophe[base_catastrophe['code_commune'].astype(str).str[:2].isin(departements_codes)]
base_catastrophe = base_catastrophe.dropna(subset=['date_debut', 'date_fin'])
base_catastrophe = base_catastrophe.reset_index(drop=True)

base_risque.to_csv(os.path.join('Python-files', 'CSV-Files', 'bases_finales', 'base_risque.csv'))
base_catastrophe.to_csv(os.path.join('Python-files', 'CSV-Files', 'bases_finales', 'base_catastrophe.csv'))

print('cleaning fini.')