import unicodedata

modbus_tuf = {
    "0x01": {"unit": "m3/h", "multiplier": 0.1,"modbus_type": "Holding"},
    "0x03": {"unit": "m/s","multiplier": 0.01,"modbus_type": "Input"},
    "0x09": {"unit": "m3","multiplier": 1.0,"modbus_type": "Holding"},
}

NOMBRES = {
    "caudal instantaneo": "0x01",
    "velocidad del fluido": "0x03",
    "totalizador positivo": "0x09",
}
MAX_INTENTOS = 5

def normalizar(texto):
    """Minusculas y sin tildes para comparar de forma tolerante."""
    texto = unicodedata.normalize("NFD", texto.strip().lower())
    return "".join(c for c in texto if unicodedata.category(c) != "Mn")

def consultar(entrada):
    clave = normalizar(entrada)
    clave = NOMBRES.get(clave, clave)   # nombre -> direccion
    return clave, modbus_tuf.get(clave) # None si no existe

for intento in range(1, MAX_INTENTOS + 1):
    entrada = input(f"[{intento}/{MAX_INTENTOS}] Direccion (0x01) o nombre: ")
    direccion, registro = consultar(entrada)
    if registro is None:
        print(f"  Registro '{entrada}' no encontrado.\n")
        continue
    print(f"\n  Registro {direccion}")
    print(f"  Unidad       : {registro.get('unit')}")
    print(f"  Multiplicador: {registro.get('multiplier')}")
    print(f"  Tipo Modbus  : {registro.get('modbus_type')}\n")
    break
else:
    print("Se alcanzo el maximo de intentos. Fin del programa.")
