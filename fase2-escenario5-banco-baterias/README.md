Aporte individual - Tarea 2
Escenario 5: Gestion de voltaje en banco de baterias.
Archivo principal: escenario5.py

TAREA 2 – ESCENARIO 5: Gestión de voltaje en banco de baterías de 24 V

Archivo: escenario5.py

Este módulo simula un sistema de supervisión y protección de un banco de baterías de 24 V, tomando como referencia el sensor INA219.

Su funcionamiento consiste en evaluar periódicamente el voltaje y determinar qué condición de protección debe activarse:

Sobretensión: cuando el voltaje supera los 30 V, genera una alerta y detiene el sistema.

Baja tensión: cuando el voltaje es inferior a 21 V, simula la desconexión de una carga no prioritaria.

Rango operativo: cuando el voltaje está entre 21 V y 27,5 V, indica que el sistema se encuentra en condiciones normales de operación.

Protección térmica: cuando supera el rango operativo sin alcanzar el límite de sobretensión, simula la activación del disipador térmico y una reducción del voltaje.

También incorpora un límite de 10 ciclos para evitar una ejecución indefinida.

Importante: es una simulación lógica con valores de voltaje definidos en el código; todavía no realiza lecturas físicas del INA219.
