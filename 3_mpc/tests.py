#MPC
#Para los test, simplemente ejecute main.py para definir las funciones
#En este archivo encontrará las entradas a las funciones definidas
#Para las salidas simplemente ejecute el archivo tests.py

#Importamos la función que vamos a probar
from main import MPC_basico

#Probaremos usando como notas [40, 35, 50 y 25], además, usaremos un módulo grande como 1000003
print("Prueba 1:")
print("Con las notas dadas, la suma total y el promedio son respectivamente:", MPC_basico([40, 35, 50, 25], 1000003), "\n")

#Ahora usaremos las notas [10, 20, 30, 40, 50] y de nuevo, un módulo grande (999999)
print("Prueba 2:")
print("Con las notas dadas, la suma total y el promedio son respectivamente:", MPC_basico([10, 20, 30, 40, 50], 999999), "\n")

#Por ultimo usaremos las notas [100, 90, 80, 70, 60] y un módulo grande (1234567)
print("Prueba 3:")
print("Con las notas dadas, la suma total y el promedio son respectivamente:", MPC_basico([100, 90, 80, 70, 60], 1234567), "\n")