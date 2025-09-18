// ejemplo_binario_lbh.js
const { decodeBinary } = require('./patch_id/lbh_parser');

const archivo = './patch_id/02091401180915.png';
const codigo = decodeBinary(archivo);
console.log(`Archivo: ${archivo} Código LBH: ${codigo} Palabra decodificada: BINARIO`);
