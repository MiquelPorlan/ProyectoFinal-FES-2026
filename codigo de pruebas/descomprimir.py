tabla = (111, '11'), (108, '10'), (97, '01'), (72, '00')
datos = '00111001'


inverso = {codigo: simbolo for simbolo, codigo in tabla} #convierte la tabla en un diccionario con el formato --> {codigo: simbolo}
print(inverso)

salida = bytearray()                        # salida de bytes recombertidos 
temp = ''                                   # variable temporal que va leyendo el simbolo hsat que coincide con alguno de la tabla, al ser todos diferentes no puede haber confusion de simbolos
for bit in datos:                           # recorre la cadena de datos comprimidos bit a bit
        temp += bit                         # va guardando los valores que lee en una varible temporal 
        if temp in inverso:                 # si el valor que se esta guardando coincide con algun item del diccionario
            salida.append(inverso[temp])    # añade el valor del diccionario a la salida
            temp = ""                       # devuelve la variable temporal a vacio para leer de nuevo el siguiente codigo
            
print(salida)