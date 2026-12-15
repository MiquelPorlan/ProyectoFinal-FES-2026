## insertar librerias necesarias ## 
import threading 
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from utils.lib3 import *

class App(tk.Tk):## creacion de la clase App con tk.Tk como clase padre, de la que hereda las funciones
    def __init__(self): ## Setup de la ventana de la App
        super().__init__() ## super. hace referencia a la clase padre, __init__ ejecuta el Setup de esa clase padre
        
        ## self. hace referncia a varibles del propio objeto, se mantienen una vez acabada la funcion como varibles del objeto
        
        self.title("Compresor de archivos") ## estas tres son varibles de la clase padre, creadas en super().__init__()
        self.geometry("500x170")
        self.resizable(True, False)
        
        self.ruta1  = tk.StringVar()## Estas tres variables las creamos nosotros par poder usarlas en las funciones que hara la app
        self.ruta2  = tk.StringVar()
        self.modo   = tk.StringVar(value="comprimir") ## Stringvar son variables de tkinter para usarlas en widgets esto les asigna un valor inicial y el tipo de la varible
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
        
        ttk.Button(marco, text="Ejecutar", command= self.ejecutarPrograma).grid(row=4, column=0, columnspan= 3, sticky="we")
    
    def encontrarArchivo(self, archivo):
        ruta = filedialog.askopenfilename(title="Selecciona un archivo")
        if ruta: ## verificar que no se guarde nada si se cierra la ventana emergente sin seleccionar opcion
            archivo.set(ruta)
            
    def encontrarCarpeta(self, carpeta):
        ruta = filedialog.askdirectory(title="Selecciona una carpeta")
        if ruta: ## verificar que no se guarde nada si se cierra la ventana emergente sin seleccionar opcion
            carpeta.set(ruta)
    
    def ejecutarPrograma(self): 
        archivo = self.ruta1.get()   # str con la ruta del archivo
        carpeta = self.ruta2.get()   # str con la ruta de salida
        modo = self.modo.get()       # str: "Comprimir" o "Descomprimir"

        if not archivo or not carpeta:
            messagebox.showwarning(title='Aviso', message='Selecciona un archivo y una carpeta.')
            return
        ## Comprimir Archivos ## 
        if modo == 'Comprimir':
            datos = leerArchivo(archivo)
            tabla = crearTabla(datos)
            datos = comprimirTexto(tabla,datos)
            escriu_MKI(carpeta+'/'+Path(archivo).stem+'.MKI', Path(archivo).name,tabla,datos)
        else :
        ##Descomprimir Archivo ##    
            if modo == 'Descomprimir':
                nombre, tabla, datos = llegir_MKI(archivo)
                datos = descomprimir(tabla,datos)
                guardarArchivo(nombre,carpeta,datos)
            else:    
        ## nada ##
                messagebox.showerror(title='Aviso',message='Elige una de las opciones')
                    
    
App().mainloop()        
