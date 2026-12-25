
"""
Módulo para consultar el clima de Tlalpan.
"""

import requests


def obtener_clima():
    """
    Consulta las condiciones meteorológicas actuales
    mediante Open-Meteo.
    """

    latitud = 19.2866
    longitud = -99.1677

    url = "https://api.open-meteo.com/v1/forecast"

    parametros = {
        "latitude": latitud,
        "longitude": longitud,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "precipitation,"
            "weather_code,"
            "wind_speed_10m"
        ),
        "timezone": "America/Mexico_City"
    }

    try:
        respuesta = requests.get(
            url,
            params=parametros,
            timeout=10
        )

        respuesta.raise_for_status()

        datos = respuesta.json()
        actual = datos["current"]

        return {
            "estado": "correcto",
            "temperatura": actual["temperature_2m"],
            "humedad": actual["relative_humidity_2m"],
            "sensacion": actual["apparent_temperature"],
            "precipitacion": actual["precipitation"],
            "codigo_clima": actual["weather_code"],
            "viento": actual["wind_speed_10m"],
            "actualizado": actual["time"]
        }

    except requests.RequestException:
        return {
            "estado": "error",
            "mensaje": "No fue posible consultar el clima."
        }
