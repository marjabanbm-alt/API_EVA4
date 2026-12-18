from prettytable import PrettyTable

from auxiliares.urls import url_albums
from auxiliares.auxiliar import formatear_valor, obtener_campo, mensaje_api_prueba
from negocio.solicitudes import enviar_solicitud

columnas_albums = [
    ('Id','id'),
    ('Usuario','userId'),
    ('Título','title')
]
campos_album = columnas_albums

def cargar_albums(tabla: PrettyTable):
    respuesta = enviar_solicitud('GET', url_albums)
    tabla.field_names = [titulo for titulo, campo in columnas_albums]
    tabla.align = 'l'

    if respuesta:
        registros = respuesta.json()
        for album in registros:
            tabla.add_row([formatear_valor(obtener_campo(album, campo)) for titulo, campo in columnas_albums])

    return tabla

def buscar_album(tabla: PrettyTable, id_album):
    respuesta = enviar_solicitud('GET', f'{url_albums}/{id_album}')
    tabla.field_names = ['Campo','Valor']
    tabla.align = 'l'
    tabla.max_width['Valor'] = 70

    if respuesta:
        album = respuesta.json()
        for titulo, campo in campos_album:
            tabla.add_row([titulo, formatear_valor(obtener_campo(album, campo), None)])

    return tabla

def crear_album(datos):
    respuesta = enviar_solicitud('POST', url_albums, datos)

    if respuesta:
        nuevo_album = respuesta.json()
        print(f'Se ha creado el registro de album con ID: {nuevo_album.get("id")} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)

def modificar_album(id_album, datos):
    respuesta = enviar_solicitud('PUT', f'{url_albums}/{id_album}', datos)

    if respuesta:
        print(f'Se ha actualizado el registro de album con ID: {id_album} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)

def eliminar_album(id_album):
    respuesta = enviar_solicitud('DELETE', f'{url_albums}/{id_album}')

    if respuesta:
        print(f'Se ha eliminado el registro de album con ID: {id_album} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)
