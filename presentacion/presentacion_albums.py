from prettytable import PrettyTable

from negocio.negocio_albums import cargar_albums, buscar_album, crear_album, modificar_album, eliminar_album
from presentacion.entradas import solicitar_texto, solicitar_entero, solicitar_id


def mostrar_albums():
    tabla_albums = PrettyTable()
    tabla_albums = cargar_albums(tabla_albums)
    if tabla_albums.rows:
        print(tabla_albums)


def mostrar_album_por_id():
    id_album = solicitar_id('albums', 'album')
    tabla_album = PrettyTable()
    tabla_album = buscar_album(tabla_album, id_album)
    if tabla_album.rows:
        print(tabla_album)


def solicitar_datos_album():
    return {
        'userId': solicitar_entero('ID de Usuario: '),
        'title': solicitar_texto('Título: ')
    }


def datos_album():
    print('\nIngrese Datos de Album')
    datos = solicitar_datos_album()
    crear_album(datos)


def actualizar_datos_album():
    id_album = solicitar_id('albums', 'album')
    print('\nIngrese Nuevos Datos de Album')
    datos = solicitar_datos_album()
    modificar_album(id_album, datos)


def eliminar_datos_album():
    id_album = solicitar_id('albums', 'album')
    eliminar_album(id_album)
