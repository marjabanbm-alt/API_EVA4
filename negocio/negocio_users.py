from prettytable import PrettyTable

from auxiliares.urls import url_users
from auxiliares.auxiliar import formatear_valor, obtener_campo, mensaje_api_prueba
from negocio.solicitudes import enviar_solicitud

columnas_users = [
    ('Id','id'),
    ('Nombre','name'),
    ('Usuario','username'),
    ('Correo','email'),
    ('Teléfono','phone'),
    ('Sitio Web','website'),
    ('Ciudad','address.city'),
    ('Empresa','company.name')
]
campos_user = [
    ('Id','id'),
    ('Nombre','name'),
    ('Usuario','username'),
    ('Correo','email'),
    ('Dirección','address'),
    ('Teléfono','phone'),
    ('Sitio Web','website'),
    ('Empresa','company')
]

def cargar_users(tabla: PrettyTable):
    respuesta = enviar_solicitud('GET', url_users)
    tabla.field_names = [titulo for titulo, campo in columnas_users]
    tabla.align = 'l'

    if respuesta:
        registros = respuesta.json()
        for user in registros:
            tabla.add_row([formatear_valor(obtener_campo(user, campo)) for titulo, campo in columnas_users])

    return tabla

def buscar_user(tabla: PrettyTable, id_user):
    respuesta = enviar_solicitud('GET', f'{url_users}/{id_user}')
    tabla.field_names = ['Campo','Valor']
    tabla.align = 'l'
    tabla.max_width['Valor'] = 70

    if respuesta:
        user = respuesta.json()
        for titulo, campo in campos_user:
            tabla.add_row([titulo, formatear_valor(obtener_campo(user, campo), None)])

    return tabla

def crear_user(datos):
    respuesta = enviar_solicitud('POST', url_users, datos)

    if respuesta:
        nuevo_user = respuesta.json()
        print(f'Se ha creado el registro de user con ID: {nuevo_user.get("id")} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)

def modificar_user(id_user, datos):
    respuesta = enviar_solicitud('PUT', f'{url_users}/{id_user}', datos)

    if respuesta:
        print(f'Se ha actualizado el registro de user con ID: {id_user} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)

def eliminar_user(id_user):
    respuesta = enviar_solicitud('DELETE', f'{url_users}/{id_user}')

    if respuesta:
        print(f'Se ha eliminado el registro de user con ID: {id_user} (código HTTP {respuesta.status_code})')
        print(mensaje_api_prueba)
