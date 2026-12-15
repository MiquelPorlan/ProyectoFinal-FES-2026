from utils.lib3 import * 
import pathlib as Path

opcion = True
carpetaProyecto = 'Archivos de prueba/'
if opcion:
    datos = leerArchivo( 'Archivos de prueba/archivo_texto.txt' )
    tabla = crearTabla(datos)
    
    datosComprimidos = comprimirTexto(tabla, datos)
    
    escriu_MKI('Archivos de prueba/comprimido'+'.MKI','Archivos de prueba/descomprimido.txt', tabla, datosComprimidos)
#else: 
    
    ruta, tabla, datos = llegir_MKI('Archivos de prueba/comprimido.MKI')
    datosDescomprimidos = descomprimir(tabla, datos)
    with open(ruta, 'wb') as file:
        file.write(datosDescomprimidos)
        
        
archivo = 'Archivos de prueba/archivo_texto.txt'
print(Path(archivo).parser)