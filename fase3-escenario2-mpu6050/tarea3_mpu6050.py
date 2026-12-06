# TAREA 3 - ESCENARIO 2: SENSOR MPU6050
# Diccionario de consulta de registros del acelerometro
# y gestion de energia.

registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0xFF,
        "sampling_rate": 0  # No aplica a este registro
    }
}

# La tasa de 1000 Hz corresponde a la tasa base
# de actualizacion del acelerometro.
# El valor 0 indica que no aplica a PWR_MGMT_1.


# Limitar el número de intentos de consulta
MAX_INTENTOS = 3


def normalizar_consulta(consulta):
    """Normaliza una direccion hexadecimal o nombre de registro."""
    consulta = consulta.strip()

    if consulta.lower().startswith("0x"):
        return "0x" + consulta[2:].upper()

    return consulta.upper()


def buscar_registro(consulta):
    """Busca un registro por direccion o por nombre."""
    direccion = normalizar_consulta(consulta)

    # Busqueda directa por direccion
    datos = registro_mpu.get(direccion)

    if datos is not None:
        return direccion, datos

    # Busqueda por nombre del registro
    for clave, informacion in registro_mpu.items():
        if informacion.get("register_name") == direccion:
            return clave, informacion

    return None, None


def mostrar_registro(direccion, datos):
    """Presenta ordenadamente la informacion del registro."""
    print("\nREGISTRO ENCONTRADO")
    print("-" * 35)
    print(f"Direccion: {direccion}")
    print(f"Nombre: {datos.get('register_name')}")
    print(f"Mascara de bits: {hex(datos.get('bit_mask'))}")

    frecuencia = datos.get("sampling_rate")

    if frecuencia == 0:
        print("Frecuencia de muestreo: No aplica")
    else:
        print(f"Frecuencia de muestreo: {frecuencia} Hz")


def ejecutar_consulta():
    """Ejecuta la consulta con un maximo de tres intentos."""
    print("=" * 40)
    print("CONSULTA DE REGISTROS DEL MPU6050")
    print("=" * 40)
    print("Direcciones disponibles: 0x3B, 0x3D, 0x6B")
    print("Puede consultar por direccion o nombre.")

    for intento in range(1, MAX_INTENTOS + 1):
        consulta = input(
            "\nIngrese la direccion hexadecimal "
            "o el nombre del registro: "
        )

        if not consulta.strip():
            print("Error: la consulta no puede estar vacia.")
            print(f"Intento {intento} de {MAX_INTENTOS}.")
            continue

        direccion, datos = buscar_registro(consulta)

        if datos is not None:
            mostrar_registro(direccion, datos)
            return

        print("Error controlado: registro no encontrado.")
        print(f"Intento {intento} de {MAX_INTENTOS}.")

    print("\nSe alcanzo el limite de intentos.")
    print("Finalizando la consulta.")


if __name__ == "__main__":
    ejecutar_consulta()
