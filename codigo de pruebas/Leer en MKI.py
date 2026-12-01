import struct
import ast

def llegir_MKI (arxiu):
    with open(arxiu, "rb") as arxiu_MKI:
        if arxiu_MKI.read(3) != b"MKI":
            raise ValueError("El fitxer no ñes un arxiu MKI vàlid") ## Si els 3 bytes no son MKI s'atura el programa en forma d'error

        l_ruta = struct.unpack("I", arxiu_MKI.read(4))[0] ## Llegim la longitud de la cadena i ho guardem a una variable
        ruta = arxiu_MKI.read(l_ruta).decode("utf-8") ## Després es llegeix tants bytes com indiqui la llargaria i es pasa a text

        l_taula = struct.unpack("H", arxiu_MKI.read(2))[0]
        t_taula = arxiu_MKI.read(l_taula).decode("utf-8") ## Es pasa a text
        b_taula = ast.literal_eval(t_taula) ## Després es pasa a una llista

        l_dades = struct.unpack("H", arxiu_MKI.read(2))[0]
        b_dades = arxiu_MKI.read(l_dades).decode("utf-8")

    return ruta, b_taula, b_dades