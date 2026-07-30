#Simplificación de funciones booleanas usando el algoritmo de Quine-McCluskey
#Para usar este programa, simplemente ejecute este archivo (main.py)
#Luego en el archivo de tests.py, podrá probar lo definido aquí.


import itertools # Importa itertools para generar combinaciones

# Convierte un número de mintermino a su representación binaria.
#  m es el número decimal del mintermino mientras que 
# num_variables es el número total de variables para rellenar con ceros a la izquierda.
def mintermino_a_binario(m, num_variables):
    return format(m, f'0{num_variables}b')

# Compara dos cadenas binarias y determina si difieren en exactamente un bit.
# bin 1 y bin 2 son las cadenas binarias a comparar.
# Retorna una nueva cadena con '-' en la posición diferente si solo difieren en un bit, de lo contrario no retorna nada.
def difiere_en_un_bit(bin1, bin2):
    diferencias = 0
    resultado = []
    # Aqui se itera sobre los bits (numeros en el codigo binario) de ambas cadenas, si los bits son diferentes
    #Se aumenta el contador de diferencias y se añade un -, si no, simplemente se añade el bit
    for d1, d2 in zip(bin1, bin2): 
        if d1 != d2: 
            diferencias += 1 
            resultado.append('-')
        else:
            resultado.append(d1)
    # Si hay exactamente una diferencia, devuelve la cadena resultante, sino, no retorna nada
    return "".join(resultado) if diferencias == 1 else None

# Hacemos la función que implementa el algoritmo de Quine-McCluskey para simplificar minterminos.
def simplificar_quine_mccluskey(minterminos, num_variables):
    # Convertimos los minterminos decimales a sus representaciones binarias
    grupos = [mintermino_a_binario(m, num_variables) for m in minterminos]
    implicantes_primos = set()

    #creamos una variable para controlar el bucle e inicializamos con los valores de los grupos de
    # binarios de los mintérminos
    hay_agrupaciones = True 
    actuales = set(grupos) 

    #iteramos hasta que no haya más agrupaciones de términos para el algoritmo
    while hay_agrupaciones: 
        siguiente_nivel = set() 
        agrupados = set() 
        lista_actual = list(actuales) 
        #iteramos sobre los términos actuales y los comparamos con los siguientes
        for i in range(len(lista_actual)): # Itera sobre los términos actuales
            for j in range(i + 1, len(lista_actual)): # Compara cada término con los siguientes
                # Aquí agrupamos los términos
                agrupado = difiere_en_un_bit(lista_actual[i], lista_actual[j])
                #En caso de poder agrupar, añadimos el nuevo implicante al siguiente nivel
                #y marcamos los términos originales como agrupados
                if agrupado: # Si se pudo agrupar
                    siguiente_nivel.add(agrupado)
                    agrupados.add(lista_actual[i])
                    agrupados.add(lista_actual[j])
        
        # Los términos que no fueron agrupados en este nivel son implicantes primos
        implicantes_primos.update(actuales - agrupados)

        #Si no se generaron más implicantes, entonces acabamos de iterar
        #Si se generaron, avanzamos hacia el siguiente nivel y finalmente devolvermos los 
        #implicantes primos
        if not siguiente_nivel: 
            hay_agrupaciones = False
        else:
            actuales = siguiente_nivel 

    return implicantes_primos 

# Ahora tenemos que convertir esos patrones binarios a una expresión booleana
def binario_a_expresion(patron_binario, variables):
    partes = [] 
    #Iteramos sobre el patrón y las variables, si el bit es 1, está presente en forma positiva
    #Si no, está en forma negativa
    for bit, var in zip(patron_binario, variables):
        if bit == '1':
            partes.append(var) 
        elif bit == '0':
            partes.append(f"(not {var})") 
    # Une las partes con " and " si hay alguna, de lo contrario devuelve "True" (para implicantes vacíos o triviales)
    return " and ".join(partes) if partes else "True"

#Finalmente hacemos la funcion para convertir todo a una suma de productos
def formato_sop(implicantes, variables):
    terminos = []
    #iteramos sobre los implicantes primos para construir las partes de los términos
    for i in implicantes:
        partes = []
        for bit, var in zip(i, variables): 
            if bit == '1':
                partes.append(var) 
            elif bit == '0':
                partes.append(f"¬{var}") 
  
        terminos.append("".join(partes) if partes else "1")
 
    return " ∨ ".join(terminos)

#Ahora haremos la función para verificar que ambas tablas sean iguales

# Función para evaluar una expresión booleana original a partir de sus minterminos.
def evaluar_expresion_original(minterminos, valores_dict, variables):
    m_val = 0
    # Itera sobre las variables para construir un valor binario a partir de los valores booleanos y
    # Desplazando el valor actual a la izquierda y añadiendo el bit de la variable
    for i, var in enumerate(variables):
        m_val = (m_val << 1) | int(valores_dict[var])
    # Retorna 1 si el valor binario resultante (la combinación de entrada) se encuentra entre los minterminos de la función,
    # lo que significa que la expresión es True para esta entrada. De lo contrario, retorna 0.
    return 1 if m_val in minterminos else 0

# Función para evaluar una expresión booleana simplificada a partir de sus implicantes primos.
def evaluar_expresion_simplificada(implicantes, valores_dict, variables):
    # Itera sobre cada implicante primo de la expresión simplificada y verificamos si la combinación de entrada actual coincide con el implicante.
    for imp in implicantes: 
        coincide = True 
        # Compara cada bit del implicante con el valor de la variable correspondiente en la combinación de entrada.
        for bit, var in zip(imp, variables):
            val_bool = valores_dict[var] 

            # Verifica si hay una contradicción entre el implicante y la combinación de entrada:
            # - Si el bit del implicante es '1' (la variable debe ser True) y la variable es False.
            # - Si el bit del implicante es '0' (la variable debe ser False) y la variable es True.
            if (bit == '1' and not val_bool) or (bit == '0' and val_bool):
                coincide = False 
                break 
        if coincide: 
            return 1 
    # Si la combinación de entrada no coincide con ningún implicante primo después de revisar todos entonces retornamos 0
    return 0
# Función para verificar si la tabla de verdad de una expresión original (minterminos) y una simplificada (implicantes) son lógicamente equivalentes.
def verificar_tablas_iguales(minterminos, implicantes, num_vars):
    variables = ['A', 'B', 'C', 'D'][:num_vars] 
    # Genera todas las posibles combinaciones de valores True/False para el número de variables.
    combinaciones = list(itertools.product([True, False], repeat=num_vars))

    # Itera sobre cada posible combinación de entradas.
    for comb in combinaciones: 
        valores = dict(zip(variables, comb)) 
        # Evalúa la expresión original y la simplificada con la misma combinación de entradas.
        res_orig = evaluar_expresion_original(minterminos, valores, variables)
        res_simp = evaluar_expresion_simplificada(implicantes, valores, variables)
        # Si los resultados de la expresión original y simplificada no coinciden para alguna combinación entonces
        # Las entradas no son iguales, en caso contrario si lo son
        if res_orig != res_simp: 
            return False 
    return True 