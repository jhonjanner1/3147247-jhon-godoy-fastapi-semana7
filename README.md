# Tienda Tech Innovación - API Optimizada (Entrega para Jhon Godoy)

Este proyecto es una implementación genérica de optimización de APIs (Semana 7 - FICHA 3147247), adaptada al rol **Tienda Tech Innovación** y al estudiante **Jhon Godoy**.

## ¿Qué incluye?
- FastAPI app con endpoints CRUD básicos para `products`.
- Caché unificada (Redis si está disponible, fallback in-memory).
- Middleware simple de rate-limiting y logging.
- SQLite por defecto para facilidad local.
- Dockerfile + docker-compose para levantar Redis + app.
- Script de inicialización y datos de ejemplo.
- README, .env.example y archivo zip listo para ejecutar.

## Requisitos
- Python 3.10+
- (Opcional) Docker y Docker Compose para ejecutar contenedores

## Instalación local (sin Docker)
1. Crear y activar un entorno virtual:
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```
2. Instalar dependencias:
```bash
pip install -r requirements.txt
```
3. Inicializar la base de datos y datos de ejemplo:
```bash
python setup_db.py
```
4. Ejecutar la app:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
5. Endpoints disponibles:
- `GET /api/products`
- `GET /api/products/{id}`
- `POST /api/products`
- `GET /health`

## Con Redis (opcional)
- Levantar Redis y setear `REDIS_URL=redis://redis:6379/0` o `redis://localhost:6379/0`.

## Docker
Se provee `Dockerfile` y `docker-compose.yml` para levantar la app y Redis juntos.

