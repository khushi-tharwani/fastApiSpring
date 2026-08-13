from typing import List
from fastapi import Depends
from fastapi import status
from sqlalchemy.orm import Session
from database.product_database import get_db
from schemas.product_schema import (ProductUpdate,ProductCreate,ProductResponse)
from services.product_service import product_service

from fastapi import APIRouter

router=APIRouter(prefix="/products",tags=["Products"])

@router.post("",response_model=ProductResponse,status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate,db:Session=Depends(get_db)):
    return product_service.create_product(db,product)

@router.get("",response_model=List[ProductResponse])
def get_all_products(db:Session=Depends(get_db)):
    return product_service.get_all_products(db)

@router.get("/{product_id}",response_model=ProductResponse)
def get_products(product_id:int, db:Session =Depends(get_db)):
    return product_service.get_product_by_id(db,product_id)

@router.put("/{product_id}",response_model=ProductResponse)
def update_products(product_id:int, product: ProductUpdate,db:Session =Depends(get_db)):
    return product_service.update_product(db,product_id,product)

@router.delete("/{product_id}")
def delete_product(product_id:int, db:Session =Depends(get_db)):
    return product_service.delete_product(db,product_id)