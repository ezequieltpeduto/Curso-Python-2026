import pandas as pd
from datetime import datetime
import numpy as np

#convertir una cadena de texto a una fecha

fecha_str= "2026-02-08 11:00:00"
fecha_dt=pd.to_datetime(fecha_str)
print(fecha_dt) 
print(fecha_str)

#crear obj timestamp
timestamp=pd.Timestamp(datetime.now())
print(timestamp)

#creando un indice de tiempo
meses= pd.date_range(start= "2025-01-01", end="2026-01-01", freq= "M")
print(meses)

#creando serie de tiempo
serie= pd.Series(np.random.randn(len(meses)), index= meses)
print(serie)

#desplazamiento o shifting

serie_shift= serie.shift(1)
print(serie_shift)

#media de todos los meses

serie_reseamble= serie.resample("M").mean
print(serie_reseamble)

#creando periodo
periodo=pd.Period("2026-02")

#agregar
periodo2= periodo + 1 #suma mes, no dia

