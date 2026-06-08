from app.db.session import engine, Base
from app.models.product import Product

def init_db():
    print("Creando tablas en la base de datos...")
    Base.metadata.create_all(bind=engine)
    print("¡Base de datos creada exitosamente!")

if __name__ == "__main__":
    init_db()
