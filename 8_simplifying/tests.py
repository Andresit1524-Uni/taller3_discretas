#Simplificación de funciones booleanas usando el algoritmo de Quine-McCluskey
#Para los test, simplemente ejecute main.py para definir las funciones
#En este archivo encontrará las entradas a las funciones definidas
#Para las salidas simplemente ejecute el archivo tests.py

#Importamos las funciones definidas en main.py
from main import simplificar_quine_mccluskey, formato_sop, verificar_tablas_iguales

num_vars = 3
minterminos_prueba = [1, 3, 5, 7]
variables = ['A', 'B', 'C'][:num_vars]

print("Prueba 1:")
print("=" * 55)
print(f"MIN TÉRMINOS ENTRADA: {minterminos_prueba}")
print("=" * 55)

# Ejecutamos nuestro algoritmo de simplificación de Quine-McCluskey
implicantes = simplificar_quine_mccluskey(minterminos_prueba, num_vars)
expresion_legible = formato_sop(implicantes, variables)
print(f"Salida de nuestro algoritmo (SOP): {expresion_legible}")

#Luego comprobamos que la salida de nuestro algoritmo es equivalente a la función booleana original
es_equivalente = verificar_tablas_iguales(minterminos_prueba, implicantes, num_vars)
print(f"¿Las tablas de verdad son idénticas?: {'SÍ' if es_equivalente else 'NO'} \n")

minterminos_prueba2 = [0, 1, 2, 5, 6, 7]
print("Prueba 2:")
print("=" * 55)
print(f"MIN TÉRMINOS ENTRADA: {minterminos_prueba2}")
print("=" * 55)

# Ejecutamos nuestro algoritmo de simplificación de Quine-McCluskey
implicantes2 = simplificar_quine_mccluskey(minterminos_prueba2, num_vars)
expresion_legible2 = formato_sop(implicantes2, variables)
print(f"Salida de nuestro algoritmo (SOP): {expresion_legible2}")

#Luego comprobamos que la salida de nuestro algoritmo es equivalente a la función booleana original
es_equivalente2 = verificar_tablas_iguales(minterminos_prueba2, implicantes2, num_vars)
print(f"¿Las tablas de verdad son idénticas?: {'SÍ' if es_equivalente2 else 'NO'} \n")

print("Prueba 3:")
print("=" * 55)
minterminos_prueba3 = [0, 1, 2, 3, 4, 5, 6, 7]
print(f"MIN TÉRMINOS ENTRADA: {minterminos_prueba3}")
print("=" * 55)

# Ejecutamos nuestro algoritmo de simplificación de Quine-McCluskey
implicantes3 = simplificar_quine_mccluskey(minterminos_prueba3, num_vars)
expresion_legible3 = formato_sop(implicantes3, variables)
print(f"Salida de nuestro algoritmo (SOP): {expresion_legible3}")

#Luego comprobamos que la salida de nuestro algoritmo es equivalente a la función booleana original
es_equivalente3 = verificar_tablas_iguales(minterminos_prueba3, implicantes3, num_vars)
print(f"¿Las tablas de verdad son idénticas?: {'SÍ' if es_equivalente3 else 'NO'} \n")  