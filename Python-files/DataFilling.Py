import os
import matplotlib.pyplot as plt
import pandas as pd
from pandas import *

import sqlalchemy as sa
from sqlalchemy import *
from IPython.display import display
from sqlalchemy import create_engine
import urllib.parse
import csv
# Pour créer le moteur de connexion


server = "info-mssql-etd"
user = "ETD"
psw = "ETD"
database = "Eq7_BDSaeFinal"
engine = sa.create_engine(f'mssql+pymssql://{user}:{psw}@{server}/{database}')





# base_pollution = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'base_pollution_final.csv'))
# base_meteo = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'Base_meteo.csv'))
# base_meteo_other = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'Base_meteo_other.csv'))
# base_risque = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'base_risque.csv'))
# base_catastrophe = pandas.read_csv(os.path.join('Python-files', 'CSV-Files','bases_finales' ,'base_risque.csv'))

# Remplissage avec la base polution


metadata = MetaData()

metadata.reflect(bind=engine)

geo_table = metadata.tables["T_ZONE_GEOGRAPHIQUE_GEO"]
print(geo_table)

stmt = insert(geo_table).values(GEO_ID='17',GEO_TYPE='departement',GEO_NOM='Charente-Maritime',GEO_ID_PARENT=None)

with engine.begin() as conn:
    conn.execute(stmt)






















