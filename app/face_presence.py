"""
Módulo para detectar la presencia de rostros
sin identificar a las personas.
"""

from deepface import DeepFace

from pathlib import Path

import cv2

def detectar_presencia(imagen):
    """
    Detecta la presencia de rostros sin identificar personas.
    """

    ruta_imagen = Path(imagen)

    if not ruta_imagen.is_file():
        return {
            "estado": "error",
            "mensaje": "El archivo de imagen no existe."
        }

    extensiones_validas = {".jpg", ".jpeg", ".png"}

    if ruta_imagen.suffix.lower() not in extensiones_validas:
        return {
            "estado": "error",
            "mensaje": "Formato de imagen no compatible."
        }

    imagen_validada = cv2.imread(str(ruta_imagen))

    if imagen_validada is None:
        return {
            "estado": "error",
            "mensaje": "El archivo no contiene una imagen válida."
        }

    try:
        rostros = DeepFace.extract_faces(
            img_path=imagen,
            enforce_detection=True
        )

        return {
            "estado": "presente" if len(rostros) > 0 else "ausente",
            "cantidad": len(rostros)
        }

    except ValueError as error:
        if "Face could not be detected" in str(error):
            return {
                "estado": "ausente",
                "cantidad": 0
            }

        return {
            "estado": "error",
            "mensaje": str(error)
        }

    except Exception as error:
        return {
            "estado": "error",
            "mensaje": str(error)
        }