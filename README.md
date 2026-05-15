# News API

API RESTful para gestionar noticias utilizando FastAPI, SQLAlchemy, Pydantic y cachetools.

## Instalación

1. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

2. Configura la base de datos PostgreSQL en `database.py` con credenciales.

3. Cree las tablas en la base de datos ejecutando el esquema SQL .

## Ejecución

Ejecuta el servidor con:
```bash
uvicorn main:app --reload
```

La API estará disponible en `http://127.0.0.1:8000`.

## Endpoints

- `GET /news?page=1&limit=10`: Lista de noticias con paginación.
- `GET /news/{id}`: Detalles de una noticia específica.

## Documentación

Accede a la documentación interactiva en `http://127.0.0.1:8000/docs`.