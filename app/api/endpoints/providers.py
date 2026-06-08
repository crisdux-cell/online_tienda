from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.session import SessionLocal
from app.models.provider import Provider as ProviderModel
from app.schemas.provider import ProviderCreate, Provider

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=Provider)
def create_provider(provider: ProviderCreate, db: Session = Depends(get_db)):
    db_provider = ProviderModel(**provider.model_dump())
    db.add(db_provider)
    db.commit()
    db.refresh(db_provider)
    return db_provider

@router.get("/", response_model=List[Provider])
def read_providers(db: Session = Depends(get_db)):
    return db.query(ProviderModel).all()