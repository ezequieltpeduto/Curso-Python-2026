import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df= pd.DataFrame({
"equipo":["Paris", "dortmun", "groni", "dortmun", "Paris", "groni"],    
"visita":[ "groni","Paris","dormund","Paris","groni","dormund"],
"goles ano":np.random.randint(0,5, size=6),
"goles reci":np.random.randint(0,5, size=6)})

print(df)   

#tabla dinamica

dinamic_table= df.pivot_table(values=["goles ano", "goles reci"], index="equipo", aggfunc=np.sum)
print(dinamic_table)

#agg col
dinamic_table["Dif gol"]= dinamic_table["goles ano"] - dinamic_table ["goles reci"]
print(dinamic_table)

#crear un grafico de barras para la dif
dinamic_table["Dif gol"].plot(kind="bar")
plt.ylabel("diferencia de gol")
#plt.show()

df2= pd.DataFrame({
"equipo":["Paris", "dortmun", "groni"]*2,    
"Partido":["Paritdo" + str(i) for i in range(1,7)],
"goles ano":np.random.randint(0,5, size=6),
"goles reci":np.random.randint(0,5, size=6)})

print(df2)       

#metdo melt

melt= df2.melt(id_vars=["equipo", "Partido"], value_vars=["goles ano", "goles reci"])
#id vars se mantienen, las value se restructuran

print(melt)

