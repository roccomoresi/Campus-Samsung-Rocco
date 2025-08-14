import pandas as pd
import numpy as np

# Creamos un DataFrame de ejemplo con datos sucios
datos = {
    'cliente_id': [1, 2, 3, 4, 5, 6],
    'edad': [25, 30, np.nan, 45, 50, 35],
    'compras_mes': [5, 10, 7, 12, np.nan, 8],
    'ciudad': ['CABA', 'Madrid', 'CABA', 'Madrid', 'CABA', 'CABA']
}
df_clientes = pd.DataFrame(datos)

print("--- DataFrame inicial con datos faltantes ---")
print(df_clientes)

# Reemplazamos los valores NaN en la columna 'edad' con la media
media_edad = df_clientes['edad'].mean()
df_clientes['edad'] = df_clientes['edad'].fillna(media_edad)

# Reemplazamos los valores NaN en 'compras_mes' con 0
df_clientes['compras_mes'] = df_clientes['compras_mes'].fillna(0)

print("\n--- DataFrame después de la limpieza ---")
print(df_clientes)