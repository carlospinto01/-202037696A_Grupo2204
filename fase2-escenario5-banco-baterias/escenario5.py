# TAREA 2 - ESCENARIO 5
# Gestion de voltaje en banco de baterias de 24 V
# Sensor INA219

chequeo_baterias = True
voltios = 24.0
ciclo = 0
max_ciclos = 10

while chequeo_baterias and ciclo < max_ciclos:
    ciclo += 1

    print(f"\nLectura {ciclo}: {voltios:.1f} V")

    if voltios > 30:
        print("PELIGRO: Sobretension extrema.")
        print("Proteccion: Apertura fisica del circuito.")
        chequeo_baterias = False

    elif voltios < 21:
        print("Proteccion: Desconexion de carga no prioritaria.")
        print("Accion: Corte por baja tension.")

        # La carga no prioritaria permanece desconectada.
        chequeo_baterias = False

    elif voltios <= 27.5:
        print("Proteccion: Sistema operativo en flotacion segura.")

        # Simulacion de variacion del voltaje.
        voltios += 0.2

    else:
        print("Proteccion: Disipador termico activado.")

        # Simulacion de reduccion del voltaje.
        voltios -= 1.5

if ciclo == max_ciclos:
    print("\nFin de la simulacion: limite de ciclos alcanzado.")
elif not chequeo_baterias:
    print("\nFin de la simulacion: proteccion activada.")
