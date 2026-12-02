import string 
import random
import secrets 
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk


def generar_contraseña(longitud, mayusculas, numeros, simbolos):
    grupos = [string.ascii_lowercase]  
    if mayusculas:
        grupos.append(string.ascii_uppercase)
    if numeros:
        grupos.append(string.digits)
    if simbolos:
        grupos.append(string.punctuation)
    
    caracteres = ''.join(grupos)
    contraseña = [secrets.choice(grupo) for grupo in grupos]
    while len(contraseña) < longitud: 
        contraseña.append(secrets.choice(caracteres))

    random.shuffle(contraseña)
    return ''.join(contraseña)
#colores para etiqueta
porcentajes = {'Débil': 33, 'Media': 66, 'Fuerte': 100}
colores = {'Débil': 'red', 'Media': 'orange', 'Fuerte': 'green'}
estilo = None

def fortaleza_contraseña(longitud, mayusculas, numeros, simbolos):
    puntos = 0
    if longitud >= 12:
        puntos += 2
    elif longitud >= 8:
        puntos += 1
    if mayusculas:
        puntos += 1
    if numeros:
        puntos += 1
    if simbolos:
        puntos += 1

    if puntos <= 2:
        return 'Débil'
    if puntos <= 4:
        return 'Media'
    else:
        return 'Fuerte'

def al_presionar():
    try:
        longitud = int(spin_longitud.get()) 
    except ValueError:
        messagebox.showerror('Error', 'Escribe un número válido')
        return
    if not 8 <= longitud <= 64:
        messagebox.showerror('Error', 'La longitud debe estar entre 8 y 64 caracteres')
        return
    resultado = generar_contraseña(
        longitud,
        var_mayusculas.get(),
        var_numeros.get(),
        var_simbolos.get()

    )
    var_resultado.set(resultado)

    nivel = fortaleza_contraseña(                           #
        longitud,                                          #
        var_mayusculas.get(),                              # configuraciones para label fortaleza
        var_numeros.get(),                                 #
        var_simbolos.get(),                                #    
    )
    etiqueta_fortaleza.config(text=f'Fortaleza: {nivel}')
    barra_fortaleza['value']=porcentajes[nivel]
    estilo.configure('Fortaleza.Horizontal.TProgressbar', background=colores[nivel])

ventana = tk.Tk()    
ventana.title('Generador de contraseñas')  #Titulo

estilo = ttk.Style()
estilo.theme_use('clam')
estilo.configure('Fortaleza.Horizontal.TProgressbar', background='red')

etiqueta_fortaleza = tk.Label(ventana, text='Fortaleza: -')
etiqueta_fortaleza.pack(pady=(10, 0))

barra_fortaleza = ttk.Progressbar(
    ventana, length=200, maximum=100,
    style='Fortaleza.Horizontal.TProgressbar'
)
barra_fortaleza.pack(pady=(0, 5))


var_mayusculas = tk.BooleanVar(value=True)           #s/n mayusculas
var_numeros = tk.BooleanVar(value=True)              #s/n numeros
var_simbolos = tk.BooleanVar(value=False)            #s/n simbolos
var_resultado = tk.StringVar()                       

tk.Label(ventana, text='Longitud (8 - 64):').pack(pady=(10,0))
spin_longitud = tk.Spinbox(ventana, from_=8, to=64, width=5)
spin_longitud.pack()



tk.Checkbutton(ventana, text='Mayúsculas', variable=var_mayusculas).pack(anchor='w', padx=20)
tk.Checkbutton(ventana, text='Números', variable=var_numeros).pack(anchor='w', padx=20)
tk.Checkbutton(ventana, text='Símbolos', variable=var_simbolos).pack(anchor='w', padx=20)

tk.Button(ventana, text='Generar', command=al_presionar).pack(padx=20) #boton generar contraseña

entrada_resultado = tk.Entry(ventana, textvariable=var_resultado, width=40, justify='center', show='*')
entrada_resultado.pack(padx=10, pady=(0, 10))
var_mostrar = tk.BooleanVar(value=False)


def alternar_visibilidad():
    if var_mostrar.get():
        entrada_resultado.config(show='')
    else:
        entrada_resultado.config(show='*')



def copiar():
    contraseña = var_resultado.get()
    if not contraseña:
        messagebox.showwarning('Atención', 'Primero genera una contraseña')
        return
    ventana.clipboard_clear()
    ventana.clipboard_append(contraseña)
    messagebox.showinfo('Listo', 'Contraseña copiada')


tk.Button(ventana, text='Copiar', command=copiar).pack() 
tk.Checkbutton(ventana, text='Mostrar contraseña', variable=var_mostrar,
               command=alternar_visibilidad).pack()

if __name__ == '__main__':
    ventana.mainloop()
