## insertar librerias necesarias ## 
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from utils.lib4 import *

class App(tk.Tk):## creacion de la clase App con tk.Tk como clase padre, de la que hereda las funciones
    def __init__(self): ## Setup de la ventana de la App
        super().__init__() ## super. hace referencia a la clase padre, __init__ ejecuta el Setup de esa clase padre
        
        ## self. hace referncia a varibles del propio objeto, se mantienen una vez acabada la funcion como varibles del objeto
        
        self.title("Compresor de archivos") ## estas tres son varibles de la clase padre, creadas en super().__init__()
        self.geometry("500x170")
        self.resizable(True, False)
        
        self.ruta1  = tk.StringVar()## Estas tres variables las creamos nosotros par poder usarlas en las funciones que hara la app
        self.ruta2  = tk.StringVar()
        self.modo   = tk.StringVar(value="Comprimir") ## Stringvar son variables de tkinter para usarlas en widgets esto les asigna un valor inicial y el tipo de la varible
        self.estado = tk.StringVar(value="Default") ## son el equivalente a (numero = int(12))
    
        self.columnconfigure(0, weight=1) # Permite a las columnas de la ventana a ocupar mas espacio, de normal tienen 0, es decir, no pueden hacerlo, con 1 si que pueden
        self.rowconfigure(0, weight=1) # li mismo pero para las filas
    
        marco = ttk.Frame(self, padding=15) ## crea un contenedor al que llama marco, padding es una especie de sangrado
        marco.grid(row=0, column=0, sticky="nsew")  # Cambiado de .pack() a .grid()
        marco.columnconfigure(1, weight=1)          # Dar peso 1 solo a la columna del Entry para que absorba el espacio extra
        
        ttk.Label(marco, text="Archivo entrada:").grid(row=0, column=0, sticky="w") ## marco es el padre que acabamos de crear
        ttk.Entry(marco, textvariable=self.ruta1, width=45,state="readonly").grid(row=0, column=1, sticky="we", pady=4)
        ## grid divide la ventana en cachos y ordena los diferentes frames en funcion de la posicion, pady deja un espacio arriba, viene de "pad" y el eje "y"
        ## el argumento sticky indica a que borde se debe de pegar, w=izquierda | we=rellenar de izierda a derecha
        
        ttk.Button(marco, text="Examinar…", command=lambda: self.encontrarArchivo(self.ruta1)).grid(row=0, column=2, padx=(8, 0))
        
        
        opciones = ttk.Frame(marco)
        opciones.grid(row=2, column=0, columnspan=2, sticky="w", pady=8) ## crea una malla para el marco de opciones, le da hasta el espaci de dos columnas
        ttk.Radiobutton(opciones, text="Comprimir", variable=self.modo, value="Comprimir").pack(side="left", padx=(0,20))
        ttk.Radiobutton(opciones, text="Descomprimir", variable=self.modo, value="Descomprimir").pack(side="left")
        ## crea dos botones circulares, con el nombre de la funcion que toma y le asigna un valor, al usar ambos el mismo valor, al pulsar uno el otro se desactiva.
        ## pack coloca uno al lado del otro en vez de apilados, al no poder mezclar, grid y pack se crea un frame con grid sobre el que se usara pack  
        
        ttk.Label(marco, text="Archivo salida:").grid(row=3, column=0, sticky="w") 
        ttk.Entry(marco, textvariable=self.ruta2, width=45).grid(row=3, column=1, sticky="we", pady=4)
        ttk.Button(marco, text="Examinar…", command=lambda: self.encontrarCarpeta(self.ruta2)).grid(row=3, column=2, padx=(8, 0))
        
        ttk.Button(marco, text="Ejecutar", command= self.ejecutarPrograma).grid(row=4, column=0, columnspan= 2, sticky="we")
        ttk.Button(marco, text="Historial", command=lambda: mostrar_historial(self)).grid(row=4, column=2, sticky="we", pady=4)
   
    def encontrarArchivo(self, archivo):
        ruta = filedialog.askopenfilename(title="Selecciona un archivo")
        if ruta: ## verificar que no se guarde nada si se cierra la ventana emergente sin seleccionar opcion
            archivo.set(ruta)
            
    def encontrarCarpeta(self, carpeta):
        ruta = filedialog.askdirectory(title="Selecciona una carpeta")
        if ruta: ## verificar que no se guarde nada si se cierra la ventana emergente sin seleccionar opcion
            carpeta.set(ruta)

