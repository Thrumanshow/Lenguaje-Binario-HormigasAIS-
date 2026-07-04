# LBH_SPEC v2.0 — Lenguaje Binario HormigasAIS
## Especificación Formal del Protocolo

**Estado:** Draft v2.0 | **Autoridad:** HormigasAIS / CLHQ
**Nodo emisor:** A16-SanMiguel-SV
**Fecha:** 2026-06-28
**Compatibilidad:** LBH-Lite (implementación actual) + LBH-Tx (extensión semántica)
**DOI:** 10.5281/zenodo.19177759
**Repo:** github.com/Thrumanshow/Lenguaje-Binario-HormigasAIS-

---

## 1. Propósito

LBH (Lenguaje Binario HormigasAIS) es un protocolo de comunicación soberano diseñado
para operar en entornos de edge computing con recursos limitados (Android/Termux, IoT,
nodos sin VPS). Permite la transmisión, certificación y verificación de activos digitales
sin depender de infraestructura centralizada.

Este documento es la especificación formal que permite a terceros implementar clientes
y servidores compatibles con LBH sin acceso al código fuente del nodo maestro A16.

---

## 2. Versiones del Protocolo

| Versión | Nombre | Estado | Descripción |
|---------|--------|--------|-------------|
| v1.x | LBH-Lite | Producción | Implementación base, encoder/decoder hex |
| v2.0 | LBH Core | Activo — esta especificación | Estandarización formal de campos |
| v2.0-Tx | LBH-Tx | Propuesta formal | Extensión semántica de transacciones |

---

## 3. Estructura de un Paquete LBH

Un paquete LBH es una cadena hexadecimal contigua con la siguiente estructura:

```
┌─────────────┬─────────────┬─────────────┬──────────────────────┐
│  HEADER     │  TYPE_CODE  │  LENGTH     │  PAYLOAD             │
│  8 chars    │  8 chars    │  8 chars    │  N chars (hex)       │
│  (4 bytes)  │  (4 bytes)  │  (4 bytes)  │  (LENGTH bytes)      │
└─────────────┴─────────────┴─────────────┴──────────────────────┘
```

**Total mínimo:** 24 caracteres hex (sin payload)
**Encoding:** Todo el frame es hexadecimal ASCII (0-9, a-f)
**Payload encoding:** UTF-8 → hex

### 3.1 Campo HEADER (posición 0–7)

Identifica el nodo emisor y la versión del protocolo.

| Posición | Descripción |
|----------|-------------|
| [0:4] | ID del nodo emisor (hex) |
| [4:8] | Versión del protocolo (hex) |

Ejemplo: `41313600` = nodo A16, versión 00

### 3.2 Campo TYPE_CODE (posición 8–15)

Define el tipo de operación del paquete.

> **NOTA DE VERSIÓN**: En LBH v1.x actual el campo TYPE_CODE es de formato libre
> — el encoder lo acepta sin validarlo y el decoder lo extrae sin interpretarlo.
> Los valores de esta tabla son la **propuesta formal de estandarización** que
> entra en vigor con LBH v2.0. Implementaciones v1.x deben tratar este campo
> como opaco y pasarlo sin modificar.

| Código (hex) | Nombre | Descripción |
|--------------|--------|-------------|
| `5345414c` | SEAL | Emisión de sello criptográfico sobre un activo |
| `56455249` | VERI | Verificación de integridad de activo sellado |
| `53594e43` | SYNC | Sincronización de estado entre nodos |
| `50494e47` | PING | Latido / health check del nodo |
| `4655454c` | FUEL | Feromona de activación (señal de colonia) |
| `41434b4b` | ACKK | Confirmación de recepción exitosa |
| `45525252` | ERRR | Error / rechazo del paquete recibido |

Derivación de referencia (Python):
```python
"SEAL".encode('utf-8').hex()  # → '5345414c'
"VERI".encode('utf-8').hex()  # → '56455249'
"SYNC".encode('utf-8').hex()  # → '53594e43'
"PING".encode('utf-8').hex()  # → '50494e47'
```

### 3.3 Campo LENGTH (posición 16–23)

Longitud del payload en bytes, codificada como entero sin signo en hex de 8 dígitos.

```python
length = len(payload.encode('utf-8'))   # bytes del payload original
formato = format(length, '08x')         # → 8 dígitos hex
```

### 3.4 Campo PAYLOAD (posición 24–fin)

