import matplotlib.pyplot as plt
import pandas as pd
import sqlalchemy as sa
from IPython.display import display
from sqlalchemy import create_engine
import urllib.parse







# Pour créer le moteur de connexion


server = "info-mssql-etd"
user = "ETD"
psw = "ETD"

database = "BDSaeFinal"
engine = sa.create_engine(f'mssql+pymssql://{user}:{psw}@{server}/{database}')
cnxn = engine.connect()
wepray = "select * FROM T_MESURE_MSR"
wepraying = pd.read_sql(wepray, cnxn, coerce_float=False)
print(wepraying)
cnxn.close();


