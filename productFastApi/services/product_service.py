from fastapi import HTTPException
from sqlalchemy.orm import Session

from repository.product_repository import product_repository
from schemas.product_schema import (ProductCreate, ProductUpdate)

# FIXED: Standardized class name to ProductService
class ProductService:
    def create_product(self, db: Session, product: ProductCreate):
        # FIXED: Changed 'sav' to 'save' to match standard naming convention
        return product_repository.save(db, product)

    def get_all_products(self, db: Session):
        return product_repository.find_all(db)

    def get_product_by_id(self, db: Session, product_id: int):
        product = product_repository.find_by_id(db, product_id)
        if product is None:
            raise HTTPException(status_code=404, detail="Product not found")
        return product
    
    
    def update_product(self, db: Session, product_id: int, product_data: ProductUpdate):
        product = product_repository.find_by_id(db, product_id)
        if product is None:
            raise HTTPException(status_code=404, detail="Product not found")
            
        update_data = product_data.model_dump(exclude_unset=True)


        for key, value in update_data.items():
            setattr(product, key, value)
            
        product_repository.update(db)
        return product

    def delete_product(self, db: Session, product_id: int):
        product = product_repository.find_by_id(db, product_id)
        if product is None:
            raise HTTPException(status_code=404, detail="Product Not Found")
        product_repository.delete(db, product)
        return {
            "message": "Product Deleted Successfully"
        }


product_service = ProductService()
