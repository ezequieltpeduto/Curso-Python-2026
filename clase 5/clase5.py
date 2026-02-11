import pandas as pd

data ={"Nombre": ["eze", "sofi", "sando"],
       "Edad": [10,15,20],
       "ciudad": ["caba", "rosario", "españa"]}

df= pd.DataFrame(data)
print(df)

#aplicar una funcion a una col de un dataframe

df["Edad"]=df["Edad"].apply(lambda x: x + 5)

#convertir a mayus

def convertir_a_mayus(x):
    return x.upper()

df["Nombre"]=df["Nombre"].apply(convertir_a_mayus)

#promedio,suma,max,min de una col

promedio_edad = df["Edad"].mean()

print(promedio_edad)

#reemplazar valores

df["Nombre"]=df["Nombre"].replace("EZE", "Ezequiel")