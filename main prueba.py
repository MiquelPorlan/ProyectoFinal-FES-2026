from utils.lib1 import * 

## crear tabla ##

texto = leerArchivo("Archivos de prueba/archivo_texto_10MB.txt")
tabla = crearTabla(texto)

## comprimir texto ##

lista =list(texto)
textoComprimido = ''

for i in lista:
    for caracter, indice in tabla:
        if caracter == i:
            textoComprimido += str(indice)

escriu_MKI("Archivos de prueba/archivo comprimido.MKI","nombre del archivo",tabla,textoComprimido)



## descomprimir texto ##

ruta, taula, b_dadesllegir_MKI= llegir_MKI("Archivos de prueba/archivo comprimido.MKI")

lista = list(textoComprimido)
textoDescomprimido = ''
n = 0
for i in lista:
    if i == '0':
        textoDescomprimido += tabla[n][0]
        n = 0
    else:
        n += 1
        
guardarArchivoDescomprimido(textoDescomprimido,'Archivos de prueba/descomprimido de pruebas.txt')


