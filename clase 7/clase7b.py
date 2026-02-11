import pandas as pd
import numpy as np

df= pd.DataFrame({
"A":["Perro", "gato", "Perro", "gato", "Perro", "gato"],    
"B":["Uno", "tres", "dos" "Uno", "tres", "dos"],
"C":np.random.randn(8),
"D":np.random.randn(8)})

print(df)

#agrupacion por columna 
grupo=df.groupby("A").sum()
print(grupo)

#agrupacion x varias columnas
grupo_multi=df.groupby[("A","B")].sum()
print(grupo_multi)
