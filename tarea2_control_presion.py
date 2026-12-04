# Módulo Tarea 2: Lógica de control de presión en red de gas (XMLP010BC71F)

def simular_control_presion():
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
    simular_control_presion()
