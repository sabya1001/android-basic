# Technical Documentation

## 1. System Architecture
The Proof of Concept (POC) is a Client-Server architecture:
*   **Frontend (Client):** Android application built using Kotlin and Jetpack Compose. Communication to the backend is done via Retrofit using REST over HTTP.
*   **Backend (Server):** Written in Python 3 using FastAPI. It exposes a series of REST APIs and connects to a relational SQL database.
*   **Database:** PostgreSQL, mapping Pydantic schemas to SQLAlchemy ORM models.

## 2. API Endpoints
All API data exchanges happen in JSON (except `/login` which expects `application/x-www-form-urlencoded` conforming to OAuth2 specs).

*   `POST /api/auth/register` - Registers Merchant/Customer roles
*   `POST /api/auth/login` - Validates credentials, returns JWT Bearer Token
*   `GET /api/products` - Returns all products (Public)
*   `POST /api/products` - Create product (Requires Token & Merchant Role)
*   `POST /api/orders` - Make mock purchase (Requires Token & Customer Role)

## 3. Libraries Used
*   **FastAPI:** Very high performance, easy to learn, auto-generates Swagger Docs (`/docs`).
*   **SQLAlchemy / psycopg2:** Standard Python ORM to handle database queries securely, preventing SQL injection.
*   **Pydantic:** Validates all incoming and outgoing JSON bodies strictly.
*   **Passlib / Bcrypt:** Secure cryptographic password hashing setup.
*   **Retrofit (Android):** Industry standard for handling typed network requests.
