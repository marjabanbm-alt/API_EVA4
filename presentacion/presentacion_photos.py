from prettytable import PrettyTable

from negocio.negocio_photos import cargar_photos, buscar_photo, crear_photo, modificar_photo, eliminar_photo
from presentacion.entradas import solicitar_texto, solicitar_entero, solicitar_id


def mostrar_photos():
    tabla_photos = PrettyTable()
    tabla_photos = cargar_photos(tabla_photos)
    if tabla_photos.rows:
        print(tabla_photos)


def mostrar_photo_por_id():
    id_photo = solicitar_id('photos', 'photo')
    tabla_photo = PrettyTable()
    tabla_photo = buscar_photo(tabla_photo, id_photo)
    if tabla_photo.rows:
        print(tabla_photo)


def solicitar_datos_photo():
    return {
        'albumId': solicitar_entero('ID de Album: '),
        'title': solicitar_texto('Título: '),
        'url': solicitar_texto('URL de la Imagen: '),
        'thumbnailUrl': solicitar_texto('URL de la Miniatura: ')
    }


def datos_photo():
    print('\nIngrese Datos de Photo')
    datos = solicitar_datos_photo()
    crear_photo(datos)


def actualizar_datos_photo():
    id_photo = solicitar_id('photos', 'photo')
    print('\nIngrese Nuevos Datos de Photo')
    datos = solicitar_datos_photo()
    modificar_photo(id_photo, datos)


def eliminar_datos_photo():
    id_photo = solicitar_id('photos', 'photo')
    eliminar_photo(id_photo)
