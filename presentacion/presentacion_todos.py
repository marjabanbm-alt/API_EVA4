from prettytable import PrettyTable

from negocio.negocio_todos import cargar_todos, buscar_todo, crear_todo, modificar_todo, eliminar_todo
from presentacion.entradas import solicitar_texto, solicitar_entero, solicitar_si_no, solicitar_id


def mostrar_todos():
    tabla_todos = PrettyTable()
    tabla_todos = cargar_todos(tabla_todos)
    if tabla_todos.rows:
        print(tabla_todos)


def mostrar_todo_por_id():
    id_todo = solicitar_id('todos', 'todo')
    tabla_todo = PrettyTable()
    tabla_todo = buscar_todo(tabla_todo, id_todo)
    if tabla_todo.rows:
        print(tabla_todo)


def solicitar_datos_todo():
    return {
        'userId': solicitar_entero('ID de Usuario: '),
        'title': solicitar_texto('Título: '),
        'completed': solicitar_si_no('¿Completada? (s/n): ')
    }


def datos_todo():
    print('\nIngrese Datos de Todo')
    datos = solicitar_datos_todo()
    crear_todo(datos)


def actualizar_datos_todo():
    id_todo = solicitar_id('todos', 'todo')
    print('\nIngrese Nuevos Datos de Todo')
    datos = solicitar_datos_todo()
    modificar_todo(id_todo, datos)


def eliminar_datos_todo():
    id_todo = solicitar_id('todos', 'todo')
    eliminar_todo(id_todo)
