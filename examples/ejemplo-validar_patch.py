# ejemplo_validar_patchid.py
# Validación automática de recursos con Lenguaje Binario HormigasAIS

import os

# Carpeta donde se guardan los patch_id
PATCH_ID_DIR = os.path.join(os.path.dirname(__file__), "..", "patch_id")

def cargar_patch_ids():
    """
    Lee automáticamente todos los patch_id registrados en la carpeta.
    Retorna un diccionario con {id_binario: recurso_asociado}.
    """
    recursos = {}
    for archivo in os.listdir(PATCH_ID_DIR):
        ruta = os.path.join(PATCH_ID_DIR, archivo)
        if os.path.isfile(ruta):
            with open(ruta, "r", encoding="utf-8", errors="ignore") as f:
                contenido = f.read().strip()
                # Usamos el nombre del archivo como ID binario
                # y el contenido como recurso asociado
                recursos[archivo] = contenido
    return recursos

def validar_recurso(lbh_id: str, recursos: dict) -> str:
    """
    Valida un recurso usando el identificador binario HormigasAIS.
    Retorna el recurso asociado si es válido, de lo contrario None.
    """
    return recursos.get(lbh_id)

def cargar_recurso(lbh_id: str, recursos: dict):
    recurso = validar_recurso(lbh_id, recursos)
    if recurso:
        print(f"✅ Recurso validado: {recurso} (ID: {lbh_id})")
        return recurso
    else:
        print(f"❌ ID no válido: {lbh_id}")
        return None

if __name__ == "__main__":
    # Cargar todos los patch_id disponibles
    recursos = cargar_patch_ids()
    print(f"📂 Patch IDs cargados: {len(recursos)} encontrados.")

    # Probar con un ID real de tu repo
    test_id = "1205140721011005-02091401180915-08151813090701190109"
    cargar_recurso(test_id, recursos)
