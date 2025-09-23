// ejemplo_validar_patchid.js
// Validación automática de recursos con Lenguaje Binario HormigasAIS en Node.js

const fs = require("fs");
const path = require("path");

// Carpeta donde se guardan los patch_id
const PATCH_ID_DIR = path.join(__dirname, "..", "patch_id");

function cargarPatchIds() {
  /**
   * Lee automáticamente todos los patch_id registrados en la carpeta.
   * Retorna un diccionario con {id_binario: recurso_asociado}.
   */
  let recursos = {};
  const archivos = fs.readdirSync(PATCH_ID_DIR);

  archivos.forEach((archivo) => {
    const ruta = path.join(PATCH_ID_DIR, archivo);
    if (fs.statSync(ruta).isFile()) {
      const contenido = fs.readFileSync(ruta, "utf-8").trim();
      // Nombre del archivo = ID binario
      // Contenido = recurso asociado
      recursos[archivo] = contenido;
    }
  });

  return recursos;
}

function validarRecurso(lbhId, recursos) {
  /**
   * Valida un recurso usando el identificador binario HormigasAIS.
   * Retorna el recurso asociado si es válido, de lo contrario null.
   */
  return recursos[lbhId] || null;
}

function cargarRecurso(lbhId, recursos) {
  const recurso = validarRecurso(lbhId, recursos);
  if (recurso) {
    console.log(`✅ Recurso validado: ${recurso} (ID: ${lbhId})`);
    return recurso;
  } else {
    console.log(`❌ ID no válido: ${lbhId}`);
    return null;
  }
}

// Main
(function () {
  const recursos = cargarPatchIds();
  console.log(`📂 Patch IDs cargados: ${Object.keys(recursos).length} encontrados.`);

  // Probar con un ID real de tu repo
  const testId = "1205140721011005-02091401180915-08151813090701190109";
  cargarRecurso(testId, recursos);
})();
