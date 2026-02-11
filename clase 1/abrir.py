import pandas as pd

xls = pd.ExcelFile("Appol Datos.xlsx")

print(xls.sheet_names)

df = pd.read_excel(
    "Appol Datos.xlsx", sheet_name="Tabla Datos"
)

print(df.head()) 
#print(df.shape) 


df_ordenado = df.sort_values('Tipo Producto')
#print(df_ordenado)

df_filtrado = df[df['Ingresos'] > 1000]
#print(df_filtrado)  