Contenido de la operación. Se codifica como hexadecimal UTF-8.

```python
# Codificación
payload_hex = payload_string.encode('utf-8').hex()

# Decodificación
payload_string = bytes.fromhex(payload_hex).decode('utf-8')
```

El contenido del payload es JSON para todos los tipos excepto PING.

---

## 4. Implementación de Referencia

Extraída directamente del código de producción en
`backend/xoxo-lbh-adapter/bridge/protocol/` (Nodo A16).

### 4.1 Encoder

```python
# bridge/protocol/encoder.py — producción A16
def encode_lbh_packet(header: str, type_code: str, payload: str) -> str:
    """
    Codifica un paquete LBH-Lite.

    Args:
        header:     8 chars hex — ID nodo + versión
        type_code:  8 chars hex — tipo de operación (ver §3.2)
        payload:    string UTF-8 — contenido JSON

    Returns:
        Frame completo como string hexadecimal
    """
    payload_hex = payload.encode('utf-8').hex()
    length = format(len(payload_hex) // 2, '08x')
    return f"{header}{type_code}{length}{payload_hex}"
```

### 4.2 Decoder

```python
# bridge/protocol/decoder.py — producción A16
def decode_lbh_packet(frame: str) -> dict:
    """
    Decodifica un paquete LBH-Lite.

    Args:
        frame: string hexadecimal completo

    Returns:
        dict con header, type_code, length, payload
    """
    try:
        header      = frame[0:8]
        type_code   = frame[8:16]
        length_hex  = frame[16:24]
        payload_hex = frame[24:]

        payload = bytes.fromhex(payload_hex).decode('utf-8')

        return {
            "header":    header,
            "type_code": type_code,
            "length":    int(length_hex, 16),
            "payload":   payload
        }
    except Exception as e:
        return {"error": str(e)}
```

### 4.3 Ejemplo completo

```python
header    = "41313600"  # nodo A16, versión 00
type_code = "5345414c"  # SEAL
payload   = '{"asset":"documento.pdf","sha256":"abc123...","owner":"CLHQ"}'

frame = encode_lbh_packet(header, type_code, payload)

decoded = decode_lbh_packet(frame)
# → {"header": "41313600", "type_code": "5345414c", "length": 67, "payload": "{...}"}
```

---

## 5. Extensión Semántica: LBH-Tx

LBH-Tx es una capa semántica que opera sobre el PAYLOAD de un paquete LBH.
Especificación completa: `LHB-Tx-SPEC.md` en este mismo repositorio.

### 5.1 Clasificación de Caracteres

| Grupo | Caracteres | Función semántica |
|-------|------------|-------------------|
| A | `! @ # $ %` | Intención / Activación |
| B | `^ & *` | Permisos / Poder |
| C | `( ) [ ] { }` | Encapsulación / Dominio |
| D | `< >` | Dirección / Flujo |
| E | `= + - ×` | Operación / Transformación |
| F | `, . ; :` | Separadores lógicos |
| G | `' "` | Contexto humano / Voz |
| H | `? ¿` | Consulta / Estado incierto |
| I | `@` | Identidad / Nodo |

### 5.2 Ejemplo canónico certificado

```
Cadena LBH-Tx: !@#>×,@,@*#(#(;'v,*#^#<×[@*@&
```

Traducción: Una identidad inicia una transacción sobre un recurso validado,
lo transforma, delega ejecución, registra versión humana, eleva permisos,
retorna con cambios y asegura la operación dentro de una zona protegida enlazada.

---

## 6. Reglas de Validación

Un paquete LBH es válido si cumple todas estas condiciones:

1. `len(frame) >= 24`
2. Posiciones 0–23 contienen solo caracteres `[0-9a-f]`
3. `int(frame[16:24], 16) == len(bytes.fromhex(frame[24:]))`
4. `bytes.fromhex(frame[24:]).decode('utf-8')` no lanza excepción

```python
def validate_lbh_packet(frame: str) -> bool:
    if len(frame) < 24:
        return False
    try:
        declared_length = int(frame[16:24], 16)
        payload_bytes   = bytes.fromhex(frame[24:])
        payload_bytes.decode('utf-8')
        return declared_length == len(payload_bytes)
    except Exception:
        return False
```

---

## 7. Transporte

LBH es transport-agnostic. El mismo frame puede transmitirse por:

