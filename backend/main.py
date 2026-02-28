from fastapi import FastAPI
from database import engine, Base
from routers import auth, products, orders

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Android Marketplace POC API", version="1.0.0")

app.include_router(auth.router, prefix="/api")
app.include_router(products.router, prefix="/api")
app.include_router(orders.router, prefix="/api")

@app.get("/")
def root():
    return {"message": "Welcome to the Marketplace POC API!"}
