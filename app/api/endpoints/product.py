from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.db.session import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    price = Column(Float)
    stock = Column(Integer)
    
    # Llave foránea que conecta con la tabla 'providers'
    provider_id = Column(Integer, ForeignKey("providers.id"))
    
    # Relación para acceder al objeto proveedor desde el producto
    provider = relationship("Provider", back_populates="products")