import pandas as pd

#crear un dataframe desde un archivo

banco = pd.read_csv(
    "C:/Users/user/Documents/Curso Python 2026/clase 2/Customer-Churn-Records.csv"
)

print(banco)
print(banco.columns)

peliculas = pd.read_excel("C:/Users/user/Documents/Curso Python 2026/clase 2/top_1000_popular_movies_tmdb.xlsx")

print(peliculas)
print(peliculas.columns)

#crear un dataframe vacio

df_vacio= pd.DataFrame()
print(df_vacio)

#como seleccionar col x nombre

print(banco["Geography"])

#como seleccionar col x tipo de dato
print(peliculas.dtypes)
columnas_enteras = peliculas.select_dtypes(include="Float64")
print(columnas_enteras)

#crear una nueva columna en el detaframe

peliculas["Actor Principal"] = "Leo di caprio"

peliculas = peliculas.drop("Actor Principal", axis=1) #el eje 1 son las col, y 0 busca dentro del indice
print(peliculas)

#seleccionar columnas por numero
primeras_4=peliculas.iloc[:, :4] #imprime primeras 4 columnas ":" significa todas"

#seleccionar columnas que empiecen por r
columnas_r=peliculas.loc[:, peliculas.columns.str.startswith('r')]
print(columnas_r)

#seleccionar la primera fila

print(banco.iloc[0])

#seleccionar las filas con un filtro

#Convertír la columna a numérico

peliculas['vote_average'] = pd.to_numeric(
    peliculas['vote_average'],
    errors='coerce'
)


peliculas_7=peliculas[peliculas['vote_average'] > 7]

print(peliculas_7['vote_average'])

