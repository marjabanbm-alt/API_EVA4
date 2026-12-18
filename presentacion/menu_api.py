from auxiliares.auxiliar import nombre_app, version_app, mensaje_opcion_invalida
from auxiliares.menus import menu_principal_api, menu_crud
from presentacion.presentacion_posts import mostrar_posts, mostrar_post_por_id, datos_post, actualizar_datos_post, eliminar_datos_post
from presentacion.presentacion_comments import mostrar_comments, mostrar_comment_por_id, datos_comment, actualizar_datos_comment, eliminar_datos_comment
from presentacion.presentacion_albums import mostrar_albums, mostrar_album_por_id, datos_album, actualizar_datos_album, eliminar_datos_album
from presentacion.presentacion_photos import mostrar_photos, mostrar_photo_por_id, datos_photo, actualizar_datos_photo, eliminar_datos_photo
from presentacion.presentacion_todos import mostrar_todos, mostrar_todo_por_id, datos_todo, actualizar_datos_todo, eliminar_datos_todo
from presentacion.presentacion_users import mostrar_users, mostrar_user_por_id, datos_user, actualizar_datos_user, eliminar_datos_user


def menu_posts():
    opciones = menu_crud('posts', 'post')
    print('\nMenú Posts')

    while True:
        for clave, valor in opciones.items():
            print(f'[{clave}] - {valor}')

        opcion_usuario = input('Ingrese una opción [1-6]: ')

        match opcion_usuario:
            case '1':
                mostrar_posts()
            case '2':
                mostrar_post_por_id()
            case '3':
                datos_post()
            case '4':
                actualizar_datos_post()
            case '5':
                eliminar_datos_post()
            case '6':
                break
            case _:
                print(mensaje_opcion_invalida)


def menu_comments():
    opciones = menu_crud('comments', 'comment')
    print('\nMenú Comments')

    while True:
        for clave, valor in opciones.items():
            print(f'[{clave}] - {valor}')

        opcion_usuario = input('Ingrese una opción [1-6]: ')

        match opcion_usuario:
            case '1':
                mostrar_comments()
            case '2':
                mostrar_comment_por_id()
            case '3':
                datos_comment()
            case '4':
                actualizar_datos_comment()
            case '5':
                eliminar_datos_comment()
            case '6':
                break
            case _:
                print(mensaje_opcion_invalida)


def menu_albums():
    opciones = menu_crud('albums', 'album')
    print('\nMenú Albums')

    while True:
        for clave, valor in opciones.items():
            print(f'[{clave}] - {valor}')

        opcion_usuario = input('Ingrese una opción [1-6]: ')

        match opcion_usuario:
            case '1':
                mostrar_albums()
            case '2':
                mostrar_album_por_id()
            case '3':
                datos_album()
            case '4':
                actualizar_datos_album()
            case '5':
                eliminar_datos_album()
            case '6':
                break
            case _:
                print(mensaje_opcion_invalida)


def menu_photos():
    opciones = menu_crud('photos', 'photo')
    print('\nMenú Photos')

    while True:
        for clave, valor in opciones.items():
            print(f'[{clave}] - {valor}')

        opcion_usuario = input('Ingrese una opción [1-6]: ')

        match opcion_usuario:
            case '1':
                mostrar_photos()
            case '2':
                mostrar_photo_por_id()
            case '3':
                datos_photo()
            case '4':
                actualizar_datos_photo()
            case '5':
                eliminar_datos_photo()
            case '6':
                break
            case _:
                print(mensaje_opcion_invalida)


def menu_todos():
    opciones = menu_crud('todos', 'todo')
    print('\nMenú Todos')

    while True:
        for clave, valor in opciones.items():
            print(f'[{clave}] - {valor}')

        opcion_usuario = input('Ingrese una opción [1-6]: ')

        match opcion_usuario:
            case '1':
                mostrar_todos()
            case '2':
                mostrar_todo_por_id()
            case '3':
                datos_todo()
            case '4':
                actualizar_datos_todo()
            case '5':
                eliminar_datos_todo()
            case '6':
                break
            case _:
                print(mensaje_opcion_invalida)


def menu_users():
    opciones = menu_crud('users', 'user')
    print('\nMenú Users')

    while True:
        for clave, valor in opciones.items():
            print(f'[{clave}] - {valor}')

        opcion_usuario = input('Ingrese una opción [1-6]: ')

        match opcion_usuario:
            case '1':
                mostrar_users()
            case '2':
                mostrar_user_por_id()
            case '3':
                datos_user()
            case '4':
                actualizar_datos_user()
            case '5':
                eliminar_datos_user()
            case '6':
                break
            case _:
                print(mensaje_opcion_invalida)


def menu_principal():
    print(f'\n{nombre_app} {version_app}')
    print('='*len(nombre_app) + "=" + '='*len(version_app))

    while True:
        for clave, valor in menu_principal_api.items():
            print(f'[{clave}] - {valor}')

        opcion_usuario = input('Ingrese una opción [1-7]: ')

        match opcion_usuario:
            case '1':
                menu_posts()
            case '2':
                menu_comments()
            case '3':
                menu_albums()
            case '4':
                menu_photos()
            case '5':
                menu_todos()
            case '6':
                menu_users()
            case '7':
                print('Aplicación finalizada')
                break
            case _:
                print(mensaje_opcion_invalida)
