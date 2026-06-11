import os

import matplotlib.pyplot as plt
import pandas
import sqlalchemy as sa
from IPython.display import display
from sqlalchemy import create_engine
import urllib.parse
import csv

# fichiers = os.listdir(os.path.join('Python-files', 'CSV-Files'))
# for i in fichiers:
#     file_path = os.path.join('Python-files', 'CSV-Files', i)
#     file = pandas.read_csv(file_path)
#     print(file)

#Pour le fichier de qualité de l'air, on ne garde que les colonnes qui nous intéressent
  
Polution_Data = "date_ech","code_qual","type_zone","code_zone","lib_zone","code_no2","code_so2","code_o3","code_pm10","code_pm25"
base_polution = pandas.read_csv(os.path.join('Python-files', 'CSV-Files', 'ind_nouvelle_aquitaine.csv'), usecols=Polution_Data)
base_polution.to_csv(os.path.join('Python-files', 'CSV-Files', 'base_polution_final.csv'))
base_polution_final = pandas.read_csv(os.path.join('Python-files', 'CSV-Files', 'base_polution_final.csv'), index_col=False)
#print(base_polution_final.head(4))

# Pour les fichiers de météo, on mixe toute les fichiers en un seul. 
Weather_Data = "AAAAMMJJ","RR","TX","TM","TN","FF2M"
Weather_Data_Other = "ORAG","AAAAMMJJ","HNEIGEF"
Weather_files = os.listdir(os.path.join('Python-files', 'CSV-Files','Weather'))
base_meteo = []
for name in Weather_files:
    if name.find("autres")!= -1:
        currentData = Weather_Data_Other
        current_file = pandas.read_csv(os.path.join('Python-files','CSV-Files','Weather',name),usecols=currentData, sep=';')
        print(name)
        print(current_file)
        base_meteo.append(current_file)
    else:
        currentData = Weather_Data
        current_file = pandas.read_csv(os.path.join('Python-files','CSV-Files','Weather',name),usecols=currentData, sep=';')
        print(current_file)
        base_meteo.append(current_file)
base_meteo = pandas.concat(base_meteo, ignore_index=True)
print(base_meteo)