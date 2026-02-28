# System UML & Diagrams

## 1. Component Architecture Diagram
```mermaid
graph TD
    Client[Android App - Jetpack Compose] -->|REST API Calls via Retrofit| Router[FastAPI Router]
    Router -->|Validates JSON| Pydantic[Pydantic Schemas]
    Router -->|Authentication| Dep[Dependencies.py JWT Checker]
    Pydantic --> ORM[SQLAlchemy ORM]
    ORM -->|Psycopg2 Driver| DB[(PostgreSQL Database)]
```

## 2. Sequence Diagram - Login & Purchase Flow
```mermaid
sequenceDiagram
    participant Customer
    participant Android
    participant FastAPI
    participant Postgres

    Customer->>Android: Enter username & password
    Android->>FastAPI: POST /api/auth/login (form data)
    FastAPI->>Postgres: SELECT password_hash FROM users WHERE username
    Postgres-->>FastAPI: returns hashed_password
    FastAPI->>FastAPI: bcrypt.verify()
    FastAPI-->>Android: 200 OK + {"access_token": "JWT...", "token_type": "bearer"}
    
    Customer->>Android: Clicks "Buy Product"
    Android->>FastAPI: POST /api/orders/ (Header: Bearer JWT...)
    FastAPI->>FastAPI: Decode JWT & Validate User Role == 'customer'
    FastAPI->>Postgres: INSERT INTO orders (customer_id, product_id, status)
    Postgres-->>FastAPI: Success
    FastAPI-->>Android: 201 Created (Order Response JSON)
    Android-->>Customer: Show "Purchase Successful" Dialog
```

## 3. Database ER Diagram
```mermaid
erDiagram
    USERS {
        uuid id PK
        string username UC
        string hashed_password
        string role "merchant | customer"
        datetime created_at
    }
    
    PRODUCTS {
        uuid id PK
        string title
        string description
        float price
        string image_url
        uuid merchant_id FK
        datetime created_at
    }
    
    ORDERS {
        uuid id PK
        uuid customer_id FK
        uuid product_id FK
        string status "completed"
        datetime created_at
    }

    USERS ||--o{ PRODUCTS : "Creates (Merchants only)"
    USERS ||--o{ ORDERS : "Places (Customers only)"
    PRODUCTS ||--o{ ORDERS : "Is ordered in"
```
