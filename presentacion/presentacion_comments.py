from prettytable import PrettyTable

from negocio.negocio_comments import cargar_comments, buscar_comment, crear_comment, modificar_comment, eliminar_comment
from presentacion.entradas import solicitar_texto, solicitar_entero, solicitar_correo, solicitar_id


def mostrar_comments():
    tabla_comments = PrettyTable()
    tabla_comments = cargar_comments(tabla_comments)
    if tabla_comments.rows:
        print(tabla_comments)


def mostrar_comment_por_id():
    id_comment = solicitar_id('comments', 'comment')
    tabla_comment = PrettyTable()
    tabla_comment = buscar_comment(tabla_comment, id_comment)
    if tabla_comment.rows:
        print(tabla_comment)


def solicitar_datos_comment():
    return {
        'postId': solicitar_entero('ID de Post: '),
        'name': solicitar_texto('Nombre: '),
        'email': solicitar_correo('Correo: '),
        'body': solicitar_texto('Contenido: ')
    }


def datos_comment():
    print('\nIngrese Datos de Comment')
    datos = solicitar_datos_comment()
    crear_comment(datos)


def actualizar_datos_comment():
    id_comment = solicitar_id('comments', 'comment')
    print('\nIngrese Nuevos Datos de Comment')
    datos = solicitar_datos_comment()
    modificar_comment(id_comment, datos)


def eliminar_datos_comment():
    id_comment = solicitar_id('comments', 'comment')
    eliminar_comment(id_comment)
