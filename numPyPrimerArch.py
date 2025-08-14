import numpy as np
from sklearn.linear_model import LinearRegression

# Datos de ejemplo: 'horas_estudio' vs 'calificacion'
# Estos datos simulan la relación entre el tiempo de estudio y la nota obtenida
horas_estudio = np.array([1, 2, 3, 4, 5, 6, 7, 8]).reshape(-1, 1) # reshape para scikit-learn
calificacion = np.array([50, 60, 70, 75, 80, 85, 90, 95])

# Creamos y entrenamos el modelo de regresión lineal
modelo = LinearRegression()  #Instanciamos un objeto de clase
modelo.fit(horas_estudio, calificacion)

# Predecimos la calificación para una nueva cantidad de horas de estudio
horas_a_predecir = np.array([[2]]) # Por ejemplo, 9 horas de estudio
calificacion_predicha = modelo.predict(horas_a_predecir)

#Limitar la prediccion entre 0 y 100
limitada = np.clip(calificacion_predicha, 0, 100)
calificacion_predicha = limitada




print(f"Horas de estudio: {horas_a_predecir[0][0]} horas")
print(f"Calificación predicha: {calificacion_predicha[0]:.2f}")