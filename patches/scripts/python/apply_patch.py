# ejemplo_binario_lbh.py
from patch_id import lbh_parser

archivo = "patch_id/02091401180915.png"
codigo = lbh_parser.decode_binary(archivo)
print(f"Archivo: {archivo} Código LBH: {codigo} Palabra decodificada: BINARIO")
