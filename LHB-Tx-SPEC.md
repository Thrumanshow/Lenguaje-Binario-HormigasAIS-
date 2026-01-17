# LBH-Tx (Transaction Extension) - v1.0
**Estado:** Propuesta formal | **Autoridad:** HormigasAIS / CLHQ
**Compatibilidad:** LBH Core (Lenguaje-Binario-HormigasAIS)

## 1. Propósito
Habilitar transacciones simbólicas compactas mediante caracteres estándar ({{Cn}}), eliminando la dependencia de runtimes visuales.

## 2. Clasificación de Caracteres ({{Cn}})
| Grupo | Caracteres | Función |
|-------|------------|---------|
| A | ! @ # $ % | Intención / Activación |
| B | ^ & * | Permisos / Poder |
| C | ( ) [ ] { } | Encapsulación / Dominio |
| D | < > | Dirección / Flujo |
| E | = + - × | Operación / Transformación |
| F | , . ; : | Separadores lógicos |
| G | ' " | Contexto humano / voz |
| H | ? ¿ | Consulta / Estado incierto |
| I | @ | Identidad / Nodo |

## 3. Tabla Semántica LBH-Tx
- **! (INIT)**: Inicio de intención
- **@ (ID)**: Identidad / Nodo
- **# (HASH)**: Recurso validado
- **> (FLOW)**: Dirección de flujo
- **× (MUT)**: Mutación
- **{ } (CONTRACT)**: Contrato

## 4. Ejemplo Canónico
**Cadena:** `!@#>×,@,@*#(#(;'v,*#^#<×[@*@&`
**Traducción:** Una identidad inicia una transacción sobre un recurso validado, lo transforma, delega ejecución, eleva permisos y asegura la operación en zona protegida.

---
## Certificación
LBH-Tx-VALIDATED :: CLHQ (Cristhiam Leonardo Hernández Quiñonez)
