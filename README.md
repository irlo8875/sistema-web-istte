# Sistema Web ISTTE

Sistema desarrollado con Django para la gestión del portal institucional del Instituto Superior Tecnológico Tecnoecuatoriano.

## Requisitos

- Python 3
- pip

## Instalación

### 1. Crear el entorno virtual

```bash
python -m venv venv
```

### 2. Activar el entorno

Windows

```bash
venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar migraciones

```bash
python manage.py migrate
```

### 5. Crear un superusuario

```bash
python manage.py createsuperuser
```

### 6. Ejecutar el servidor

```bash
python manage.py runserver
```

Abrir:

```
http://127.0.0.1:8000
```

## Tecnologías

- Python
- Django
- SQLite
- Pillow

## Autor

Proyecto académico.