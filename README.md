# API Plantas Edén — Django REST Framework

API REST del catálogo de la tienda **Plantas Edén** (plantas de interior, exterior, macetas y semillas).
La consume el sitio web del proyecto [Backend---Plantas-Ed-n](https://github.com/Paracetam0I/Backend---Plantas-Ed-n) en su página **Catálogo**.

- 2 endpoints: uno para **listar y agregar** (GET, POST) y otro para **ver, actualizar y eliminar** (GET, PUT, DELETE).
- Todos los endpoints exigen **autenticación básica** (usuario y contraseña).
- Corre en el puerto **8181** para no chocar con el sitio web (puerto 8000).

## Credenciales

| Usuario | Contraseña |
| --- | --- |
| `root` | `rootroot` |

Es un superusuario que ya viene creado en `db.sqlite3` (sirve para la API y para el panel `/admin/`).

## Requisitos

- Python 3.12 o superior
- Django 6.1 y Django REST Framework (se instalan con `requirements.txt`)

## Instalación

```bash
git clone https://github.com/Paracetam0I/api_plantas_eden.git
cd api_plantas_eden
pip install -r requirements.txt
```

La base de datos `db.sqlite3` se entrega en el repositorio con 10 productos de ejemplo y el usuario `root`, así que no hace falta migrar ni cargar datos.

**Si se parte con una base de datos vacía** (por ejemplo, si se borró `db.sqlite3`):

```bash
cd api_plantas
python manage.py migrate
python manage.py loaddata plantas      # carga los 10 productos de ejemplo
python manage.py createsuperuser       # usuario root, contraseña rootroot
```

## Ejecución

```bash
cd api_plantas
python manage.py runserver 8181
```

La API queda en <http://127.0.0.1:8181/plantas/api>.

Para usarla junto al sitio web, cada proyecto va en **su propia consola**: la API en el 8181 y el sitio con `python manage.py runserver` (8000).

## Endpoints

| Endpoint | Método | Qué hace | Respuesta OK |
| --- | --- | --- | --- |
| `/plantas/api` | GET | Lista todas las plantas | 200 |
| `/plantas/api` | POST | Agrega una planta | 201 |
| `/plantas/api/<id>/` | GET | Muestra una planta | 200 |
| `/plantas/api/<id>/` | PUT | Actualiza una planta (solo los campos enviados) | 200 |
| `/plantas/api/<id>/` | DELETE | Elimina una planta | 200 |

### Códigos de error

| Código | Cuándo |
| --- | --- |
| 401 | No se envió usuario y contraseña, o son incorrectos |
| 400 | El JSON no es válido (la respuesta indica el error de cada campo) |
| 404 | No existe una planta con ese id |

### Campos de una planta

| Campo | Tipo | Obligatorio en POST | Notas |
| --- | --- | --- | --- |
| `nombre` | texto | sí | mínimo 3 caracteres |
| `categoria` | texto | no (por defecto `interior`) | `interior`, `exterior`, `maceta` o `semilla` |
| `descripcion` | texto | no | |
| `precio` | entero | sí | en pesos chilenos, mayor a 0 |
| `stock` | entero | no (por defecto 0) | |
| `disponible` | true / false | no (por defecto true) | |
| `id`, `creado`, `actualizado` | — | — | los genera la API (solo lectura) |

Ejemplo de JSON para POST:

```json
{
  "nombre": "Pothos",
  "categoria": "interior",
  "descripcion": "Colgante y muy fácil de cuidar",
  "precio": 5490,
  "stock": 9
}
```

En un PUT se envían solo los campos que cambian, por ejemplo `{"precio": 5990}`. Ojo: sin coma al final del JSON.

## Cómo probarla

### Con Bruno

1. Pestaña **Auth** → **Basic Auth** → usuario `root`, contraseña `rootroot`.
2. **GET** `http://127.0.0.1:8181/plantas/api` → lista de plantas.
3. **POST** a la misma URL → pestaña **Body** → **JSON** → pegar el ejemplo de arriba → responde 201 con la planta creada.
4. **GET / PUT / DELETE** `http://127.0.0.1:8181/plantas/api/1/` (cambiar el 1 por el id que se quiera).
5. Para comprobar la seguridad: quitar el Auth (**No Auth**) y repetir el GET → responde **401**.

### Desde el navegador (vista navegable de DRF)

1. Entrar a <http://127.0.0.1:8181/plantas/api> sin sesión → error 401.
2. Iniciar sesión en <http://127.0.0.1:8181/api-auth/login/> con `root` / `rootroot`.
3. Volver a <http://127.0.0.1:8181/plantas/api>: se ve el listado y abajo un formulario para hacer POST.
4. En <http://127.0.0.1:8181/plantas/api/1/> aparecen los botones PUT y DELETE.

> En el navegador el acceso es por sesión; la autenticación básica propiamente tal se prueba con Bruno, curl o desde el sitio web.

### Con curl

```bash
curl -u root:rootroot http://127.0.0.1:8181/plantas/api
curl -u root:rootroot -X POST -H "Content-Type: application/json" -d "{\"nombre\":\"Pothos\",\"categoria\":\"interior\",\"precio\":5490,\"stock\":9}" http://127.0.0.1:8181/plantas/api
curl -u root:rootroot http://127.0.0.1:8181/plantas/api/1/
curl -u root:rootroot -X PUT -H "Content-Type: application/json" -d "{\"precio\":5990}" http://127.0.0.1:8181/plantas/api/1/
curl -u root:rootroot -X DELETE http://127.0.0.1:8181/plantas/api/1/
curl http://127.0.0.1:8181/plantas/api        # sin credenciales -> 401
```

### Con Python (requests), como lo hace el sitio web

```python
import requests

r = requests.get("http://127.0.0.1:8181/plantas/api", auth=("root", "rootroot"), timeout=5)
print(r.status_code)   # 200
print(r.json())        # lista de plantas
```

### Tests automáticos

```bash
cd api_plantas
python manage.py test plantas_api
```

Prueban los 5 métodos, el 401 sin credenciales, las validaciones (400) y los ids inexistentes (404).

## Estructura

```
api_plantas/
├── manage.py
├── db.sqlite3                 # BD con 10 productos y el usuario root
├── api_plantas/
│   ├── settings.py            # rest_framework + autenticación básica (REST_FRAMEWORK)
│   └── urls.py                # /plantas/ -> urls de la app, /api-auth/ -> login de DRF
└── plantas_api/
    ├── models.py              # Modelo Planta
    ├── serializers.py         # PlantaSerializer (JSON <-> modelo, validaciones)
    ├── views.py               # PlantaListApiView (GET, POST) y PlantaDetailApiView (GET, PUT, DELETE)
    ├── urls.py                # api y api/<id>/
    ├── admin.py               # Planta en el panel /admin/
    ├── fixtures/plantas.json  # Datos de ejemplo
    └── tests.py
```
