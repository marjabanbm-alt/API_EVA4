nombre_app = 'API JSONPlaceholder'
version_app = 'v1.0.0'

mensaje_error_conexion = 'No fue posible conectar con la API. Revise su conexión a internet:'
mensaje_formato_inesperado = 'La API respondió con un formato inesperado.'
mensaje_api_prueba = 'JSONPlaceholder es una API de prueba, el cambio no queda guardado.'
mensaje_opcion_invalida = 'Opción Ingresada NO corresponde...\nIngrese nuevamente.'

max_id = {
    'posts':100,
    'comments':500,
    'albums':100,
    'photos':5000,
    'todos':200,
    'users':10
}

def mensaje_error_http(codigo):
    if codigo == 404:
        return 'Error 404: el registro solicitado NO existe.'
    elif 400 <= codigo < 500:
        return f'Error {codigo}: la solicitud es incorrecta o no fue aceptada.'
    elif codigo >= 500:
        return f'Error {codigo}: la API tuvo un problema, intente más tarde.'
    else:
        return f'Respuesta inesperada de la API. Código HTTP: {codigo}'

def obtener_campo(registro, ruta):
    valor = registro
    for clave in ruta.split('.'):
        if isinstance(valor, dict):
            valor = valor.get(clave, '')
        else:
            return ''
    return valor

def hojas_diccionario(diccionario):
    for valor in diccionario.values():
        if isinstance(valor, dict):
            yield from hojas_diccionario(valor)
        else:
            yield valor

def formatear_valor(valor, largo=40):
    if isinstance(valor, bool):
        return 'Sí' if valor else 'No'
    if isinstance(valor, dict):
        valor = ', '.join(str(hoja) for hoja in hojas_diccionario(valor))
    texto = str(valor).replace('\n', ' ')
    if largo and len(texto) > largo:
        return texto[:largo - 3] + '...'
    return texto
