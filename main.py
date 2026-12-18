from presentacion import menu_principal

try:
    menu_principal()
except (KeyboardInterrupt, EOFError):
    print('\nAplicación finalizada')
