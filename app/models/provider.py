from sqlalchemy import Column, String, Boolean, ForeignKey, Integer
from sqlalchemy.types import String as SQLAlchemyString
from sqlalchemy.orm import relationship
from app.db.session import Base
import uuid

class Provider(Base):
    __tablename__ = "providers"
    
    # Usamos id como llave primaria auto-incremental
    id = Column(Integer, primary_key=True, index=True)
    
    # Información de negocio
    business_name = Column(String, nullable=False, index=True)
    tax_id = Column(String, unique=True, index=True)
    is_verified = Column(Boolean, default=False)
    
    # Campos para Autenticación
    email = Column(String, unique=True, nullable=False, index=True)
    hashed_password = Column(String, nullable=False)
    
    # Si quisieras guardar info bancaria, usa JSON (disponible en SQLite moderno)
    # bank_account_info = Column(JSON, nullable=True) 
    
    # Relación bidireccional: Un proveedor tiene muchos productos
    products = relationship("Product", back_populates="provider")

    # Si tienes un modelo User separado, mantén esta relación, 
    # pero si el Provider ES el usuario, este modelo basta por sí solo.
    # user = relationship("User", back_populates="provider")