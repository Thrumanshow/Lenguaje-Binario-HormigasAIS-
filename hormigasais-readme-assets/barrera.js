// barrera.js
function validarImagen(fileName) {
  const permitido = /\.(png|jpg|jpeg|gif)$/i;
  if (!permitido.test(fileName)) {
    throw new Error("Archivo no permitido. Solo imágenes válidas (png, jpg, jpeg, gif).");
  }
  if (!fileName.startsWith("hormigasais_")) {
    throw new Error("El nombre del archivo debe comenzar con 'hormigasais_'.");
  }
  return true;
}

// Ejemplo de uso
try {
  validarImagen("hormigasais_logo.png");
  console.log("Imagen validada ✅");
} catch (err) {
  console.error("Error:", err.message);
}
