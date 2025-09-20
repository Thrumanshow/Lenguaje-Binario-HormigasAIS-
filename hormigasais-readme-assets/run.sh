#!/bin/bash
# Uso: ./run.sh imagen_original.png

ORIGINAL="$1"
if [ -z "$ORIGINAL" ]; then
  echo "Uso: ./run.sh <archivo_imagen>"
  exit 1
fi

# Validar con barrera.js
node barrera.js "$ORIGINAL"
if [ $? -ne 0 ]; then
  echo "❌ Validación fallida. Proceso detenido."
  exit 1
fi

# Crear carpeta assets si no existe
mkdir -p assets

# Optimizar imagen
OUTPUT="assets/$(basename "$ORIGINAL" .png)_opt.jpg"
python3 optimizador.py "$ORIGINAL" "$OUTPUT"

echo "✅ Proceso completado. Imagen lista en $OUTPUT"
