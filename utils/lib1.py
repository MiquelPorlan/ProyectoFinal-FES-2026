import struct
import ast

def leerArchivo(ruta):
    with open(ruta, 'r') as file:
        texto = file.read()
        return texto

def crearTabla(texto):
    lista = list(texto)
    tabla = []
    for c in set(lista):
        tabla.append((c,lista.count(c)))
    tabla.sort(key=lambda x: x[1],reverse=True)

    for i in range(len(tabla)):
        indice = ""
        for j in range(0, i):
            indice += "1"
        indice += "0"
        tabla[i]=(tabla[i][0],indice)
    return tabla

def escriu_MKI (arxiu: str, nom: str, taula: list, dades: bytearray):
   ## Convertim en bytes lo que se va a guardar
   b_ruta = nom.encode("utf-8") 
   b_taula = str(taula).encode("utf-8")
   b_dades = dades.encode("utf-8")

   with open(arxiu, "wb") as arxiu_MKI:
        arxiu_MKI.write(b"MKI") ## Determinem que es un arxiu .MKI
        
        arxiu_MKI.write(struct.pack("I", len(b_ruta))) ## Primer escribim la llongitud de la cadena
        arxiu_MKI.write(b_ruta) ## Després la informació, aixi sabra fins on llegir
        
        arxiu_MKI.write(struct.pack("H", len(b_taula)))
        arxiu_MKI.write(b_taula)
        
        arxiu_MKI.write(struct.pack("H", len(b_dades)))
        arxiu_MKI.write(b_dades)
        
def llegir_MKI (arxiu: str):
    with open(arxiu, "rb") as arxiu_MKI:
        if arxiu_MKI.read(3) != b"MKI":
            raise ValueError("El fitxer no es un arxiu MKI vàlid") ## Si els 3 bytes no son MKI s'atura el programa en forma d'error

        l_ruta = struct.unpack("I", arxiu_MKI.read(4))[0] ## Llegim la longitud de la cadena i ho guardem a una variable
        ruta = arxiu_MKI.read(l_ruta).decode("utf-8") ## Després es llegeix tants bytes com indiqui la llargaria i es pasa a text

        l_taula = struct.unpack("H", arxiu_MKI.read(2))[0]
        t_taula = arxiu_MKI.read(l_taula).decode("utf-8") ## Es pasa a text
        b_taula = ast.literal_eval(t_taula) ## Després es pasa a una llista

        l_dades = struct.unpack("H", arxiu_MKI.read(2))[0]
        b_dades = arxiu_MKI.read(l_dades).decode("utf-8")

    return ruta, b_taula, b_dades

def guardarArchivoDescomprimido(texto,nombreArchivo):
    with open(nombreArchivo, 'w') as file:
        file.write(texto)
        