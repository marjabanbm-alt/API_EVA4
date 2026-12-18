from prettytable import PrettyTable

from auxiliares.urls import url_photos
from auxiliares.auxiliar import formatear_valor, obtener_campo, mensaje_api_prueba
from negocio.solicitudes import enviar_solicitud

columnas_photos = [
    ('Id','id'),
    ('Album','albumId'),
    ('Título','title'),
    ('URL','url'),
    ('Miniatura','thumbnailUrl')
]
campos_photo = columnas_photos
limite_filas = 100

def cargar_photos(tabla: PrettyTable):
    respuesta = enviar_solicitud('GET', url_photos)
    tabla.field_names = [titulo for titulo, campo in columnas_photos]
    tabla.align = 'l'

    if respuesta:
        registros = respuesta.json()
        for photo in registros[:limite_filas]:
            tabla.add_row([formatear_valor(obtener_campo(photo, campo)) for titulo, campo in columnas_photos])

        if len(registros) > limite_filas:
            print(f'Se muestran {limite_filas} de {len(registros)} registros.')

    return tabla

def buscar_photo(tabla: PrettyTable, id_photo):
    respuesta = enviar_solicitud('GET', f'{url_photos}/{id_photo}')
    tabla.field_names = ['Campo','Valor']
    tabla.align = 'l'
    tabla.max_width['Valor'] = 70

    if respuesta:
        photo = respuesta.json()
        for titulo, campo in campos_photo:
            tabla.add_row([titulo, formatear_valor(obtener_campo(photo, campo), None)])

    return tabla

def crear_photo(datos):
    respuesta = enviar_solicitud('POST', url_photos, datos)

    if respuesta:
        nuevo_photo = respuesta.json()
        print(f'Se ha creado el registro de photo con ID: {nuevo_photo.get("id")} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)

def modificar_photo(id_photo, datos):
    respuesta = enviar_solicitud('PUT', f'{url_photos}/{id_photo}', datos)

    if respuesta:
        print(f'Se ha actualizado el registro de photo con ID: {id_photo} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)

def eliminar_photo(id_photo):
    respuesta = enviar_solicitud('DELETE', f'{url_photos}/{id_photo}')

    if respuesta:
        print(f'Se ha eliminado el registro de photo con ID: {id_photo} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)
