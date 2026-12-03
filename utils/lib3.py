import struct
import ast
import heapq
from collections import Counter

def leerArchivo(ruta):
    ## leemos en binario para asegurar que se pueda guardar cualquier archivo
    with open(ruta, 'rb') as file:
        return file.read()

def crearTabla(datos):
    
    ## crear el arbol con los datos que tenemos ##
    
    tabla = Counter(datos)          # crea una tabla con formato de diccionario --> {simbolo: nº veces que se repite}

    pila = [(frec, simbolo, simbolo) for simbolo, frec in tabla.items()] # convierte la tabla a una pila, que guarda primero los valores mas pequeños
    heapq.heapify(pila)
    indice = 256                    # los simbolos usan 0-255, los nodos internos 256 en adelante
    
    while len(pila) > 1:                                                # se recorre los elementos de la pila, hasta que en esta solo quede uno o menos
        f1, _, nodo1 = heapq.heappop(pila)                              # se extraen dos elementos con la informacion de su frecuencia de aparicion y el simbolo que representa
        f2, _, nodo2 = heapq.heappop(pila)                              # se devuelve a la fila ambos elementos , creando una rama superior resultado de unir las ramas inferiores
        heapq.heappush(pila, (f1 + f2, indice, (nodo1, nodo2)))         #
        indice += 1                                                     # cada indice es unico y se usa para evitar que se produzcan errores al intentar comparar el tercer elemento
    
    pila = pila[0][2] # limpiar los valores de frecuancia y indice que solo se usan para crear el arbol
    
    ## asignar los codigos para movernos por el arbol ##
    
    tabla = []                                       # Tabla de salida, contiene el simbolo a representar y su codigo en el arbol.
    tablaTemp = [(pila, "")]                         # Tabla temporal en donde iremos procesado el arbol
    while tablaTemp:
        rama, codigo = tablaTemp.pop()                          # se sacan los valores de la tabla temporal para trabajar con ellos
        if isinstance(rama, tuple):                             # si la rama contiene otras ramas 
            tablaTemp.append((rama[0], codigo + "0"))           # a la primera (la de la izquierda) se le asigna 0  
            tablaTemp.append((rama[1], codigo + "1"))           # a la segunda  (la de la derecha)  se le asigna 1
        else:                                                   # si la rama no contiene otras ramas, es decir se ha llegado al final
            tabla.append((rama, codigo))                        # se guarda el final con su codigo
    
    return tabla
            