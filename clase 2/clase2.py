import pandas as pd

#crear un dataframe desde un diccionario

datos = {
    'Nombres': ["Eze", "Martu", "Zapa", "Pedro"],
    'Edades': [20, 21, 10, 32 ]
}

df = pd.DataFrame(datos)

#crear un dataframe desde una lista de diccionario

datos2 = [{'Nombre': "Eze", 'Edad': 20},
          {'Nombre': "Martu", 'Edad': 21},
          {'Nombre': "Zapa", 'Edad': 10},
          {'Nombre': "Pedro", 'Edad': 32}
          ]

df2 = pd.DataFrame(datos2)

#ordenar columnas

df2 = df2[["Edad", "Nombre"]]
print(df2)

#nueva fila

nueva_fila=pd.DataFrame({"Nombre": "dani", "Edad": 27, "nacion": "arg"}, index = [4])
df2=pd.concat([df2,nueva_fila]) #.reset_index(drop=true) si hay indice repetido

print(df2)

#eliminar fila

df2=df2.drop(4)

#cambiar nombre columna

df2 = df2.rename(columns={"Edad":"Años"})

#cambiar nombre columnas

df2.columns=["edad","pais","name"]


#columnas en mayus
df2.columns=df2.columns.str.upper()