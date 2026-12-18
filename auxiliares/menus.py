menu_principal_api = {
    '1':'Posts',
    '2':'Comments',
    '3':'Albums',
    '4':'Photos',
    '5':'Todos',
    '6':'Users',
    '7':'Salir'
}

def menu_crud(plural, singular):
    return {
        '1':f'Consultar todos los {plural}',
        '2':f'Consultar {singular} por ID',
        '3':f'Crear {singular}',
        '4':f'Actualizar {singular}',
        '5':f'Eliminar {singular}',
        '6':'Regresar al menú principal'
    }