| Canal | Uso en producción A16 |
|-------|-----------------------|
| HTTP POST body | `api.hormigasais.com` |
| Cloudflare KV | Namespace `PHEROMONES` (feromonas digitales) |
| UDP | LBH-M2M — nodo a nodo (`~/LBH-M2M/`) |
| WebSocket | XOXO-BUS — colonia en tiempo real |
| Archivo local | Snapshots y auditoría en disco (`~/.hormigas_secrets`) |

---

## 8. Seguridad

### 8.1 Firma de activos (operación SEAL)

Flujo de producción real extraído de `experimental-lbh-verify/lbh_sello.py`:

```python
import hmac, hashlib, time, os

SECRET_KEY = os.environ.get("LBH_SECRET")   # nunca hardcodeado en producción
                                              # cargado desde ~/.hormigas_secrets

# Paso 1: hash del contenido binario del activo
sha256 = hashlib.sha256(contenido_binario).hexdigest()

# Paso 2: payload de firma estructurado
timestamp = int(time.time())
payload_firma = f"{sha256}|{propietario}|{timestamp}"

# Paso 3: firma HMAC-SHA256
firma = hmac.new(
    SECRET_KEY.encode('utf-8'),
    payload_firma.encode('utf-8'),
    hashlib.sha256
).hexdigest()
```

Archivos de salida por activo sellado:
- `<activo>.identity.lbh` — metadatos (propietario, licencia, autoridad, versión LBH)
- `<activo>.signature` — ISSUED_BY, SHA256, SIGNATURE, TIMESTAMP
- `<activo>.manifest.json` — manifiesto completo en JSON

### 8.2 Autenticación de mensajes en tránsito

Flujo de producción real extraído de `backend/xoxo-lbh-adapter/adapter/security.py`:

```python
import hmac, hashlib

class Security:
    def __init__(self, secret_key: str):
        self.secret_key = secret_key.encode('utf-8')

    def generate_hmac(self, message: str) -> str:
        """Genera HMAC-SHA256 para un frame o mensaje LBH."""
        return hmac.new(
            self.secret_key,
            message.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def validate_hmac(self, message: str, received_hmac: str) -> bool:
        """Valida HMAC con compare_digest (protección contra timing attacks)."""
        expected = self.generate_hmac(message)
        return hmac.compare_digest(expected, received_hmac)
```

### 8.3 Reglas de aplicación

| Tipo de paquete | HMAC obligatorio |
|-----------------|-----------------|
| SEAL | ✅ Sí |
| VERI | ✅ Sí |
| SYNC | Recomendado |
| PING | Opcional |
| FUEL | Recomendado |
| ACKK | Opcional |
| ERRR | Opcional |

### 8.4 Gestión de la clave secreta

La clave `LBH_SECRET` **nunca debe aparecer hardcodeada** en scripts versionados.
Patrón correcto en producción A16:

```bash
# ~/.hormigas_secrets (chmod 600, fuera del árbol git)
export LBH_SECRET="tu_clave_real_aqui"
export HORMIGAS_TOKEN="tu_pat_github"

# En cada sesión de Termux:
source ~/.hormigas_secrets
```

---

## 9. Roadmap hacia SDK

| Fase | Entregable | Estado |
|------|-----------|--------|
| I | `LBH_SPEC_v2.0.md` — esta especificación | ✅ Completado |
| II | `lbh_sdk.py` — librería Python empaquetable | Pendiente |
| III | `lbh_sdk.js` — versión Node.js/browser | Pendiente |
| IV | `test_lbh_spec.py` — suite de tests de conformidad | Pendiente |
| V | Documentación pública `docs.hormigasais.com/sdk` | Pendiente |
| VI | `pip install lbh-sdk` / `npm install lbh-sdk` | Pendiente |

---

## 10. Autoría y Certificación

**Autor:** Cristhiam Leonardo Hernández Quiñonez (CLHQ)
**Rol:** Fundador e Ingeniero de Protocolos — HormigasAIS
**Nodo:** A16-SanMiguel-SV · San Miguel, El Salvador
**Email:** clhq@hormigasais.com
**Web:** https://hormigasais.com
**DOI:** 10.5281/zenodo.19177759
**Sello inicial:** CLHQ-Q5PTRLA0
**Repo:** github.com/Thrumanshow/Lenguaje-Binario-HormigasAIS-

CERT::LBH-SPEC-V2-CLHQ

