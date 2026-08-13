print("Main.py started")

from fastapi import FastAPI
from database.product_database import engine
from database.product_database import Base
from models.product import Product
from routers.product_router import router

app=FastAPI(
    title="Product management api",
    version="1.0.0"
)

app.include_router(router)

Base.metadata.create_all(bind=engine)
