# API_JSONPlaceholder
Aplicación de consola en Python que consume la API pública JSONPlaceholder y permite gestionar sus recursos mediante operaciones CRUD.
___

## Integrante
- Gabriel Benjamin Bravo Manriquez

## Recursos
| Recurso | Endpoint | Operaciones |
| -------- | -------- | -------- |
| posts | /posts | GET, GET por ID, POST, PUT, DELETE |
| comments | /comments | GET, GET por ID, POST, PUT, DELETE |
| albums | /albums | GET, GET por ID, POST, PUT, DELETE |
| photos | /photos | GET, GET por ID, POST, PUT, DELETE |
| todos | /todos | GET, GET por ID, POST, PUT, DELETE |
| users | /users | GET, GET por ID, POST, PUT, DELETE |

Las operaciones POST, PUT y DELETE de JSONPlaceholder son simuladas: la API responde, pero los datos no se modifican de forma permanente.

## Estructura
- `auxiliares`: URLs, menús, mensajes y validaciones.
- `negocio`: solicitudes HTTP y procesamiento de las respuestas.
- `presentacion`: menús e interacción con el usuario.
- `main.py`: inicio de la aplicación.

## Control de dependencias
Instalación de las dependencias por terminal:
```
pip install -r requirements.txt
```

## Ejecución
```
python main.py
```
