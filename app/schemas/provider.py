from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional, Any

class ProviderBase(BaseModel):
    business_name: str
    tax_id: str
    email: EmailStr  # Añadimos el email al esquema base
    is_verified: bool = False
    bank_account_info: Optional[dict[str, Any]] = None

class ProviderCreate(ProviderBase):
    # La contraseña solo se necesita al crear el proveedor, no al leerlo
    password: str = Field(..., min_length=8)

class Provider(ProviderBase):
    id: int  # Ahora usamos int para el id autoincremental
    
    model_config = ConfigDict(from_attributes=True)