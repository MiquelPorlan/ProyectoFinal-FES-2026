import struct
import ast
import heapq
from collections import Counter
import sqlite3
from datetime import datetime
import tkinter as tk
from tkinter import ttk
# from zipfile import Path

## Control d'errors
from pathlib import Path   # Path per treballar amb rutes

#def leerArchivo(ruta: str):
    ## leemos en binario para asegurar que se pueda guardar cualquier archivo
    #with open(ruta, 'rb') as file:
        #return file.read()

## Control d'errors
def leerArchivo(ruta: str):
    try:                                    # intentem llegir l'arxiu
        with open(ruta, 'rb') as file:      # l'obrim en binari
            return file.read()              # retornem el contingut
    except OSError:                         # sense permisos, bloquejat, etc.
        raise ValueError('No se puede leer el archivo')   # el main mostrarà aquest missatge

def crearTabla(datos: bin):

    ## Control d'errors
    if not datos:                                     # l'arxiu està buit
        raise ValueError('El archivo está vacío')     # no hi ha res a comprimir
   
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

    # Control d'errors
    if not isinstance(pila, tuple):     # només hi ha un símbol diferent (ex: aaaa)
        return [(pila, "0")]            # li donem el codi "0" perquè no quedi buit 
    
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

def comprimirTexto(tabla: tuple, datos: bin):
    datosComprimidos = ''
    codigos = [""] * 256                  # crea una lista con 256 opciones, las mismas qu ¡e posibles simbolos tenemos
    for simbolo, codigo in tabla:         # recorre nuestra tabla y cologa nuestro, indice como un codigo de la posicion a la que equivale ese byte
        codigos[simbolo] = codigo
    datosComprimidos = "".join(map(codigos.__getitem__, datos)) 
                # la funcion map hace lo anterior de forma mas eficiente, lo que ahorra tiempo
                # tambien usamos join para unir los valores que nos devuelve la funcion map a una cadena vacia.           
    return datosComprimidos

def descomprimir(tabla: tuple, datos:bin):
    inverso = {codigo: simbolo for simbolo, codigo in tabla} #convierte la tabla en un diccionario con el formato --> {codigo: simbolo}

    salida = bytearray()                        # salida de bytes recombertidos 
    temp = ''                                   # variable temporal que va leyendo el simbolo hsat que coincide con alguno de la tabla, al ser todos diferentes no puede haber confusion de simbolos
    for bit in datos:                           # recorre la cadena de datos comprimidos bit a bit
            temp += bit                         # va guardando los valores que lee en una varible temporal 
            if temp in inverso:                 # si el valor que se esta guardando coincide con algun item del diccionario
                salida.append(inverso[temp])    # añade el valor del diccionario a la salida
                temp = ""                       # devuelve la variable temporal a vacio para leer de nuevo el siguiente codigo

## Control d'errors   
    if temp:                                          # han sobrat bits sense traduir
        raise ValueError('Archivo MKI dañado')        # la taula i les dades no quadren
    
    return salida

