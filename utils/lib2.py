from collections import Counter
import struct
import ast

def leerArchivo(ruta):
    with open(ruta, 'r') as file:
        texto = file.read()
        return texto
    
def crearTabla(texto):
    frecuencias = Counter(texto).most_common()
    return [(caracter, "1" * i + "0") for i, (caracter, _) in enumerate(frecuencias)]

def comprimirTexto(texto, tabla):
    codigos = dict(tabla)
    return "".join([codigos[c] for c in texto])

def descomprimirTexto(bits, tabla):
    simbolos = [caracter for caracter, _ in tabla]
    trozos = bits.split("0")[:-1]
    return "".join([simbolos[len(t)] for t in trozos])

def escriu_MKI(arxiu: str, nom: str, taula: list, dades: str):
    b_ruta = nom.encode("utf-8")
    b_taula = str(taula).encode("utf-8")

    # Empaquetamos los bits en bytes reales (antes se guardaba un byte por cada '0'/'1')
    n_bits = len(dades)
    b_dades = int(dades, 2).to_bytes((n_bits + 7) // 8, "big") if n_bits else b""

    with open(arxiu, "wb") as arxiu_MKI:
        arxiu_MKI.write(b"MKI")

        arxiu_MKI.write(struct.pack("I", len(b_ruta)))
        arxiu_MKI.write(b_ruta)

        arxiu_MKI.write(struct.pack("I", len(b_taula)))   # 'H' limitaba a 65535 bytes
        arxiu_MKI.write(b_taula)

        arxiu_MKI.write(struct.pack("Q", n_bits))         # nº de bits válidos (el último byte puede ir incompleto)
        arxiu_MKI.write(b_dades)
        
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
        if n_bits:
            bits = format(int.from_bytes(b_dades, "big"), "b").zfill(n_bits)
        else:
            bits = ""

    return ruta, b_taula, bits

def guardarArchivoDescomprimido(texto, nombreArchivo):
    with open(nombreArchivo, 'w', encoding='utf-8', newline='') as file:
        file.write(texto)
        
