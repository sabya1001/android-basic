# Marketplace POC - CheatSheet

## FastAPI Backend Commands

| Task | Command | Description |
|---|---|---|
| **Activate ENV (Windows)** | `.\venv\Scripts\Activate.ps1` | Enables the Python virtual env. Must do this first! |
| **Start Server** | `uvicorn main:app --reload` | Starts backend on localhost:8000. Auto-reloads on file change. |
| **Seed Database** | `python seed_data.py` | Create dummy data for testing UI quickly. |
| **Open Swagger UI** | `http://localhost:8000/docs` | Built-in Auto-Testing page for all APIs in Browser! |

## Essential API Endpoints

- **POST** `/api/auth/register`
  Body: `{"username": "user", "password": "123", "role": "customer"}`
- **POST** `/api/auth/login`
  Form-data: `username=user&password=123`
- **GET** `/api/products` (No Auth required)
- **POST** `/api/orders` (Requires Token)
  Body: `{"product_id": "uuid-here"}`

## Android Connectivity

- `10.0.2.2` = Android Emulator's version of `localhost`.
- `http://10.0.2.2:8000/api/products/` is how the app fetches our Python data.
- State is usually managed through a ViewModel holding a Kotlin `StateFlow`.
- Network calls *must* be sent via Coroutines (`suspend fun`) within a `viewModelScope`.
