#Tabla de verdad
#Para usar este programa, simplemente ejecute este archivo (main.py)
#Luego en el archivo de tests.py, podrá probar lo definido aquí.

#Importaremos la librería de itertools para no tener problemas generando
# Combinaciones y enfocarnos en lo principal del ejercicio
import itertools

#Aquí definimos la función para la tabla de verdad, siendo expresion nombre la forma
#Escrita de la expresión, y la función expresión una función que recibe los valores de P, Q, R y S 
# y devuelve el resultado de la expresión
#Para ejecutar esto con una expresión debe crear la función en la forma:
#def exp1(P, Q, R, S):
    #Esto por ejemplo representa: (P ∧ Q) ∨ (¬R)
    #return (P and Q) or (not R)
def generar_tabla_verdad(expresion_nombre, funcion_expresion):
    variables = ['P', 'Q', 'R', 'S']
    #Aquí simplemente imprimimos la parte superior de la tabla, con las variables y
    # Una columna para el resultado final
    print("tabla de verdad para: ", expresion_nombre)
    encabezado = " | ".join(variables) + " || Resultado Final"
    print(encabezado)
    print("_" * len(encabezado))

    #Aquí aprovechamos itertools, ya que este nos permite generar
    #Las combinaciones con los diferentes valores de verdad de las variables (Cuyos valores han de ser Verdadero o Falso)
    #La linea de repeat indica las 4 variables que usamos
    combinaciones = itertools.product([True, False], repeat=4)

    #Ahora por cada valor de verdad generado, usamos la función de la expresión
    #Que queremos para evaluar el resultado en esa fila, luego imprimimos estos valores
    #y el resultado final de la expresión en esa fila
    for i in combinaciones:
        resultado = funcion_expresion(*i)
        #Es importante tomar en cuenta que en circuitos usamos valores binarios (1 y 0)
        #Para expresar valores de verdad, por tanto, aquí haremos lo mismo
        # 1 es true, 0 es false. 
        entradas_str = " | ".join(str(int(valor)) for valor in i)
        res_str = str(int(resultado))
        print(entradas_str, " || ", res_str)
    print("\n")

#Finalmente creamos la función para evaluar la expresión, teniendo los valores de las
#Variables y la función de la expresión, simplemente evaluando la expresión en esos valores
#Y convirtiendo el resultado en un valor binario
def evaluar_expresion(P, Q, R, S, funcion_expresion):
    return int(funcion_expresion(P, Q, R, S))
