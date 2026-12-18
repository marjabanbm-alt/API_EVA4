from prettytable import PrettyTable

from negocio.negocio_posts import cargar_posts, buscar_post, crear_post, modificar_post, eliminar_post
from presentacion.entradas import solicitar_texto, solicitar_entero, solicitar_id


def mostrar_posts():
    tabla_posts = PrettyTable()
    tabla_posts = cargar_posts(tabla_posts)
    if tabla_posts.rows:
        print(tabla_posts)


def mostrar_post_por_id():
    id_post = solicitar_id('posts', 'post')
    tabla_post = PrettyTable()
    tabla_post = buscar_post(tabla_post, id_post)
    if tabla_post.rows:
        print(tabla_post)


def solicitar_datos_post():
    return {
        'userId': solicitar_entero('ID de Usuario: '),
        'title': solicitar_texto('Título: '),
        'body': solicitar_texto('Contenido: ')
    }


def datos_post():
    print('\nIngrese Datos de Post')
    datos = solicitar_datos_post()
    crear_post(datos)


def actualizar_datos_post():
    id_post = solicitar_id('posts', 'post')
    print('\nIngrese Nuevos Datos de Post')
    datos = solicitar_datos_post()
    modificar_post(id_post, datos)


def eliminar_datos_post():
    id_post = solicitar_id('posts', 'post')
    eliminar_post(id_post)
