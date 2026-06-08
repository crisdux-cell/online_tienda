from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.db.session import SessionLocal
from app.schemas.product import ProductCreate, Product, ProductUpdateStock
from app.api.deps import get_current_provider
from app.services import product_service # Importamos nuestra capa de servicio

router = APIRouter()

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.post("/", response_model=Product, status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate, db: Session = Depends(get_db), current_provider = Depends(get_current_provider)):
    return product_service.create_new_product(db, product.model_dump(), current_provider.id)

@router.get("/", response_model=List[Product])
def read_products(db: Session = Depends(get_db), name: str = None, min_price: float = Query(None, gt=0), skip: int = 0, limit: int = 10):
    return product_service.get_all_products(db, name, min_price, skip, limit)

@router.patch("/{product_id}/stock")
def update_stock(product_id: int, update: ProductUpdateStock, db: Session = Depends(get_db), current_provider = Depends(get_current_provider)):
    product, error = product_service.update_product_stock_service(db, product_id, current_provider.id, update.quantity)
    
    if error == "NOT_FOUND":
        raise HTTPException(status_code=404, detail="Producto no encontrado o no autorizado")
    if error == "INSUFFICIENT_STOCK":
        raise HTTPException(status_code=400, detail="Stock insuficiente")
        
    return {"message": "Stock actualizado", "new_stock": product.stock}