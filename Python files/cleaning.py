import matplotlib.pyplot as plt
import pandas as pd
import sqlalchemy as sa
from IPython.display import display

psw = input("Mot de passe du compte ETD :")

server = "info-mssql-etd"
user = "ETD"
database = "HTSplus"
engine = sa.create_engine(f'mssql+pymssql://{user}:{psw}@{server}/{database}')
cnxn = engine.connect()

sql_eleve = "select * from T_ELEVE_ELV"
sql_classe = "select * from T_CLASSE_CLS"
df_eleve = pd.read_sql(sql_eleve, cnxn, coerce_float=False)
df_classe = pd.read_sql(sql_classe, cnxn, coerce_float=False)

print(df_eleve.head(4))

