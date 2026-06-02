# -*- coding: encoding: utf-8 -*-

# 1. Lista con tus 10 estadios de fútbol en Aragón (con los datos corregidos)
lugares = [
    {
        "nombre": "Estadio de La Romareda",
        "direccion": "Paseo Isabel la Católica, Zaragoza",
        "latitud": 41.6365,
        "longitud": -0.9018
    },
    {
        "nombre": "Estadio El Alcoraz",
        "direccion": "Camino Cocorón, Huesca",
        "latitud": 42.1319,
        "longitud": -0.4243
    },
    {
        "nombre": "Ibercaja Estadio (Real Zaragoza)",
        "direccion": "Ronda de Boltaña (Parking Norte), Zaragoza",
        "latitud": 41.6796,
        "longitud": -0.8804
    },
    {
        "nombre": "Estadio de Pinilla",
        "direccion": "Calle Las Viñas, Teruel",
        "latitud": 40.3341,
        "longitud": -1.1072
    },
    {
        "nombre": "Estadio Municipal de Tarazona",
        "direccion": "Paseo de la Constitución, Tarazona",
        "latitud": 41.9052,
        "longitud": -1.7169
    },
    {
        "nombre": "Campo Municipal San Blas",
        "direccion": "Calle San Blas, Robres",
        "latitud": 41.9022,
        "longitud": -0.4618
    },
    {
        "nombre": "Estadio Isidro Calderón",
        "direccion": "Camino del Sas, Monzón",
        "latitud": 41.9142,
        "longitud": -0.1983
    },
    {
        "nombre": "Campo Municipal de Deportes de Barbastro",
        "direccion": "Avenida de la Merced, Barbastro",
        "latitud": 42.0315,
        "longitud": 0.1215
    },
    {
        "nombre": "Estadio Los Plano",
        "direccion": "Calle Calamocha, Calamocha",
        "latitud": 40.9234,
        "longitud": -1.2982
    },
    {
        "nombre": "Ciudad Deportiva del Real Zaragoza",
        "direccion": "Carretera de Valencia, Cuarte de Huerva",
        "latitud": 41.5891,
        "longitud": -0.9164
    }
]

# 2. Generar el texto que meteremos en el JavaScript del mapa
javascript_marcadores = ""
for lugar in lugares:
    javascript_marcadores += f"""
        L.marker([{lugar['latitud']}, {lugar['longitud']}])
            .addTo(mapa)
            .bindPopup("<strong>{lugar['nombre']}</strong><br>{lugar['direccion']}");
    """

# 3. Estructura de la página web (HTML) que fabricará Python
contenido_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Mapa de Estadios de Fútbol en Aragón - V1</title>
    <link rel="stylesheet" href="https://unpkg.com/leaflet/dist/leaflet.css">
    <style>
        body {{ margin: 0; font-family: Arial, sans-serif; }}
        header {{ background-color: #0b2240; color: white; text-align: center; padding: 20px; }}
        .descripcion {{ padding: 20px; background-color: #f2f2f2; }}
        #mapa {{ width: 100%; height: 600px; }}
    </style>
</head>
<body>

    <header>
        <h1>Estadios de Fútbol en Aragón</h1>
        <p>Versión 1 — Generado automáticamente con Python</p>
    </header>

    <section class="descripcion">
        <p>Esta página ha sido creada mediante un script de Python que lee los datos del código.</p>
    </section>

    <div id="mapa"></div>

    <script src="https://unpkg.com/leaflet/dist/leaflet.js"></script>
    <script>
        const mapa = L.map('mapa').setView([41.6488, -0.8891], 8);

        L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
            attribution: 'OpenStreetMap'
    	}}).addTo(mapa);

        {javascript_marcadores}
    </script>

</body>
</html>