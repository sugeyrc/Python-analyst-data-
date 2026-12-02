import json 
from pathlib import Path

ARCHIVO = Path(__file__).parent / 'agenda.json'

def cargar_agenda():
    try:
        with open(ARCHIVO, 'r', encoding='utf-8') as archivo:
            return json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def guardar_agenda(agenda):
    with open(ARCHIVO, 'w', encoding='utf-8') as archivo:
        json.dump(agenda, archivo, ensure_ascii=False, indent=2)

def pedir_numero(mensaje):
    while True:
        try:
            return int(input(mensaje))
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
        
    


def agregar_contacto(agenda):
    print('Preciona "c" para cancelar')
    
    nombre = pedir_texto('Nombre: ')
    if nombre is None:
        print('Cancelado')
        return
    
    telefono = pedir_texto('Telefono: ')
    if telefono is None:
            print('Cancelado')
            return
    
    correo = pedir_texto('Correo: ')
    if correo is None:
            print('Cancelado')
            return

    contacto = {'nombre':nombre, 'telefono':telefono, 'correo':correo}
    agenda.append(contacto)
    

def mostrar_contactos(agenda):
    if not agenda:
        print('Aun no hay nada escrito')
        return
    agenda.sort(key=lambda c: c['nombre'].lower())
    for i, c in enumerate(agenda, start = 1):
        print(f"{i}. {c['nombre']} | {c['telefono']} | {c['correo']}")


def buscar_contacto(agenda):
    texto = input('¿Que contacto buscas?').strip().lower()
    encontrados = 0
    for c in agenda:
        if texto in c['nombre'].lower():
            print(f"{c['nombre']} | {c['telefono']} | {c['correo']}")
            encontrados += 1
    if encontrados == 0:
        print('No se encontro ningun contacto')
        

def editar_contacto(agenda):
    if not agenda:
        print('Aun no hay nada escrito')
        return
    mostrar_contactos(agenda)
    numero = int(pedir_numero('¿Que contacto quieres cambiar?'))
    if 1 <= numero <= len(agenda):
        contacto = agenda[numero -1]
        nombre = input(f"Nombre ({contacto['nombre']}): ").strip()
        telefono = input(f"Telefono ({contacto['telefono']}) :").strip()
        correo = input(f"Correo ({contacto['correo']}): ").strip()
        if nombre:
            contacto['nombre'] = nombre
        if telefono:
            contacto['telefono'] = telefono
        if correo:
            contacto['correo'] = correo
    else:
        print('Ese numero no existe')

    


def eliminar_contacto(agenda):
    if not agenda:
        print('Aun no hay nada escrito')
        return
    mostrar_contactos(agenda)
    numero = int(pedir_numero('¿Que contacto quieres eliminar?'))
    if 1 <= numero <= len(agenda):
        eliminado = agenda.pop(numero - 1)
        print(f"Eliminaste a {eliminado['nombre']}")
    else:
        print('Ese numero no existe')

if __name__ == '__main__':
    agenda = cargar_agenda()

    while True:
        print('\n1. Agregar contacto')
        print('2. Ver contacto')
        print('3. Buscar contacto')
        print('4. Editar contacto')
        print('5. Eliminar contacto')
        print('6. Salir')

        opcion = input('Que quieres hacer?')

        match opcion:
            case '1':
                agregar_contacto(agenda)
                guardar_agenda(agenda) 

            case '2':
                mostrar_contactos(agenda)

            case '3':
                buscar_contacto(agenda)

            case '4':
                editar_contacto(agenda)
                guardar_agenda(agenda)

            case '5':
                eliminar_contacto(agenda)
                guardar_agenda(agenda)

            case '6':
                guardar_agenda(agenda)
                break
            case _:
                print('Opcion no valida')









