from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

# Esquema ligero para representar al proveedor en la lectura de productos
class ProviderRead(BaseModel):
    id: int
    business_name: str

    model_config = ConfigDict(from_attributes=True)

class ProductBase(BaseModel):
    name: str = Field(..., json_schema_extra={"example": "Smartphone X"})
    description: Optional[str] = None
    price: float = Field(..., gt=0, description="El precio debe ser mayor a 0")
    stock: int = Field(default=0, ge=0, description="El stock no puede ser negativo")
    provider_id: int 

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int
    # Incluimos la relación anidada para ver los datos del proveedor
    provider: ProviderRead 

    model_config = ConfigDict(from_attributes=True)

class ProductUpdateStock(BaseModel):
    quantity: int