from prettytable import PrettyTable

from auxiliares.urls import url_posts
from auxiliares.auxiliar import formatear_valor, obtener_campo, mensaje_api_prueba
from negocio.solicitudes import enviar_solicitud

columnas_posts = [
    ('Id','id'),
    ('Usuario','userId'),
    ('Título','title'),
    ('Contenido','body')
]
campos_post = columnas_posts

def cargar_posts(tabla: PrettyTable):
    respuesta = enviar_solicitud('GET', url_posts)
    tabla.field_names = [titulo for titulo, campo in columnas_posts]
    tabla.align = 'l'

    if respuesta:
        registros = respuesta.json()
        for post in registros:
            tabla.add_row([formatear_valor(obtener_campo(post, campo)) for titulo, campo in columnas_posts])

    return tabla

def buscar_post(tabla: PrettyTable, id_post):
    respuesta = enviar_solicitud('GET', f'{url_posts}/{id_post}')
    tabla.field_names = ['Campo','Valor']
    tabla.align = 'l'
    tabla.max_width['Valor'] = 70

    if respuesta:
        post = respuesta.json()
        for titulo, campo in campos_post:
            tabla.add_row([titulo, formatear_valor(obtener_campo(post, campo), None)])

    return tabla

def crear_post(datos):
    respuesta = enviar_solicitud('POST', url_posts, datos)

    if respuesta:
        nuevo_post = respuesta.json()
        print(f'Se ha creado el registro de post con ID: {nuevo_post.get("id")} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)

def modificar_post(id_post, datos):
    respuesta = enviar_solicitud('PUT', f'{url_posts}/{id_post}', datos)

    if respuesta:
        print(f'Se ha actualizado el registro de post con ID: {id_post} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)

def eliminar_post(id_post):
    respuesta = enviar_solicitud('DELETE', f'{url_posts}/{id_post}')

    if respuesta:
        print(f'Se ha eliminado el registro de post con ID: {id_post} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)
