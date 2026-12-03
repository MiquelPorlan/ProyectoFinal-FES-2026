arbol = (72, 97), (108, 111)

tabla = []                                       # Tabla de salida, contiene el simbolo a representar y su codigo en el arbol.
tablaTemp = [(arbol, "")]                        # Tabla temporal en donde iremos procesado el arbol
while tablaTemp:
    rama, codigo = tablaTemp.pop()                          # se sacan los valores de la tabla temporal para trabajar con ellos
    if isinstance(rama, tuple):                             # si la rama contiene otras ramas 
        tablaTemp.append((rama[0], codigo + "0"))           # a la primera (la de la izquierda) se le asigna 0  
        tablaTemp.append((rama[1], codigo + "1"))           # a la segunda  (la de la derecha)  se le asigna 1
    else:                                                   # si la rama no contiene otras ramas, es decir se ha llegado al final
        tabla.append((rama, codigo))                        # se guarda el final con su codigo

print(tabla)
