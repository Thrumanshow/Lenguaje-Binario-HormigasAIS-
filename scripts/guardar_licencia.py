from pathlib import Path
import os

# Contenido de la licencia
license_content = """# 📄 LICENSE.HORMIGASAIS

Lenguaje Binario HormigasAIS (LBH) - Licencia de Uso y Distribución
Versión 1.0 – 2025

Copyright (c) 2025 Cristhiam Quiñonez | HormigasAIS

... (contenido completo de la licencia)
"""

# Guardar archivo en la carpeta actual
file_path = Path("LICENSE.HORMIGASAIS.md")
file_path.write_text(license_content, encoding="utf-8")
print(f"Archivo guardado en: {file_path.resolve()}")

# Opcional: añadir al repositorio Git y hacer commit
os.system("git add LICENSE.HORMIGASAIS.md")
os.system('git commit -m "Agregar LICENSE.HORMIGASAIS.md actualizado"')
print("Archivo agregado y commit realizado en Git.")
