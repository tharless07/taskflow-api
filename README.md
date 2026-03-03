# TaskFlow API

API REST construida con FastAPI y PostgreSQL para gestión de tareas.

## 🚀 Tecnologías

- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker
- Pydantic

## ⚙️ Instalación

1. Clonar repositorio
2. Crear entorno virtual
3. Instalar dependencias:
   pip install -r requirements.txt
4. Ejecutar:
   uvicorn main:app --reload

## 📌 Endpoints principales

- GET /tasks
- POST /tasks
- PUT /tasks/{id}
- DELETE /tasks/{id}

## 📦 Base de datos

PostgreSQL ejecutándose en Docker.
