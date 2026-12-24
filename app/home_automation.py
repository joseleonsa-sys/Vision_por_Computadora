
"""
Módulo para simular las automatizaciones
de un hogar inteligente según la presencia detectada.
"""


def ejecutar_automatizacion(resultado):
    """
    Simula las respuestas del hogar inteligente
    según el resultado de la detección facial.
    """

    if not isinstance(resultado, dict):
        print("No se pudo determinar la presencia.")
        print("Automatización suspendida por seguridad.")
        return

    estado = resultado.get("estado")

    if estado == "presente":
        print("Presencia detectada.")
        print("Encendiendo luces del hogar.")

    elif estado == "ausente":
        print("No se detectó presencia.")
        print("Apagando luces del hogar.")

    else:
        print("No se pudo determinar la presencia.")
        print("Automatización suspendida por seguridad.")
