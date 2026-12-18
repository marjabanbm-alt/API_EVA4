import re

def validar_entero(valor, minimo=1, maximo=None):
    try:
        numero = int(valor)
    except ValueError:
        return False

    if numero < minimo:
        return False
    if maximo is not None and numero > maximo:
        return False
    return True

def validar_correo(correo):
    patron_correo = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(patron_correo, correo):
        return False
    else:
        return True

def validar_si_no(valor):
    if valor.lower() not in ['s','n']:
        return False
    else:
        return True
