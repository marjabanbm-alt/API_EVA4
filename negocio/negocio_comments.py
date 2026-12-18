from prettytable import PrettyTable

from auxiliares.urls import url_comments
from auxiliares.auxiliar import formatear_valor, obtener_campo, mensaje_api_prueba
from negocio.solicitudes import enviar_solicitud

columnas_comments = [
    ('Id','id'),
    ('Post','postId'),
    ('Nombre','name'),
    ('Correo','email'),
    ('Contenido','body')
]
campos_comment = columnas_comments

def cargar_comments(tabla: PrettyTable):
    respuesta = enviar_solicitud('GET', url_comments)
    tabla.field_names = [titulo for titulo, campo in columnas_comments]
    tabla.align = 'l'

    if respuesta:
        registros = respuesta.json()
        for comment in registros:
            tabla.add_row([formatear_valor(obtener_campo(comment, campo)) for titulo, campo in columnas_comments])

    return tabla

def buscar_comment(tabla: PrettyTable, id_comment):
    respuesta = enviar_solicitud('GET', f'{url_comments}/{id_comment}')
    tabla.field_names = ['Campo','Valor']
    tabla.align = 'l'
    tabla.max_width['Valor'] = 70

    if respuesta:
        comment = respuesta.json()
        for titulo, campo in campos_comment:
            tabla.add_row([titulo, formatear_valor(obtener_campo(comment, campo), None)])

    return tabla

def crear_comment(datos):
    respuesta = enviar_solicitud('POST', url_comments, datos)

    if respuesta:
        nuevo_comment = respuesta.json()
        print(f'Se ha creado el registro de comment con ID: {nuevo_comment.get("id")} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)

def modificar_comment(id_comment, datos):
    respuesta = enviar_solicitud('PUT', f'{url_comments}/{id_comment}', datos)

    if respuesta:
        print(f'Se ha actualizado el registro de comment con ID: {id_comment} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)

def eliminar_comment(id_comment):
    respuesta = enviar_solicitud('DELETE', f'{url_comments}/{id_comment}')

    if respuesta:
        print(f'Se ha eliminado el registro de comment con ID: {id_comment} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)
