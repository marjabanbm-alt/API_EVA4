from prettytable import PrettyTable

from auxiliares.urls import url_todos
from auxiliares.auxiliar import formatear_valor, obtener_campo, mensaje_api_prueba
from negocio.solicitudes import enviar_solicitud

columnas_todos = [
    ('Id','id'),
    ('Usuario','userId'),
    ('Título','title'),
    ('Completada','completed')
]
campos_todo = columnas_todos

def cargar_todos(tabla: PrettyTable):
    respuesta = enviar_solicitud('GET', url_todos)
    tabla.field_names = [titulo for titulo, campo in columnas_todos]
    tabla.align = 'l'

    if respuesta:
        registros = respuesta.json()
        for todo in registros:
            tabla.add_row([formatear_valor(obtener_campo(todo, campo)) for titulo, campo in columnas_todos])

    return tabla

def buscar_todo(tabla: PrettyTable, id_todo):
    respuesta = enviar_solicitud('GET', f'{url_todos}/{id_todo}')
    tabla.field_names = ['Campo','Valor']
    tabla.align = 'l'
    tabla.max_width['Valor'] = 70

    if respuesta:
        todo = respuesta.json()
        for titulo, campo in campos_todo:
            tabla.add_row([titulo, formatear_valor(obtener_campo(todo, campo), None)])

    return tabla

def crear_todo(datos):
    respuesta = enviar_solicitud('POST', url_todos, datos)

    if respuesta:
        nuevo_todo = respuesta.json()
        print(f'Se ha creado el registro de todo con ID: {nuevo_todo.get("id")} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)

def modificar_todo(id_todo, datos):
    respuesta = enviar_solicitud('PUT', f'{url_todos}/{id_todo}', datos)

    if respuesta:
        print(f'Se ha actualizado el registro de todo con ID: {id_todo} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)

def eliminar_todo(id_todo):
    respuesta = enviar_solicitud('DELETE', f'{url_todos}/{id_todo}')

    if respuesta:
        print(f'Se ha eliminado el registro de todo con ID: {id_todo} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)
