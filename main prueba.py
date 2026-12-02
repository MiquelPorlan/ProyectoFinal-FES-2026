from utils.lib2 import * 

texto = leerArchivo("Archivos de prueba/archivo_texto.txt")
tabla = crearTabla(texto)

## comprimir texto ##
textoComprimido = comprimirTexto(texto, tabla)
escriu_MKI("Archivos de prueba/archivo comprimido.MKI", "nombre del archivo", tabla, textoComprimido)

## descomprimir texto ##
# Ahora se descomprime lo que se LEE del archivo (antes se usaba la variable en memoria)
ruta, taula, bitsLeidos = llegir_MKI("Archivos de prueba/archivo comprimido.MKI")
textoDescomprimido = descomprimirTexto(bitsLeidos, taula)

guardarArchivoDescomprimido(textoDescomprimido, "Archivos de prueba/descomprimido de pruebas.txt")







