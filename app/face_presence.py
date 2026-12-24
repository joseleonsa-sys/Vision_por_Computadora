"""
Módulo para detectar la presencia de rostros
sin identificar a las personas.
"""

from deepface import DeepFace


def detectar_presencia(imagen):
    """
    Detecta la presencia de rostros sin identificar personas.
    """
    try:
        rostros = DeepFace.extract_faces(
            img_path=imagen,
            enforce_detection=True
        )

        return {
            "estado": "presente" if len(rostros) > 0 else "ausente",
            "cantidad": len(rostros)
        }

    except ValueError:
        return {
            "estado": "ausente",
            "cantidad": 0
        }

    except Exception as error:
        return {
            "estado": "error",
            "mensaje": str(error)
        }