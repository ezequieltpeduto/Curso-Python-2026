import pandas as pd


#cargar un archivo CSV con seleccion de columnas
#df = pd.read_csv("C:/Users/user/Documents/Curso Python 2026/clase 3/Customer-Churn-Records.csv", usecols=["Surname","CreditScore"])     


#Exportar un Dataframe a un archivo CSV (se puede crear, no necesariamente tiene que pisar otro csv)

peliculas = pd.read_excel("C:/Users/user/Documents/Curso Python 2026/clase 3/top_1000_popular_movies_tmdb.xlsx")

peliculas.to_csv("C:/Users/user/Documents/Curso Python 2026/clase 3/datos.csv", index=False)

#Exportar un Dataframe a un archivo CSV con seleccion de columnas

#peliculas[["title","genres"]].to_csv("C:/Users/user/Documents/Curso Python 2026/clase 3/Customer-Churn-Records.csv", index=False)
