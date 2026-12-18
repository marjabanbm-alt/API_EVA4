import requests

from auxiliares.auxiliar import mensaje_error_conexion, mensaje_error_http, mensaje_formato_inesperado

tiempo_espera = 15

def enviar_solicitud(metodo, url, datos=None):
    try:
        respuesta = requests.request(metodo, url, json=datos, timeout=tiempo_espera)
    except requests.RequestException as error:
        print(f'{mensaje_error_conexion} {error}')
        return None

    if 200 <= respuesta.status_code < 300:
        try:
            respuesta.json()
        except ValueError:
            print(mensaje_formato_inesperado)
            return None
        return respuesta

    print(mensaje_error_http(respuesta.status_code))
    return None
