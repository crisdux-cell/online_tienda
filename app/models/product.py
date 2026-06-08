from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.db.session import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String, nullable=True)
    price = Column(Float)
    stock = Column(Integer)
    
    # Campo que vincula este producto con un proveedor específico
    provider_id = Column(Integer, ForeignKey("providers.id"))

    # Relación bidireccional: permite acceder a los datos del proveedor desde el producto
    # y viceversa (si cargas el proveedor, verás sus productos)
    provider = relationship("Provider", back_populates="products")