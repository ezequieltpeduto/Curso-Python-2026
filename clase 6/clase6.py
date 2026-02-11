import pandas as pd

data ={"Nombre": ["eze", "sofi", "sando"],
       "Edad": [10,15,20],
       "ciudad": ["caba", "rosario", "españa"]}

#ordenar datos x col
df = pd.DataFrame(data)

df=df.sort_values(by="Edad")
print(df)

#crear un ranking basico

df["ranking_edad"] = df["Edad"].rank()