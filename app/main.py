from fastapi import FastAPI
from app.api.endpoints import products, providers  # Importamos ambos módulos
from app.db.session import engine, Base

# Crear las tablas en la base de datos si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Mi Marketplace API",
    description="API profesional para gestión de productos y proveedores",
    version="1.0.0"
)

# Registramos los routers
app.include_router(products.router, prefix="/products", tags=["products"])
app.include_router(providers.router, prefix="/providers", tags=["providers"])

@app.get("/")
def read_root():
    return {
        "message": "Bienvenido a tu sistema de Marketplace.",
        "docs": "Visita /docs para ver la documentación interactiva."
    }