from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.models.provider import Provider
from app.schemas.provider import ProviderCreate
from app.core.security import get_password_hash

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(data: ProviderCreate, db: Session = Depends(get_db)):
    # 1. Verificar si el email ya existe
    existing = db.query(Provider).filter(Provider.email == data.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="El email ya está registrado")
    
    # 2. Crear proveedor con contraseña hasheada
    new_provider = Provider(
        business_name=data.business_name,
        email=data.email,
        tax_id=data.tax_id,
        hashed_password=get_password_hash(data.password)
    )
    
    db.add(new_provider)
    db.commit()
    return {"message": "Proveedor registrado con éxito"}