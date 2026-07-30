#Tabla de verdad
#Para los test, simplemente ejecute main.py para definir las funciones
#En este archivo encontrará las entradas a las funciones definidas
#Para las salidas simplemente ejecute el archivo tests.py

#Primero traemos las funciones definidas
from main import generar_tabla_verdad, evaluar_expresion

#Creamos funciones para las expresiones a evaluar
def exp1(P, Q, R, S):
    # Esto simboliza: (P ∧ Q) ∨ (¬R)
    return (P and Q) or (not R)

def exp2(P, Q, R, S):
    # Esto simboliza: (P ⊕ Q) ∧ R
    return (P ^ Q) and R

def exp3(P, Q, R, S):
    # Esto simboliza: (P ∨ Q) ∧ (¬P ∨ R)
    return (P or Q) and ((not P) or R)

#Ahora generamos las tablas de verdad para cada expresión:
print("Prueba 1:")
print(generar_tabla_verdad("(P ∧ Q) ∨ (¬R)", exp1))
print("Prueba 2:")
print(generar_tabla_verdad("(P ⊕ Q) ∧ R", exp2))
print("Prueba 3:")  
print(generar_tabla_verdad("(P ∨ Q) ∧ (¬P ∨ R)", exp3))

#Aquí vemos que funcione en ciertos valores de verdad:
print("Prueba de evaluación de expresiones:")
print("Evaluando exp1 con P=True, Q=False, R=True, S=False:")
print(evaluar_expresion(True, False, True, False, exp1))
print("Evaluando exp2 con P=True, Q=True, R=False, S=True:")
print(evaluar_expresion(True, True, False, True, exp2))
print("Evaluando exp3 con P=True, Q=False, R=True, S=False:")
print(evaluar_expresion(True, False, True, False, exp3))