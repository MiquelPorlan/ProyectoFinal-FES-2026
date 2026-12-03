tabla = [(111, '11'), (108, '10'), (97, '01'), (72, '00')]
texto = b'Hola'
textoComprimido = ''
codigos = [""] * 256                  # crea una lista con 256 opciones, las mismas qu ¡e posibles simbolos tenemos
print(codigos)
for simbolo, codigo in tabla:         # recorre nuestra tabla y cologa nuestro, indice como un codigo de la posicion a la que equivale ese byte
    codigos[simbolo] = codigo
print(codigos)

# for simbolo in texto:                             # se recorre los simbolos de la palabra
#     for opcion in range(256):                     # se recorre las posiciones de la lista de codigos
#         if opcion == byte:                        # si una posicion coincide con el simbolo que estamos mirando 
#             textoComprimido += codigos[opcion]    # agreagamos el codigo a la cadena de texto comprimido
#             break                                 # salimos del bucle de comparacion para ir al siguiente simbolo


textoComprimido = "".join(map(codigos.__getitem__, texto)) 
            # la funcion map hace lo anterior de forma mas eficiente, lo que ahorra tiempo
            # tambien usamos join para unir los valores que nos devuelve la funcion map a una cadena vacia.

print(textoComprimido)


            

       
    
