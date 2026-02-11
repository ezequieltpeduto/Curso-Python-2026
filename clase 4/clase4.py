import pandas as pd
import numpy as np


#manejo de datos faltantes
df = pd.DataFrame({"A": [1,2,np.nan,4], "B": [5,np.nan,7,8], "C": [9,10,11,12]})
print(df)

print(df.isnull()) #comprueba si hay datos nulos, si add el .sum() se suman los nan por col

#eliminar filas

df_drop= df.dropna()
print(df_drop)

#eliminar columnas  

df_drop_col= df.dropna(axis=1)
print(df_drop_col)

#rellenando datos faltantes con un valor
df_fill= df.fillna(value=0)
print(df_fill)

#rellenando datos faltantes con un valor promedio

df_fill_mean=df.fillna(df.mean())
print(df_fill_mean)

#rellenando datos faltantes con interpolacion

df_fill_interpolate= df.interpolate()
print(df_fill_interpolate)

