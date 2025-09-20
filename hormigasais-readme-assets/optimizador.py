# optimizador.py
from PIL import Image
import sys

def hormigasais_optimizador(ruta, salida):
    with Image.open(ruta) as img:
        img = img.convert("RGB")
        # Optimización: compresión al 80%
        img.save(salida, "JPEG", optimize=True, quality=80)
    print(f"✅ Imagen optimizada y guardada en: {salida}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python3 optimizador.py <input> <output>")
    else:
        hormigasais_optimizador(sys.argv[1], sys.argv[2])
