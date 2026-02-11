import pandas as pd

serie = pd.Series([1,2,3,4,5,6])

print(serie)

datos = {
    'Nombres': ["Eze", "Martu", "Zapa"],
    'Edades': [20, 21, 10]

}

df = pd.DataFrame(datos)
print(df)