# Control d'errors
    def comprobarDestino(self, destino):    ## rep la ruta on volem guardar l'arxiu
        if not destino.exists():            ## si no hi ha cap arxiu amb aquest nom
            return destino                  ## es fa servir la ruta tal com està i s'acaba la funció

        respuesta = messagebox.askyesnocancel(                          ## finestra amb els botons Sí, No i Cancel·lar
                title='Aviso',                                          ## títol de la finestra
                message='Ya existe un archivo con el mismo nombre.' \
                '\n\nSí: conservar el nombre añadiendo (1)' \
                '\nNo: cambiar el nombre')

        if respuesta is None:   ## None vol dir que ha clicat Cancel·lar
            return None         ## indica que no s'ha de guardar res    

        if respuesta:   ## True vol dir que ha clicat Sí
            n = 1       ## primer número que provem
            while True: ## es repeteix fins a trobar un nom lliure
                nuevo = destino.with_name(f"{destino.stem} ({n}){destino.suffix}")
                if not nuevo.exists():  ## si aquest nom està lliure
                    return nuevo        ## es retorna i se surt del bucle
                n += 1                  ## si està ocupat, provem el número següent

        ## Si arriba aquí, ha clicat No
        ruta = filedialog.asksaveasfilename(    ## finestra per escriure un altre nom
            initialdir=destino.parent,          ## s'obre a la carpeta triada
            initialfile=destino.name,           ## proposa el nom original
            defaultextension=destino.suffix)    ## afegeix l'extensió si no s'escriu
        return Path(ruta) if ruta else None     ## retorna la ruta nova, o None si es tanca la finestra


    def ejecutarPrograma(self):     ## s'executa quan es clica el botó Ejecutar
        archivo = self.ruta1.get()  ## llegeix la ruta de l'arxiu d'entrada
        carpeta = self.ruta2.get()  ## llegeix la ruta de la carpeta de sortida
        modo = self.modo.get()      ## llegeix l'opció: "Comprimir" o "Descomprimir"

        if not archivo or not carpeta:  ## si algun dels dos camps és buit
            messagebox.showwarning(     ## mostra un avís
                title='Aviso', 
                message='Selecciona un archivo y una carpeta.')
            return                      ## surt de la funció sense fer res més

        try:                                                                ## intenta executar el codi; si hi ha un error, salta als except
            if not Path(archivo).is_file():                                 ## si l'arxiu d'entrada no existeix
                raise ValueError('No se encuentra el archivo')              ## provoquem l'error amb aquest missatge
            if not Path(carpeta).is_dir():                                  ## si la carpeta de sortida no existeix
                raise ValueError('Selecciona una ruta de salida valida')    ## provoquem l'error

        ## Comprimir Archivos ## 
            if modo == 'Comprimir':                                                             ## si s'ha triat comprimir
                if Path(archivo).suffix.lower() == '.mki':                                      ## si l'extensió ja és .mki
                        raise ValueError('Archivo ya comprimido')                               ## provoquem l'error 
                datos = leerArchivo(archivo)                                                    ## llegeix el contingut de l'arxiu
                tabla = crearTabla(datos)                                                       ## crea la taula de compressió
                datos = comprimirTexto(tabla,datos)                                             ## comprimeix les dades amb la taula
                destino = self.comprobarDestino(Path(carpeta) / (Path(archivo).stem + '.MKI'))  ## ruta de sortida, mirant si ja existeix
                if destino is None:                                                             ## si l'usuari ha cancel·lat
                    return                                                                      ## surt sense guardar res
                escriu_MKI(str(destino), Path(archivo).name, tabla, datos)                      ## escriu l'arxiu comprimit
            
            ##Descomprimir Archivo ##    
            elif modo == 'Descomprimir':                                                            ## si s'ha triat descomprimir
                error_mki = 'No se ha podido descomprimir, selecciona un archivo en formato MKI'    ## missatge que farem servir dos cops
                if Path(archivo).suffix.lower() != '.mki':      ## si l'extensió no és .mki
                    raise ValueError(error_mki)                 ## provoquem l'error  
                try:                                            ## l'extensió pot ser correcta però el contingut no
                    nombre, tabla, datos = llegir_MKI(archivo)  ## llegeix el nom original, la taula i les dades
                    datos = descomprimir(tabla,datos)           ## recupera les dades originals
                    
                except Exception:                                       ## si falla qualsevol cosa en llegir o descomprimir
                        raise ValueError(error_mki)                     ## ho convertim en el nostre error
                destino = self.comprobarDestino(Path(carpeta) / nombre) ## ruta de sortida, mirant si ja existeix
                    
                if destino is None:                                        ## si l'usuari ha cancel·lat
                    return                                                 ## surt sense guardar res
                guardarArchivo(destino.name, str(destino.parent), datos)   ## guarda l'arxiu descomprimit

        except ValueError as e:                                 ## recull els errors que hem provocat amb raise
            messagebox.showerror(title='Error', message=str(e)) ## mostra el missatge de l'error
        
        else:  ## només s'executa si no hi ha hagut cap error

            guardar_operacion(                      ## apunta l'operació a l'historial
                    nombre = Path(archivo).name,    ## nom de l'arxiu d'entrada
                    operacion = modo,               ## comprimir o descomprimir
                    origen = archivo,               ## ruta d'on venia
                    destino = carpeta               ## carpeta on s'ha guardat   
                )
            return 
App().mainloop()        
