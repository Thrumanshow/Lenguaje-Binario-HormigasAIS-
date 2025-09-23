# ejemplo_validar.py
# Ejemplo de validación anticipada con Lenguaje Binario HormigasAIS

import os

# Diccionario de recursos aprobados con sus IDs
RECURSOS_VALIDOS = {
    "1205140721011005-02091401180915-08151813090701190109": "hormigasais_logo.png"
}

def validar_recurso(lbh_id: str) -> str:
    """
    Valida un recurso usando el identificador binario HormigasAIS.
    Retorna el nombre del archivo si es válido, de lo contrario None.
    """
    return RECURSOS_VALIDOS.get(lbh_id)

def cargar_recurso(lbh_id: str):
    recurso = validar_recurso(lbh_id)
    if recurso and os.path.exists(recurso):
        print(f"✅ Recurso validado: {recurso}")
        # Aquí podrías añadir lógica para usar el recurso
        return recurso
    else:
        print("❌ Recurso no válido o no encontrado.")
        return None

if __name__ == "__main__":
    # Ejemplo: ID registrado en tu repositorio
    recurso_id = "1205140721011005-02091401180915-08151813090701190109"
    cargar_recurso(recurso_id)