def escriu_MKI(arxiu: str, nom: str, taula: list, dades: str):
    b_ruta = nom.encode("utf-8")
    b_taula = str(taula).encode("utf-8")

    # Empaquetamos los bits en bytes reales (8 bits = 1 byte)
    n_bits = len(dades)
    b_dades = int(dades, 2).to_bytes((n_bits + 7) // 8, "big") if n_bits else b""


## Control d'errors
    try:                                                    ## intentem escriure
        with open(arxiu, "wb") as arxiu_MKI:                ## creem l'arxiu
            arxiu_MKI.write(b"MKI")                         ## marca del format
            arxiu_MKI.write(struct.pack("I", len(b_ruta)))  ## llargada del nom
            arxiu_MKI.write(b_ruta)                         ## nom original
            arxiu_MKI.write(struct.pack("I", len(b_taula))) ## llargada de la taula
            arxiu_MKI.write(b_taula)                        ## taula
            arxiu_MKI.write(struct.pack("Q", n_bits))       ## nombre de bits vàlids
            arxiu_MKI.write(b_dades)                        ## dades comprimides
    except OSError:                                         ## no es pot escriure
        raise ValueError('No se ha podido guardar el archivo')
    
    
    # with open(arxiu, "wb") as arxiu_MKI:
    #     arxiu_MKI.write(b"MKI")

    #     arxiu_MKI.write(struct.pack("I", len(b_ruta)))
    #     arxiu_MKI.write(b_ruta)

    #     arxiu_MKI.write(struct.pack("I", len(b_taula)))
    #     arxiu_MKI.write(b_taula)

    #     arxiu_MKI.write(struct.pack("Q", n_bits))   # nº de bits válidos (el último byte puede ir incompleto)
    #     arxiu_MKI.write(b_dades)
        
def llegir_MKI(arxiu: str):
    with open(arxiu, "rb") as arxiu_MKI:
        if arxiu_MKI.read(3) != b"MKI":
            raise ValueError("El fitxer no es un arxiu MKI vàlid")

        l_ruta = struct.unpack("I", arxiu_MKI.read(4))[0]
        ruta = arxiu_MKI.read(l_ruta).decode("utf-8")

        l_taula = struct.unpack("I", arxiu_MKI.read(4))[0]
        b_taula = ast.literal_eval(arxiu_MKI.read(l_taula).decode("utf-8"))

        n_bits = struct.unpack("Q", arxiu_MKI.read(8))[0]
        b_dades = arxiu_MKI.read()

        if len(b_dades) != (n_bits + 7) // 8:              ## falten o sobren bytes?
            raise ValueError("Arxiu MKI danyat")           ## arxiu incomplet o modificat

        bits = format(int.from_bytes(b_dades, "big"), "b").zfill(n_bits) if n_bits else ""

        nom = Path(ruta).name                      ## ens quedem el nom sense carpetes
        
        if not nom:                                ## el nom està buit?
            raise ValueError("Arxiu MKI danyat")   ## no sabríem com guardar-lo

    return nom, b_taula, bits

# def guardarArchivo(nom: str, ruta: str, datos: bin):
#     ruta += '/' + nom
#     with open(ruta, 'wb') as file:
#         file.write(datos)

## Control d'errors
def guardarArchivo(nom: str, ruta: str, datos: bin):
    ruta += '/' + nom                       # ruta completa
    try:                                    # intentem escriure
        with open(ruta, 'wb') as file:      # creem l'arxiu
            file.write(datos)               # hi guardem les dades
    except OSError:                         # no es pot escriure
        raise ValueError('No se ha podido guardar el archivo')
    
def crear_historial():
    conexion = sqlite3.connect("historial.db") ##Crea un funció que obrirà la base de dades si estava ja creada o es crearà si encara no exitia 

    instruciones = conexion.cursor() ##Permet exectuar instruccions SQL

    instruciones.execute("""CREATE TABLE IF NOT EXISTS operaciones(
            numero INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            operacion TEXT,
            lugar_origen TEXT,
            lugar_destino TEXT,
            fecha TEXT)""") ##Creem els components del historial

    conexion.commit() ##Confirma tots els canvis fets
    conexion.close() ##Tanquem la connexio


def guardar_operacion(nombre, operacion, origen, destino):
    conexion = sqlite3.connect("historial.db")

    instruciones = conexion.cursor()

    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    instruciones.execute("""INSERT INTO operaciones(
        nombre, operacion, lugar_origen, lugar_destino, fecha)
        VALUES(?, ?, ?, ?, ?)""", (nombre, operacion, origen, destino, fecha))

    conexion.commit()
    conexion.close()


def leer_historial():
    conexion = sqlite3.connect("historial.db")

    instruciones = conexion.cursor()

    instruciones.execute("SELECT * FROM operaciones") #Seleccionem totes les columnes de l'apartat operaciones

    historial = instruciones.fetchall() ##Recupera tots els valors dels resultats anteriors

    conexion.close()

    return historial

def mostrar_historial(master):
    crear_historial()
    ventana = tk.Toplevel(master)
    ventana.title("Historial")
    ventana.geometry("1100x400")

    columnas = ("Nom","Operació","Lloc Origen","Lloc Destinatari","Data")

    tabla = ttk.Treeview(ventana, columns=columnas, show="headings")

    for c in columnas:
        tabla.heading(c, text=c)

    tabla.column("Nom", width = 170)
    tabla.column("Operació", width = 120)
    tabla.column("Lloc Origen", width = 320)
    tabla.column("Lloc Destinatari", width = 300)
    tabla.column("Data", width = 120)

    tabla.pack(fill="both", expand=True)

    historial = leer_historial()

    for c in historial:
        tabla.insert("","end",values=c[1:])    