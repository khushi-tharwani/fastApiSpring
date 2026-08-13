# from dataclasses import Field
from typing import Optional
from pydantic import BaseModel, ConfigDict
from pydantic import BaseModel, ConfigDict, Field 

class ProductCreate(BaseModel):
    name: str = Field(...,min_length=3,max_length=100,description="Product Name")
    category: str = Field(...,min_length=3,max_length=50)
    price: float = Field(...,gt=0,description="Price should be greater than zero")
    quantity: int = Field(...,ge=0,description="Quantity cannot be negative")

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None,min_length=3,max_length=100)
    category: Optional[str] = Field(None,min_length=3,max_length=50)
    price: Optional[float] = Field(None,gt=0)
    quantity: Optional[int] = Field(None,ge=0)

class ProductResponse(BaseModel):
    id:int
    name: str
    category: str
    price: float
    quantity: int
    model_config = ConfigDict(from_attributes=True)