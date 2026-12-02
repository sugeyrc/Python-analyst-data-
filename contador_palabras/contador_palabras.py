from pathlib import Path

CARPETA_BASE = Path(__file__).parent


def leer_archivo(nombre_archivo):
    ruta = Path(nombre_archivo)
    if not ruta.is_absolute():
        ruta = CARPETA_BASE / ruta

    try:
        with open(ruta, 'r', encoding='utf-8') as archivo:
            return archivo.read()
    except (FileNotFoundError, IsADirectoryError, UnicodeDecodeError):
        return None


def limpiar_palabras(texto):
    signos = '.,;:¿?¡!()"\'-_[]{}'
    palabras_limpias = []
    for palabra in texto.lower().split():
        limpia = palabra.strip(signos)
        if limpia:
            palabras_limpias.append(limpia)
    return palabras_limpias


def contar_frecuencia(palabras):
    stopwords = {
        'la', 'de', 'los', 'las', 'que', 'a', 'en', 'y',
        'se', 'del', 'no', 'por', 'una', 'un', 'el', 'sus', 'con', 'para'
    }
    frecuencias = {}
    for palabra in palabras:
        if palabra not in stopwords:
            frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
    return frecuencias


def mostrar_top(frecuencias, n=5):
    ordenadas = sorted(frecuencias.items(), key=lambda par: par[1], reverse=True)
    for i, (palabra, cantidad) in enumerate(ordenadas[:n], start=1):
        print(f'{i}. {palabra}: {cantidad} veces')


def contar_letras(texto):
    vocales = 'aeiouáéíóúü'
    consonantes = 'bcdfghjklmnñpqrstvwxyz'
    total_vocales = 0
    total_consonantes = 0
    for letra in texto.lower():
        if letra in vocales:
            total_vocales += 1
        elif letra in consonantes:
            total_consonantes += 1
    return total_vocales, total_consonantes


if __name__ == '__main__':
    nombre = input('¿Qué archivo quieres analizar? (ej. muestra.txt): ').strip()
    texto = leer_archivo(nombre)

    if texto is None:
        print('No se encontró el archivo o no se pudo leer.')
    else:
        palabras = limpiar_palabras(texto)

        if not palabras:
            print('El archivo está vacío o no contiene palabras válidas.')
        else:
            print(f'\nTotal de palabras: {len(palabras)}')

            frecuencias = contar_frecuencia(palabras)
            print(f'Palabras distintas (sin artículos/conectores): {len(frecuencias)}')

            print('\nLas 5 palabras más frecuentes:')
            mostrar_top(frecuencias, 5)

            palabra_larga = max(palabras, key=len)
            print(f'\nLa palabra más larga es "{palabra_larga}" ({len(palabra_larga)} letras)')

            cantidad_vocales, cantidad_consonantes = contar_letras(texto)
            print(f'Vocales: {cantidad_vocales}')
            print(f'Consonantes: {cantidad_consonantes}')
            print(f'Total de letras: {cantidad_vocales + cantidad_consonantes}')

