from sqlalchemy.orm import Session, joinedload
from app.models.product import Product as ProductModel

def get_all_products(db: Session, name: str = None, min_price: float = None, skip: int = 0, limit: int = 10):
    query = db.query(ProductModel).options(joinedload(ProductModel.provider))
    if name:
        query = query.filter(ProductModel.name.contains(name))
    if min_price:
        query = query.filter(ProductModel.price >= min_price)
    return query.offset(skip).limit(limit).all()

def create_new_product(db: Session, product_data: dict, provider_id: int):
    db_product = ProductModel(**product_data, provider_id=provider_id)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db.query(ProductModel).options(joinedload(ProductModel.provider)).filter(ProductModel.id == db_product.id).first()

def update_product_stock_service(db: Session, product_id: int, provider_id: int, quantity: int):
    db_product = db.query(ProductModel).filter(
        ProductModel.id == product_id,
        ProductModel.provider_id == provider_id
    ).first()
    
    if not db_product:
        return None, "NOT_FOUND"
    
    new_stock = db_product.stock + quantity
    if new_stock < 0:
        return None, "INSUFFICIENT_STOCK"
    
    db_product.stock = new_stock
    db.commit()
    db.refresh(db_product)
    return db_product, None