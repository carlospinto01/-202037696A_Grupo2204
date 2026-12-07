Aporte individual - Tarea 3
Escenario 2: Consulta de registros del sensor MPU6050.
Archivo principal: tarea3_mpu6050.py

TAREA 3 – ESCENARIO 2: Diccionario de registros del sensor MPU6050

Archivo: tarea3_mpu6050.py

Este módulo implementa un diccionario de registros del sensor MPU6050 y un mecanismo de consulta para identificar información asociada a sus direcciones internas.

Actualmente contempla tres registros:

0x3B: ACCEL_XOUT_H, correspondiente al registro alto de salida del acelerómetro en el eje X.

0x3D: ACCEL_YOUT_H, correspondiente al registro alto de salida del acelerómetro en el eje Y.

0x6B: PWR_MGMT_1, relacionado con la administración de energía del sensor.

El programa permite consultar los registros mediante su dirección hexadecimal o su nombre. Además, normaliza las entradas, valida que no estén vacías, controla los errores de búsqueda y limita las consultas a tres intentos.

Cuando encuentra un registro, muestra su dirección, nombre, máscara de bits y frecuencia de muestreo cuando corresponde.

Importante: este módulo trabaja con un diccionario de datos definido en Python. No realiza todavía comunicación I²C directa ni lectura física del MPU6050.

3. Propósito de los dos aportes dentro del proyecto grupal

Los dos módulos aportan funcionalidades diferentes:

La Tarea 2 representa la supervisión y protección de un sistema de almacenamiento de energía.

La Tarea 3 proporciona una estructura organizada para consultar y administrar información de los registros de un sensor inercial.

Ambos archivos ya se encuentran publicados en sus respectivas carpetas del repositorio y fueron objeto de revisión y normalización de estilo PEP 8.

Te comparto esta descripción para que puedas identificar qué funcionalidad aporta cada módulo, evaluar cómo se pueden relacionar con la arquitectura general del proyecto y determinar si requieren alguna adaptación o adición durante la integración.
