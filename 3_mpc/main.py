#MPC
#Para usar este programa, simplemente ejecute este archivo (main.py)
#Luego en el archivo de tests.py, podrá probar lo definido aquí.

#Primero importamos la librería random, ya que la necesitaremos para generar
#Los números aleatorios para poder dividir las notas
import random

#Creamos la función para el MPC, recibiendo el array de notas y el módulo que se va a usar
def MPC_basico(notas, modulo):
#Primero verificamos que las notas estén en el rango permitido, en caso de que no, la función
# No se ejecutará e imprimirá un mensaje de error, devolviendo None  
  for i in notas:
    if i < 0 or i > 50:
      print("Las notas deben estar entre 0 y 50")
      return None

#Inicializamos los arrays que van a contener las notas de cada servidor
  serv1 = []
  serv2 = []
  serv3 = []

#Por cada valor en las notas, generamos 2 números aleatorios entre 0 y el módulo,
# y calculamos el tercer número como la diferencia entre la nota y los dos números aleatorios
# con módulo al valor del módulo, para que la suma de los números sea igual a i.
  for i in notas:
    s1 = random.randint(0, modulo - 1)
    s2 = random.randint(0, modulo - 1)
    s3 = (i - s1 - s2) % modulo

#Ingresamos los valores a los servidores
    serv1.append(s1)
    serv2.append(s2)
    serv3.append(s3)
#Inicializamos las variables que van a contener la suma de las notas de cada servidor
  suma_serv1 = 0
  suma_serv2 = 0
  suma_serv3 = 0

#Realizamos la suma de las notas por cada servidor
  for j in serv1:
      suma_serv1 += j
  for k in serv2:
      suma_serv2 += k
  for l in serv3:
      suma_serv3 += l

#A la suma anterior le aplicamos el módulo para que no se desborde
  suma_serv1 = suma_serv1 % modulo
  suma_serv2 = suma_serv2 % modulo
  suma_serv3 = suma_serv3 % modulo
#Calculamos la suma total de las notas y el promedio, aplicando el módulo a la suma total
  suma_total = (suma_serv1 + suma_serv2 + suma_serv3) % modulo
  promedio = suma_total / len(notas)
#Finalmente, devolvemos los valores de la suma total y el promedio.
  return suma_total, promedio