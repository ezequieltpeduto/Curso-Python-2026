import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
df= pd.DataFrame({
"A":[1,2,3,4,5],    
"B":[2,3,4,5,6],
"C":[1,2,3,2,1]
})

print(df)
print(df.describe())#hace analisis descriptivo de los datos
print(df["C"].value_counts())#cuantos valores hay x cada valor


#grafico de correlaciones

correlation_matrix= df.corr()
sns.heatmap(correlation_matrix, annot=True)
plt.show()

#grafico de lineas, barras, puntos, area,torta
df["A"].plot.line(color="red", title="line plot") #hist, scatter(x="A", y="C"), area(),pie()    
plt.show()


