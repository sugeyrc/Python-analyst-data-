import json
from datetime import date

import pandas as pd
import matplotlib.pyplot as plt
#Leera mi archivo de gastos json
from  pathlib import Path 
ARCHIVO = Path(__file__).parent / 'gastos.json'

def mostrar_grafica():
    #Manejo de errores
    if not ARCHIVO.exists():
        print('Aun no hay datos')
        return 
    try:
        df = pd.read_json(ARCHIVO)
    except ValueError:
        print('El archivo de gastos esta vacio o tiene un formato invalido')
        return
    if df.empty:
        print('Aun no hay gastos')
        return
    #generar y mostrar grafico de barras
    por_categoria = df.groupby('categoria')['monto'].sum().sort_values(ascending=False)
    por_categoria.plot(kind='bar',color='skyblue', title='Mis Gastos por Categoria')
    plt.ylabel('Pesos ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def cargar_gastos():
    try:
        with open(ARCHIVO, 'r', encoding='utf-8') as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []

def guardar_gastos(gastos):
    with open(ARCHIVO, 'w', encoding='utf-8') as archivo:
        json.dump(gastos, archivo, ensure_ascii=False, indent=2)    

def pedir_numero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print('Esa no es una opcion valida')

def pedir_texto(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor.lower() == 'c':
            return None
        if valor:
            return valor
        print('Este campo no puede quedar vacio')


def agregar_gastos(gastos):
    
    print('Presiona "c" para cancelar')


    descripcion = pedir_texto('Descripcion: ')
    if descripcion is None:
        print('Cancelado')
        return

    monto = pedir_numero('Monto: ')
    if monto <= 0:
        print('El monto debe ser mayor a cero')
        return

    categoria = pedir_texto('Categoria: ')
    if categoria is None:
        print('Cancelado')
        return
    
    hoy = date.today().isoformat()
    gasto = {'fecha': hoy, 'descripcion':descripcion,  'monto':monto, 'categoria':categoria.lower()}
    gastos.append(gasto)


def mostrar_gastos(gastos):
    if lista_vacia(gastos):
        print('Aun no hay gastos')
        return
    
    gastos.sort(key = lambda g: g['descripcion'].lower())
    for i, g in enumerate(gastos, start = 1):
        print(f"{i}. {g.get('fecha', 'sin fecha')} | {g['descripcion']} | ${g['monto']:.2f} | {g['categoria']}")


def total_general(gastos):
    if lista_vacia(gastos):
        print('Aun no hay gastos')
        return
    total = 0
    for g in gastos:
        total += g['monto']
    print(f'Total: ${total:.2f}')


def total_por_categoria(gastos):
    if lista_vacia(gastos):
        return
    totales = {}
    for g in gastos:
        categoria = g['categoria']
        totales[categoria] = totales.get(categoria, 0) + g['monto']
    return totales


def total_mes(gastos): 
    if lista_vacia(gastos):
        return 
    mes_actual = date.today().isoformat()[:7]
    total = 0
    for g in gastos:
        if g.get('fecha', '')[:7] == mes_actual:
            total += g['monto']
    return total


def eliminar_gasto(gastos):
    if lista_vacia(gastos):
        print('Aun no hay gastos')
        return
    mostrar_gastos(gastos)
    numero = int(pedir_numero('¿Que gasto quieres eliminar?'))
    if 1 <= numero <= len(gastos):
        eliminado = gastos.pop(numero -1)
        print(f"Eliminaste: {eliminado['descripcion']}")
    else:
        print('Ese numero no existe')

def categoria_conmas_gastos(gastos):
    if not gastos:
        return None
    totales = total_por_categoria(gastos)
    return max(totales, key=totales.get)

def lista_vacia(gastos):
    if not gastos:
        return True
    
if __name__ == '__main__':
    gastos = cargar_gastos()

    while True:
        print('\n1. Agregar gasto')
        print('2. Ver gastos')
        print('3. Total por categoria')
        print('4. Total general')
        print('5. Total del mes')
        print('6. Eliminar gasto')
        print('7. Categoria con mas gastos')
        print('8. Generar grafica de gastos')
        print('9. Salir')

        opcion = input('¿Que quieres hacer? ')

        match opcion:

            case '1':
                agregar_gastos(gastos)
                guardar_gastos(gastos)

            case '2':
                mostrar_gastos(gastos)

            case '3':
                totales = total_por_categoria(gastos)
                if totales is None:
                    print('No hay nada ingresado aun')
                else:    
                    for categoria, total in totales.items():
                        print(f'{categoria}:  ${total:.2f}')

            case '4':
                total_general(gastos)

            case '5':
                if lista_vacia(gastos):
                    print('Aun no hay gastos este mes')
                else:    
                    print(f'Total del mes: ${total_mes(gastos):.2f}')

            case '6':
                eliminar_gasto(gastos)
                guardar_gastos(gastos)

            case '7':
                categoria = categoria_conmas_gastos(gastos)
                if categoria is None:
                    print('Aun no hay gastos')
                else:
                    totales = total_por_categoria(gastos)
                    monto = totales[categoria]
                    print(f'Categoria con mas gastos: {categoria} monto: ${monto:.2f}')
            case '8':
                mostrar_grafica()        

            case '9':
                break
            case _:
                print('Opcion no valida')