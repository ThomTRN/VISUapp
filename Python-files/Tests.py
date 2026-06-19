import sqlalchemy as sa
import pandas as pd
import matplotlib.pyplot as plt
import os
import sys
import barChart as bC

connection, engine = bC.DBConnection()

gasparDepartement = False
if gasparDepartement :
    bC.barChart_gasparByDepartment(connection)
    print("""
    Nombre de risques par départements triés par ordre décroissant.
    La Dordogne est le département le plus risqué (+3000 risques), 
    la Corrèze est le moins risqué (environ 100)
          """)

gasparMunicipalityDepartement = False
if gasparMunicipalityDepartement:
    bC.barChart_gasparByMunicipalityDepartment(connection, 33)
    print("""
    Les 30 1ères communes de Gironde ayant le plus grand nombre de risques.
    Bordeaux est la ville la plus risquée (+50 risques), 
    tandis que Saint-André-de-Cabzac est la moins risquée des 30 (+30 risques)
          """)

disasterByDepartement = False
if disasterByDepartement:
    bC.barChart_disastersByDepartment(connection, 1901, 2026)
    print("""
    Le nombre de catastrophes pour chaque catastrophe de chaque département entre 1901 et 2026.
    La Gironde est le département avec le plus d'inondations et/ou coulées de boues (+3000),
    le Lot-Et-Garonne a subi près de 500 tempêtes.
    """)

rainfallByDepartment = False
if rainfallByDepartment:
    bC.barChart_weatherByDepartment(connection, 'Pluviométrie', 2004, 2005)
    print("""
    Valeurs moyennes des départements en terme de pluviométrie entre 2004 et 2005.
    Les Pyrénées-Atlantiques est le département avec le plus de pluie (3,9 mm),
    tandis que Vienne est celui où il pleut le moins (1,5 mm)
    """)

temperatureByDepartement = False
if temperatureByDepartement:
    bC.barChart_weatherByDepartment(connection, 'Température moyenne', 2004, 2005)
    print("""
    Températures moyennes par département entre 2004 et 2005.
    Les Landes est le plus chaud (+12 °C),
    tandis que la Creuse est le plus froid (-10 °C) 
    """)

windByDepartement = False
if windByDepartement:
    bC.barChart_weatherByDepartment(connection, 'Vitesse Moyenne du vent', 2004, 2005)
    print("""
    Vitesse moyenne du vent par département entre 2004 et 2005.
    Vienne a les vents les plus rapides (environ 1,8 m/s),
    tandis que La Haute-Vienne a les vents les moins rapides (environ 1,6 m/s)
    """)


snowfallByDepartement = False
if snowfallByDepartement:
    bC.barChart_weatherByDepartment(connection, 'Hauteur de neige', 2004, 2005)
    print("""
    Hauteur de neige tombée par département entre 2004 et 2005.
    Il n'y a que 6 départements. Les Pyrénées-Atlantiques étant le département le plus enneigé.
    """)

rainfallByMunicipalityDepartement = False
if rainfallByMunicipalityDepartement:
    bC.barChart_weatherByMunicipalityDepartment(connection, "33", 'Pluviométrie', 2004, 2010)
    print("""
    Valeurs moyennes des 30 1ères communes de Gironde en terme de pluviométrie entre 2004 et 2010.
    La Teste-de-Buch est la ville avec le plus de pluie (2,5 mm),
    tandis que Villenave-d'Ornon est celle avec le moins de pluie (+2 mm) 
    """)

temperatureByMunicipalityDepartement = False
if temperatureByMunicipalityDepartement:
    bC.barChart_weatherByMunicipalityDepartment(connection, "33", 'Température moyenne', 2004, 2010)
    print("""
    Température moyenne des 30 1ères communes de Gironde entre 2004 et 2010.
    Lège-Cap-Ferret est la ville la plus chaude (14 °C),
    tandis que Cabanac-et-VillaGrains est la plus froide (11 °C)
    """)

snowfallByMunicipalityDepartement = False
if snowfallByMunicipalityDepartement:
    bC.barChart_weatherByMunicipalityDepartment(connection, "33", 'Hauteur de neige', 2004, 2010)
    print("""
    Hauteur de neige tombée par les 30 1ères communes de Gironde entre 2004 et 2010.
    Sauveterre-de-Guyenne est la plus enneigée (+0,2 cm).
    """)

airQualityByDepartment = True
if airQualityByDepartment:
    bC.barChart_airQualityByMunicipalityDepartment(connection, 'code_pm25', "24", 2, 2000, 2026)
    print("""
    Nombre de jours où le code de qualité pour la particule pm25 dépasse 2 entre 2000 et 2026
    pour les 30 1ères communes de la Dordogne.
    La  ville la plus polluée est La Feuillade (+50 jours), 
    tandis que la moins polluée est Lamonzie-Saint-Martin (48 jours)
    """)

