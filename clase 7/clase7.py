import pandas as pd
import numpy as np

#creando dos dataframe de ej

df1= pd.DataFrame(np.random.randint(1,10,size=(3,2)), columns=list("AB"))
df2= pd.DataFrame(np.random.randint(1,10,size=(3,2)), columns=list("AB"))

print(df1)
print(df2)

#suma,resta,division,multi,raiz...(tienen que tener el mismo tamaño)

sum= df1 + df2
print(sum)


res= df1 - df2
print(res)


div= df1 / df2
print(div)


prod= df1 * df2
print(prod)

raiz= np.sqrt(df1)
print(raiz)

df3= pd.DataFrame(np.random.randint(1,10,size=(10,4)), columns=list("ABCD"))

#funciones de agregacion

#suma,promedio,min de toda la col A
suma=df3["A"].sum() #mean(), min()
print(suma)

#uso funcion agg

df_agg = df3.agg(["sum", "mean"])
print(df_agg)