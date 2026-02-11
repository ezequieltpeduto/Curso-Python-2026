import pandas as pd
import numpy as np

df1= pd.DataFrame({
"A":["Perro", "gato", "Perro", "gato"],    
"B":["Uno", "tres", "dos","Uno"],
"Key":["K0", "K1","K2","K3"]
})

df2= pd.DataFrame({
"C":["P", "g", "e", "a"],    
"D":["n", "t", "d" , "s"],
"Key":["K0", "K1","K2","K3"]
})

#concatenacion de dataframes
concadenacion=pd.concat([df1,df2],axis=0).reset_index(drop=True)
print(concadenacion)

#merge en datafrme

df_merge=pd.merge(df1,df2, on="Key", how="outer") #on es el indice que va a usar para unir, y el how outer te va a unir todo por mas que no tenga el mismo tamaño. el inner no lo considera. left o right toma todos los elementos del df que este a esa direccion
print(df_merge)

#join en df

df_join=df1.join(df2, lsuffix="_df1", rsuffix="_df2") #lsuffix y el rsuffix es para ponerle nombre a la llave que comparten
print(df_join)

