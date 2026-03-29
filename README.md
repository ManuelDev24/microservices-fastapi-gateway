Aquí tienes un **README profesional, corto y contundente**, listo para pegar en tu repo.

---

# Microservices Architecture — Users & Orders

Arquitectura de microservicios con **API Gateway**, **Database per Service** y comunicación **service-to-service** usando **FastAPI**, **PostgreSQL**, **Docker** y **Nginx**.

Este proyecto demuestra cómo diseñar y orquestar servicios independientes listos para escalar en entornos reales.

---

## Architecture

```
Client
  |
  v
Nginx (API Gateway :80)
  |---------------------------|
  v                           v
Users Service :8000       Orders Service :8001
  |                           |
PostgreSQL :5433          PostgreSQL :5434
```

**Patrones aplicados**

* API Gateway
* Database per Service
* Service to Service communication
* Containerized services

---

## Tech Stack

* Python — FastAPI
* PostgreSQL
* Docker & Docker Compose
* Nginx

---

## Run locally

```bash
docker compose up --build
```

Accede desde el navegador:

* [http://localhost/users](http://localhost/users)
* [http://localhost/orders](http://localhost/orders)
* [http://localhost/health](http://localhost/health)

---

## Main Endpoints

### Users Service

```http
GET /users
GET /users/{id}
GET /health
```

### Orders Service

```http
GET /orders
GET /orders/{id}
GET /health
```

---

## Project Structure

```
microservicios/
│
├── users_service/
├── orders_service/
├── nginx.conf
└── docker-compose.yml
```

---

## Test with curl

```bash
curl http://localhost/users
curl http://localhost/orders
curl http://localhost/health
```

---

## What this project demonstrates

* Diseño de microservicios desacoplados
* Orquestación con Docker Compose
* Gateway reverso con Nginx
* Servicios con bases de datos independientes
* Comunicación entre servicios

---

## Author

Manuel Yeison Solivey Medrano
