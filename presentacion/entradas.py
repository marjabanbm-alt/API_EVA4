from auxiliares.auxiliar import max_id
from auxiliares.validaciones import validar_entero, validar_correo, validar_si_no


def solicitar_texto(mensaje):
    texto = ''
    while texto == '':
        texto = input(mensaje).strip()
        if texto == '':
            print('La entrada no puede estar vacía, ingrese nuevamente...')
    return texto


def solicitar_entero(mensaje, minimo=1, maximo=None):
    valor = ''
    while valor == '':
        valor = input(mensaje).strip()
        if valor == '':
            print('La entrada no puede estar vacía, ingrese nuevamente...')
        elif not validar_entero(valor, minimo, maximo):
            if maximo is None:
                print(f'Valor NO válido, ingrese un número entero mayor o igual a {minimo}...')
            else:
                print(f'Valor NO válido, ingrese un número entero entre {minimo} y {maximo}...')
            valor = ''
    return int(valor)


def solicitar_correo(mensaje):
    correo = ''
    while correo == '':
        correo = input(mensaje).strip()
        if not validar_correo(correo):
            print('Correo electrónico NO corresponde, ingrese nuevamente...')
            correo = ''
    return correo


def solicitar_si_no(mensaje):
    respuesta = ''
    while respuesta == '':
        respuesta = input(mensaje).strip()
        if not validar_si_no(respuesta):
            print('Debe responder s o n, ingrese nuevamente...')
            respuesta = ''
    return respuesta.lower() == 's'


def solicitar_id(recurso, nombre):
    maximo = max_id[recurso]
    return solicitar_entero(f'Ingrese ID de {nombre} [1-{maximo}]: ', 1, maximo)
