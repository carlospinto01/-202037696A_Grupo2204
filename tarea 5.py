import builtins
import unicodedata

# Diccionario de registros Modbus (Tarea 3 - TUF-2000M)
MODBUS_TUF = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding",
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input",
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding",
    },
}

NOMBRES_REGISTROS = {
    "caudal instantaneo": "0x01",
    "velocidad del fluido": "0x03",
    "totalizador positivo": "0x09",
}

MAX_INTENTOS = 5


def normalizar_texto(texto):
    """Convierte a minúsculas y elimina tildes."""
    texto_norm = unicodedata.normalize("NFD", texto.strip().lower())
    return "".join(
        c for c in texto_norm if unicodedata.category(c) != "Mn"
    )


def consultar_registro(entrada):
    """Busca una dirección o nombre en el mapa Modbus."""
    clave = normalizar_texto(entrada)
    direccion = NOMBRES_REGISTROS.get(clave, clave)
    return direccion, MODBUS_TUF.get(direccion)


def ejecutar_consulta_modbus():
    """Interfaz de consulta segura para registros TUF-2000M."""
    print("\n--- CONSULTA DE REGISTROS MODBUS (TUF-2000M) ---")
    for intento in range(1, MAX_INTENTOS + 1):
        entrada = input(
            f"[{intento}/{MAX_INTENTOS}] Dirección (0x01) o nombre: "
        )
        direccion, registro = consultar_registro(entrada)

        if registro is None:
            print(f"Registro '{entrada}' no encontrado.\n")
            continue

        print(f"\nRegistro {direccion}")
        print(f"Unidad       : {registro.get('unit')}")
        print(f"Multiplicador: {registro.get('multiplier')}")
        print(f"Tipo Modbus  : {registro.get('modbus_type')}\n")
        return

    print("Se alcanzó el máximo de intentos.")


def simular_control_presion():
    """Lógica de dosificación de gas (Tarea 2 - XMLP010BC71F)."""
    print("\n--- CONTROL DE PRESIÓN EN RED DE GAS ---")
    try:
        presion = float(input("Ingrese presión inicial (bar): "))
    except ValueError:
        print("Error: Debe ingresar un valor numérico.")
        return

    for lectura in range(10):
        if presion >= 6.0:
            print("CRÍTICO: Ruptura inminente. Abortar.")
            break

        if presion < 2.0:
            print("Acción: Inyectando presión a la red")
            presion += 0.5
        elif presion <= 4.5:
            print("Acción: Flujo nominal estabilizado")
            presion += 0.1
        else:
            print("Acción: Purga de emergencia abierta")
            presion -= 0.8

        print(f"Lectura {lectura + 1}: {presion:.1f} bar")


if __name__ == "__main__":
    consultar = True
    while consultar:
        print("\n=== SISTEMA DE MONITOREO INDUSTRIAL ===")
        print("1. Consultar mapa Modbus (TUF-2000M)")
        print("2. Simular control de presión (Gas Natural)")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ejecutar_consulta_modbus()
        elif opcion == "2":
            simular_control_presion()
        elif opcion == "3":
            consultar = False
        else:
            print("Opción no válida.")
