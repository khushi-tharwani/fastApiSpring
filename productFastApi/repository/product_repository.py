from sqlalchemy.orm import Session
from models.product import Product
from schemas.product_schema import ProductCreate

class ProductRepository:
    def save(self,db:Session, product: ProductCreate):
        db_product=Product(
            name=product.name,
            category=product.category,
            price=product.price,
            quantity=product.quantity
        )

        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product

    def find_all(self,db:Session):
        return db.query(Product).all()

    def find_by_id(self, db:Session, product_id :int):
        return db.query(Product).filter(Product.id == product_id).first()

    def delete(self,db: Session, product:Product):
        db.delete(product)
        db.commit()

    def update(self,db:Session):
        db.commit()

product_repository=ProductRepository()
