# -*- coding: utf-8 -*-
import pandas as pd
import folium

# -----------------------------------
# 1. LEER DATOS DESDE EL ARCHIVO CSV
# -----------------------------------
archivo = "lugares.csv"
df = pd.read_csv(archivo)

# -----------------------------------
# 2. INICIALIZAR EL MAPA EN ARAGÓN
# -----------------------------------
mapa = folium.Map(
    location=[41.6488, -0.8891],
    zoom_start=8  # Cambiado a 8 para que se vea todo Aragón y no solo Zaragoza capital
)

# -----------------------------------
# 3. RECORRER FILAS Y AÑADIR MARCADORES
# -----------------------------------
for indice, fila in df.iterrows():
    nombre = fila["nombre"]
    direccion = fila["direccion"]
    latitud = fila["latitud"]
    longitud = fila["longitud"]
    
    # Estructura del bocadillo informativo (Popup)
    popup_texto = f"<strong>{nombre}</strong><br>{direccion}"
    
    # Crear el marcador en el mapa
    folium.Marker(
        location=[latitud, longitud],
        popup=folium.Popup(popup_texto, max_width=300)
    ).add_to(mapa)

# -----------------------------------
# 4. GUARDAR EL MAPA EN UN ARCHIVO HTML
# -----------------------------------
mapa.save("index.html")

print("ÉXITO: Mapa generado correctamente en 'index.html'")