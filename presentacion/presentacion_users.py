from prettytable import PrettyTable

from negocio.negocio_users import cargar_users, buscar_user, crear_user, modificar_user, eliminar_user
from presentacion.entradas import solicitar_texto, solicitar_correo, solicitar_id


def mostrar_users():
    tabla_users = PrettyTable()
    tabla_users = cargar_users(tabla_users)
    if tabla_users.rows:
        print(tabla_users)


def mostrar_user_por_id():
    id_user = solicitar_id('users', 'user')
    tabla_user = PrettyTable()
    tabla_user = buscar_user(tabla_user, id_user)
    if tabla_user.rows:
        print(tabla_user)


def solicitar_datos_user():
    datos = {
        'name': solicitar_texto('Nombre Completo: '),
        'username': solicitar_texto('Nombre de Usuario: '),
        'email': solicitar_correo('Correo: '),
        'phone': solicitar_texto('Teléfono: '),
        'website': solicitar_texto('Sitio Web: ')
    }

    print('Dirección')
    datos['address'] = {
        'street': solicitar_texto('Calle: '),
        'suite': solicitar_texto('Departamento/Suite: '),
        'city': solicitar_texto('Ciudad: '),
        'zipcode': solicitar_texto('Código Postal: ')
    }

    print('Empresa')
    datos['company'] = {
        'name': solicitar_texto('Nombre de la Empresa: '),
        'catchPhrase': solicitar_texto('Frase de la Empresa: '),
        'bs': solicitar_texto('Rubro: ')
    }

    return datos


def datos_user():
    print('\nIngrese Datos de User')
    datos = solicitar_datos_user()
    crear_user(datos)


def actualizar_datos_user():
    id_user = solicitar_id('users', 'user')
    print('\nIngrese Nuevos Datos de User')
    datos = solicitar_datos_user()
    modificar_user(id_user, datos)


def eliminar_datos_user():
    id_user = solicitar_id('users', 'user')
    eliminar_user(id_user)
